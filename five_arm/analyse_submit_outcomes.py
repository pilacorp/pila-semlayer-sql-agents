"""Outcomes of a submit-step run: right, wrong, declined or not submitted, and what each arm changes.

  python3 analyse_submit_outcomes.py <run> [--exclude 765,1275] [--json out.json]

Reads the results store only: no model, no database, nothing written to the store.
Scores are recomputed from the stored rows. The rules were fixed before the main run was scored.
"""

from __future__ import annotations

import argparse
import json
import sys
from collections import Counter
from decimal import Decimal
from itertools import combinations
from pathlib import Path
from typing import Any

import numpy as np

import run_submit_grid as grid
from analyse_submit_grid import holm, interval, mcnemar_exact
from answer_scoring.text_rule import contains

MAIN = (("sem", "raw"), ("raw_full", "raw"), ("sem_full", "raw_full"))
SECONDARY = (("sem_full", "sem"), ("sem_full_shown", "sem_full"), ("sem_full_shown", "raw_full"),
             ("sem_full_shown", "raw"))
OUTCOMES = ("correct", "wrong", "declined", "not_submitted")
BOTH_GIVEN = "give either rows or use_query, not both"  # the loop's message for that rejection
DIFFICULTIES = ("simple", "moderate", "challenging")
Cells = dict[tuple[str, str], dict[int, dict[str, Any]]]


# -- one turn --------------------------------------------------------------------------------------
def rows_of_rejected_submission(turn: dict[str, Any]) -> dict[str, Any] | None:
    """The submission of a turn that ended without one, if its last submit_answer call was refused
    only for giving rows and use_query together: its rows count."""
    from grounded_bench.submit_scoring import encode_rows
    if turn["submission"] is not None:
        return None
    last, open_calls = None, {}
    for m in turn["transcript"]:
        if m["role"] == "assistant":
            open_calls = {c["id"]: c["function"] for c in m.get("tool_calls", [])}
        elif m["role"] == "tool" and m.get("name") == "submit_answer":
            last = (open_calls.get(m["tool_call_id"], {}).get("arguments"), m["content"])
    if last is None or json.loads(last[1]).get("message") != BOTH_GIVEN:
        return None
    args = json.loads(last[0], parse_float=Decimal)
    rows = args["rows"]
    if isinstance(rows, str):
        rows = json.loads(rows, parse_float=Decimal)
    if not isinstance(rows, list) or not all(isinstance(r, list) for r in rows):
        return None  # the rows alone would have been refused too
    return {"answer": str(args.get("answer") or ""), "rows": encode_rows(rows), "use_query": None, "cannot_answer": False}


def outcome(turn: dict[str, Any], right: bool) -> str:
    if turn["submission"] is None:
        return "not_submitted"
    if turn["submission"]["cannot_answer"]:
        return "declined"
    return "correct" if right else "wrong"


def text_rule(turn: dict[str, Any], gold: list[tuple], last_query: bool) -> bool | None:
    """The published rule: the last query is right, or the answer holds the gold value. One-value questions only."""
    from grounded_bench.answer_scoring import _norm
    from grounded_bench.submit_scoring import decode_rows
    if not gold or len(gold[0]) != 1 or len({_norm(r[0]) for r in gold}) != 1:
        return None
    value, submission = gold[0][0], turn["submission"]
    if isinstance(value, tuple):  # a date, kept as (type, text)
        value = value[1]
    text = [submission["answer"]] if submission else []
    text += [str(v) for r in decode_rows((submission or {}).get("rows") or []) for v in r]
    return last_query or contains("\n".join(text), value)


def definition_ids(catalog: dict[str, Any]) -> set[str]:
    return {d["id"] for d in catalog.get("definitions", []) if "id" in d}


def ids_in_query(arguments: dict[str, Any]) -> set[str]:
    """Catalog ids that a layer query selects or filters on; bare names belong to the query's model."""
    query = arguments.get("query")
    query = json.loads(query) if isinstance(query, str) else query
    names = [*(query.get("measures") or []), *(query.get("dimensions") or []),
             *(f["field"] for f in query.get("filters") or [])]
    return {n if "." in n else f"{query['model']}.{n}" for n in names}


def read_turn(turn: dict[str, Any], store: Any, definitions: set[str]) -> dict[str, Any]:
    from grounded_bench.submit_scoring import score_turn
    rescued = rows_of_rejected_submission(turn)
    if rescued:
        turn = {**turn, "submission": rescued}
    scores = score_turn(turn, store.load_rows)
    kind = outcome(turn, scores["submitted"])
    usage = [c["usage"] or {} for c in turn["calls"]]
    good = [q for q in turn["queries"] if q["status"] == "success"]
    return {
        "outcome": kind, "correct": kind == "correct", "wrong": kind == "wrong", "rescued": rescued is not None,
        "last_query": scores["last_query_relaxed"],
        "text_rule": text_rule(turn, store.load_rows(turn["gold"]["rows"]), scores["last_query_relaxed"]),
        "db": turn["db_id"], "difficulty": turn["difficulty"], "steps": turn["steps"],
        "prompt_tokens": sum(u.get("prompt_tokens") or 0 for u in usage),
        "completion_tokens": sum(u.get("completion_tokens") or 0 for u in usage),
        "list_cost": sum(float((u.get("opencode") or {}).get("list_cost") or 0) for u in usage),
        "queries": len(turn["queries"]),
        "errors": Counter(q["error_code"] for q in turn["queries"] if q["status"] != "success"),
        "good_queries": len(good), "definitions_offered": len(definitions),
        "queries_with_definition": sum(bool(ids_in_query(q["arguments"]) & definitions) for q in good) if definitions else 0}


def load(store: Any, run: str, excluded: set[int]) -> Cells:
    cells: Cells = {}
    known: dict[str, set[str]] = {}
    for t in store.turns(run):
        if t["replicate"] != 1 or t["question_id"] in excluded:
            continue
        ids: set[str] = set()
        if t["arm"].startswith("sem"):
            blob = t["hashes"]["catalog"]
            ids = known[blob] if blob in known else known.setdefault(blob, definition_ids(store.get_blob(blob)))
        cells.setdefault((t["model"], t["arm"]), {})[t["question_id"]] = read_turn(t, store, ids)
    return cells


# -- estimates -------------------------------------------------------------------------------------
def estimate(diff: list[int], dbs: list[str]) -> dict[str, Any]:
    """Mean of per-question differences in points, with both bootstrap intervals."""
    d = np.array(diff, dtype=float)

    def points(pair: tuple[float, float]) -> list[float]:
        return [round(100 * x, 2) for x in pair]

    return {"n": len(d), "points": round(100 * float(d.mean()), 2), "ci_questions": points(interval(d)),
            "ci_databases": points(interval(d, dbs))}


def contrast(cells: Cells, model: str, a: str, b: str, measure: str, keep: set[int] | None = None) -> dict[str, Any] | None:
    left, right = cells.get((model, a), {}), cells.get((model, b), {})
    shared = [q for q in sorted(set(left) & set(right)) if (keep is None or q in keep)
              and left[q][measure] is not None and right[q][measure] is not None]
    if not shared:
        return None
    diff = [int(left[q][measure]) - int(right[q][measure]) for q in shared]
    more, fewer = sum(d > 0 for d in diff), sum(d < 0 for d in diff)
    return {"model": model, "a": a, "b": b, "measure": measure, **estimate(diff, [left[q]["db"] for q in shared]),
            "more": more, "fewer": fewer, "p": mcnemar_exact(more, fewer)}


def contrasts(cells: Cells, models: list[str], pairs: tuple, measure: str, adjust: bool = False,
              keep: dict[str, set[int]] | None = None) -> list[dict[str, Any]]:
    out = []
    for a, b in pairs:
        rows = [r for m in models if (r := contrast(cells, m, a, b, measure, keep[m] if keep else None))]
        if adjust:
            for r, p in zip(rows, holm([r["p"] for r in rows])):
                r["p_holm"] = p
        out += rows
    return out


def interactions(cells: Cells, models: list[str]) -> list[dict[str, Any]]:
    """(a - b) of one model minus (a - b) of the other, on questions that all four turns finished."""
    out = []
    for first, second in combinations(models, 2):
        for a, b in MAIN:
            four = [cells.get((m, arm), {}) for m in (first, second) for arm in (a, b)]
            shared = sorted(set.intersection(*map(set, four)))
            if shared:
                diff = [sum(s * int(c[q]["correct"]) for s, c in zip((1, -1, -1, 1), four)) for q in shared]
                out.append({"first": first, "second": second, "a": a, "b": b,
                            **estimate(diff, [four[0][q]["db"] for q in shared])})
    return out


def all_submitted(cells: Cells, models: list[str], arms: list[str]) -> dict[str, set[int]]:
    """Per model, the questions on which every arm of that model submitted (declining is submitting)."""
    return {m: set.intersection(*({q for q, t in cells[(m, a)].items() if t["outcome"] != "not_submitted"}
                                  for a in arms if (m, a) in cells)) for m in models}


# -- description -----------------------------------------------------------------------------------
def describe_arm(turns: list[dict[str, Any]]) -> dict[str, Any]:
    counts, errors = Counter(t["outcome"] for t in turns), sum((t["errors"] for t in turns), Counter())
    queries, good = sum(t["queries"] for t in turns), sum(t["good_queries"] for t in turns)
    out = {"n": len(turns), "outcomes": {o: {"count": counts[o], "percent": round(100 * counts[o] / len(turns), 1)}
                                         for o in OUTCOMES},
           "scored_by_rows_of_rejected_submission": sum(t["rescued"] for t in turns),
           "use": {k: {"median": float(np.median([t[k] for t in turns])), "mean": float(np.mean([t[k] for t in turns]))}
                   for k in ("steps", "prompt_tokens", "completion_tokens", "list_cost")},
           "queries": queries, "failed_queries": sum(errors.values()),
           "top_errors": [{"code": c, "count": n, "percent_of_queries": round(100 * n / queries, 1)}
                          for c, n in errors.most_common(5)]}
    if any(t["definitions_offered"] for t in turns):
        out["definition_use"] = {
            "successful_queries": good, "successful_queries_with_definition": sum(t["queries_with_definition"] for t in turns),
            "turns_with_definition": sum(t["queries_with_definition"] > 0 for t in turns)}
    return out


def accuracy_by(cells: Cells, model: str, arms: list[str], field: str, order: tuple[str, ...] = ()) -> list[dict[str, Any]]:
    found = {t[field] for a in arms for t in cells.get((model, a), {}).values()}
    out = []
    for value in [*[o for o in order if o in found], *sorted(found - set(order))]:
        groups = {a: [t["correct"] for t in cells.get((model, a), {}).values() if t[field] == value] for a in arms}
        out.append({"model": model, field: value, "arms": {
            a: {"n": len(g), "correct": sum(g), "percent": round(100 * sum(g) / len(g), 1)} for a, g in groups.items() if g}})
    return out


def analyse(store: Any, run: str, excluded: set[int]) -> dict[str, Any]:
    cells = load(store, run, excluded)
    if not cells:
        sys.exit(f"no turns in run {run}")
    models = sorted({m for m, _ in cells})
    arms = [a for a in (*grid.ARMS, *grid.EXTRA_ARMS) if any((m, a) in cells for m in models)]
    one_value = {q for c in cells.values() for q, t in c.items() if t["text_rule"] is not None}
    submitted = all_submitted(cells, models, arms)
    return {
        "run": run, "excluded": sorted(excluded), "models": models, "arms": arms,
        "per_arm": [{"model": m, "arm": a, **describe_arm(list(cells[(m, a)].values()))}
                    for m in models for a in arms if (m, a) in cells],
        "main": {k: contrasts(cells, models, MAIN, k, adjust=True) for k in ("correct", "wrong")},
        "secondary": {k: contrasts(cells, models, SECONDARY, k) for k in ("correct", "wrong")},
        "views": {"last query (published rule)": contrasts(cells, models, MAIN, "last_query"),
                  f"text rule ({len(one_value)} one-value questions)": contrasts(cells, models, MAIN, "text_rule"),
                  "questions where every arm submitted": contrasts(cells, models, MAIN, "correct", keep=submitted)},
        "interactions": interactions(cells, models),
        "by_difficulty": [r for m in models for r in accuracy_by(cells, m, arms, "difficulty", DIFFICULTIES)],
        "by_database": [r for m in models for r in accuracy_by(cells, m, arms, "db")]}


# -- printing --------------------------------------------------------------------------------------
def show(r: dict[str, Any], name: str) -> str:
    line = (f"  {name:44}n={r['n']:<4}{r['points']:+6.1f}  questions [{r['ci_questions'][0]:+.1f}, {r['ci_questions'][1]:+.1f}]"
            f"  databases [{r['ci_databases'][0]:+.1f}, {r['ci_databases'][1]:+.1f}]")
    if "p" in r:
        line += f"  more {r['more']} fewer {r['fewer']}  p={r['p']:.4f}"
    return line + (f" Holm p={r['p_holm']:.4f}" if "p_holm" in r else "")


def report(res: dict[str, Any]) -> str:
    out = [f"run {res['run']}" + (f", without questions {res['excluded']}" if res["excluded"] else ""), ""]

    def listed(rows: list[dict[str, Any]]) -> None:
        out.extend(show(r, f"{r['a']} - {r['b']}, {r['model']}") for r in rows)

    out += ["1. OUTCOMES, count and percent of finished turns",
            f"{'model':22}{'arm':16}{'n':>4}" + "".join(f"{o:>16}" for o in OUTCOMES) + f"{'by refused rows':>17}"]
    for r in res["per_arm"]:
        out.append(f"{r['model']:22}{r['arm']:16}{r['n']:4}"
                   + "".join(f"{v['count']:>8}{v['percent']:>7.1f}%" for v in r["outcomes"].values())
                   + f"{r['scored_by_rows_of_rejected_submission']:17}")
    out += ["", "'by refused rows': turns that ended unsubmitted after a refusal for giving both rows and use_query; scored by the rows.",
            "", "Contrasts are in points, paired by question. 95% bootstrap, 10,000 draws, seed 0; exact McNemar p."]
    for title, block in (("2. MAIN CONTRASTS, Holm over the models", res["main"]),
                         ("3. SECONDARY CONTRASTS, p not adjusted", res["secondary"])):
        if block["correct"]:
            out += ["", title]
            for measure, label in (("correct", "correct answers"), ("wrong", "wrong answers (fewer is better)")):
                out.append(f" {label}")
                listed(block[measure])
    out += ["", "4. MAIN CONTRASTS UNDER OTHER SCORING VIEWS, p not adjusted"]
    for name, rows in res["views"].items():
        out.append(f" {name}")
        listed(rows)
    if res["interactions"]:
        out += ["", "5. INTERACTION: contrast in one model minus the same contrast in the other, correct answers"]
        out += [show(r, f"{r['a']} - {r['b']}, {r['first'].split('-')[0]} minus {r['second'].split('-')[0]}")
                for r in res["interactions"]]
    out += ["", "6. EFFORT AND ERRORS PER ARM, median / mean per turn",
            f"{'model':22}{'arm':16}{'steps':>12}{'prompt tokens':>18}{'completion tokens':>19}{'list cost':>20}"]
    for r in res["per_arm"]:
        u = r["use"]
        cell = {k: f"{v['median']:,.0f} / {v['mean']:,.0f}" for k, v in u.items()}
        out.append(f"{r['model']:22}{r['arm']:16}{u['steps']['median']:>6g} / {u['steps']['mean']:.1f}"
                   f"{cell['prompt_tokens']:>18}{cell['completion_tokens']:>19}"
                   f"{u['list_cost']['median']:>11.5f} / {u['list_cost']['mean']:.5f}")
    out.append("")
    for r in res["per_arm"]:
        share = 100 * r["failed_queries"] / r["queries"] if r["queries"] else 0
        codes = ", ".join(f"{e['code']} {e['count']} ({e['percent_of_queries']}%)" for e in r["top_errors"])
        out.append(f"{r['model']:22}{r['arm']:16}{r['failed_queries']} of {r['queries']} queries failed ({share:.1f}%)"
                   + (f": {codes}" if codes else ""))
        if d := r.get("definition_use"):
            out.append(f"{'':38}a definition was used in {d['successful_queries_with_definition']} of "
                       f"{d['successful_queries']} successful queries, and in {d['turns_with_definition']} of {r['n']} turns")
    for title, key, field in (("7a. ACCURACY BY DIFFICULTY (descriptive, no tests)", "by_difficulty", "difficulty"),
                              ("7b. ACCURACY BY DATABASE (descriptive, no tests)", "by_database", "db")):
        out += ["", title, f"{'model':22}{field:26}" + "".join(f"{a:>18}" for a in res["arms"])]
        for r in res[key]:
            shown = [r["arms"].get(a) for a in res["arms"]]
            out.append(f"{r['model']:22}{r[field]:26}" + "".join(
                f"{str(g['correct']) + '/' + str(g['n']):>10}{g['percent']:>7.1f}%" if g else f"{'-':>18}" for g in shown))
    return "\n".join(out)


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("run")
    ap.add_argument("--exclude", default="", help="comma-separated question ids to leave out")
    ap.add_argument("--json", type=Path, help="also write every number here (not inside the results store)")
    args = ap.parse_args()
    if args.json and args.json.resolve().is_relative_to(grid.STORE.resolve()):
        ap.error("--json must not point into the results store")
    grid.load_settings()
    from grounded_bench.results_store import ResultsStore
    res = analyse(ResultsStore(grid.STORE), args.run, {int(i) for i in args.exclude.split(",") if i.strip()})
    print(report(res))
    if args.json:
        args.json.write_text(json.dumps(res, indent=1) + "\n")


if __name__ == "__main__":
    main()
