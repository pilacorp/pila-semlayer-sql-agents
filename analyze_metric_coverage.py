"""Where do the (b) evidence metrics help or hurt? Coverage of each question by a kept metric, metric use by
the agent, per-DB / difficulty / answered-rate / query-count breakdowns of the a/b/c ablation.

Usage: python analyze_metric_coverage.py results/ablation-<run>   (writes <run>/analysis/*.json)
"""

from __future__ import annotations

import argparse
import json
import re
from collections import Counter, defaultdict
from pathlib import Path
from statistics import mean, median

import yaml

from stats_paired_conditions import compare

ROOT = Path(__file__).resolve().parent
A, B, C, FULL, RAW = "a_tables_columns", "b_plus_metrics", "c_plus_concepts", "semantic_full", "no_semantic"
AGG_SQL = {"count": "count", "count_distinct": "count", "sum": "sum", "avg": "avg", "min": "min", "max": "max"}


def load_turns(run: Path) -> dict[str, dict[str, dict]]:
    by: dict[str, dict[str, dict]] = defaultdict(dict)
    for job in ("semantic_components", "semantic_full", "no_semantic"):
        for line in (run / job / "turns.jsonl").read_text().splitlines():
            if line.strip():
                r = json.loads(line)
                by[r["condition"]][str(r["question_id"])] = r
    return by


def layer(run: Path, db: str, cond: str) -> dict:
    return yaml.safe_load((run / "cache" / f"mdl_{db}_{cond}.yaml").read_text())


def norm_sql(sql: str) -> str:
    return re.sub(r"[`\"]", "", sql.lower())


def metric_cover(key: str, m: dict, gold: str) -> str | None:
    """'exact' = gold computes this aggregate on this field (+ filter literals); 'argmax' = gold gets the extreme
    row via ORDER BY field LIMIT 1 (max/min metrics); None = not covered.
    shortcut: regex over gold SQL, not a parser; reviewed by hand on the covered list (see `covered_questions`)."""
    model = m["model"]
    if not re.search(rf"\b(from|join)\s+{model}\b", gold):
        return None
    if m.get("expression"):
        func = re.match(r"\s*(\w+)\s*\(", m["expression"]).group(1).lower()
        fields = re.findall(r"\{(\w+)\}", m["expression"])
    else:
        func, fields = AGG_SQL[m["aggregation"]], [m.get("field", "")]
    filters_ok = all(f["field"].lower() in gold and str(f["value"]).lower()[:7] in gold for f in m.get("filters") or [])
    if not filters_ok:
        return None
    if all(re.search(rf"\b{func}\s*\((?:[^()]|\([^()]*\))*\b{fld.lower()}\b", gold) for fld in fields):
        return "exact"
    if func in ("max", "min") and not m.get("filters") and len(fields) == 1:
        # extreme row: ORDER BY <field> [ASC|DESC] [NULLS FIRST|LAST] LIMIT 1, direction matching the aggregate
        # (the old single regex missed "DESC NULLS LAST LIMIT 1" and let a DESC order count for a min metric)
        for mo in re.finditer(rf"order\s+by\s+[\w.]*\b{fields[0].lower()}\b([^,]*?)\s+limit\s+1\b", gold):
            if (re.search(r"\bdesc\b", mo.group(1)) is not None) == (func == "max"):
                return "argmax"
    return None


def redundant_with_a(m: dict, a_metrics: dict) -> bool:
    """True when layer (a) already had the same plain aggregate (the generic schema metrics)."""
    if m.get("filters") or m.get("expression"):
        return False
    return any(x.get("model") == m["model"] and x.get("field") == m.get("field") and x.get("aggregation") == m["aggregation"]
               and not x.get("filters") for x in a_metrics.values())


def used_metrics(turn: dict, names: set[str]) -> list[str]:
    sql = (turn.get("final_sql") or "").lower()
    maps = " ".join(str(t.get("maps_to", "")) for t in turn.get("term_mapping") or []).lower()
    return sorted(n for n in names if re.search(rf"\bas\s+{n.split('.')[1].lower()}\b", sql) or n.lower() in maps)


def paired(by_ok: dict, a: str, b: str, qids) -> dict | None:
    qids = set(qids)
    return compare(by_ok, a, b, qids) if qids else None


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("run_dir", type=Path)
    args = ap.parse_args()
    run, out_dir = args.run_dir, args.run_dir / "analysis"
    out_dir.mkdir(exist_ok=True)
    turns = load_turns(run)
    ok = {c: {q: bool(r.get("correct")) for q, r in rs.items()} for c, rs in turns.items()}
    questions = {str(q["question_id"]): q for q in json.loads((ROOT / "data/eligible_questions.json").read_text())}
    dbs = sorted({q["db_id"] for q in questions.values()})

    # --- layer contents per DB
    new_metrics, per_db_layer = {}, {}
    for db in dbs:
        la, lb, lc = layer(run, db, A), layer(run, db, B), layer(run, db, C)
        new_metrics[db] = {k: lb["metrics"][k] for k in set(lb["metrics"]) - set(la["metrics"])}
        concepts = [f"{m}.{f}" for m, md in lc["models"].items() for f, fd in md["fields"].items() if fd.get("calculated")
                    and f not in lb["models"][m]["fields"]]
        ev = json.loads((run / "cache" / f"evidence_objects_{db}.json").read_text())
        per_db_layer[db] = {"n_questions": sum(q["db_id"] == db for q in questions.values()),
                            "metrics_generated": len(ev["metrics"]), "metrics_kept": len(new_metrics[db]),
                            "metrics_redundant_with_a": sum(redundant_with_a(m, la["metrics"]) for m in new_metrics[db].values()),
                            "concepts_generated": len(ev["concepts"]), "concepts_kept": len(concepts),
                            "b_layer_identical_to_a": la == lb}

    # --- coverage + use per question
    rows = {}
    for q, qq in questions.items():
        gold, db = norm_sql(qq["SQL"]), qq["db_id"]
        cov = {k: c for k, m in new_metrics[db].items() if (c := metric_cover(k, m, gold))}
        names = set(new_metrics[db])
        rows[q] = {"db": db, "difficulty": qq["difficulty"],
                   "coverage": "exact" if "exact" in cov.values() else ("argmax" if cov else "none"),
                   "covering_metrics": sorted(cov), "b_used_new_metrics": used_metrics(turns[B][q], names),
                   "c_used_new_metrics": used_metrics(turns[C][q], names),
                   **{f"ok_{c}": ok[c][q] for c in (RAW, A, B, C, FULL)},
                   **{f"nq_{c}": turns[c][q].get("n_queries") for c in (A, B, C)},
                   **{f"answered_{c}": bool(turns[c][q].get("answered")) for c in (A, B, C)}}

    def sel(pred):
        return [q for q, r in rows.items() if pred(r)]

    identical = {db for db, v in per_db_layer.items() if v["b_layer_identical_to_a"]}
    groups = {
        "covered_exact": sel(lambda r: r["coverage"] == "exact"),
        "covered_exact_or_argmax": sel(lambda r: r["coverage"] != "none"),
        "uncovered_all": sel(lambda r: r["coverage"] == "none"),
        "uncovered_in_db_with_metrics": sel(lambda r: r["coverage"] == "none" and r["db"] not in identical),
        "db_b_identical_to_a (noise floor)": sel(lambda r: r["db"] in identical),
        "b_used_any_new_metric": sel(lambda r: bool(r["b_used_new_metrics"])),
        "b_used_no_new_metric": sel(lambda r: not r["b_used_new_metrics"]),
    }
    cover_stats = {g: {"a_vs_b": paired(ok, A, B, qs), "b_vs_c": paired(ok, B, C, qs), "a_vs_full": paired(ok, A, FULL, qs)}
                   for g, qs in groups.items()}
    covered = groups["covered_exact_or_argmax"]
    use = {"covered_n": len(covered),
           "b_used_covering_metric": sum(bool(set(rows[q]["covering_metrics"]) & set(rows[q]["b_used_new_metrics"])) for q in covered),
           "b_used_any_new_metric_on_covered": sum(bool(rows[q]["b_used_new_metrics"]) for q in covered),
           "b_used_new_metric_on_uncovered": sum(bool(rows[q]["b_used_new_metrics"]) for q in groups["uncovered_all"]),
           "acc_b_when_used_covering": None}
    used_cov = [q for q in covered if set(rows[q]["covering_metrics"]) & set(rows[q]["b_used_new_metrics"])]
    if used_cov:
        use["acc_b_when_used_covering"] = round(100 * mean(ok[B][q] for q in used_cov), 1)

    # --- the a-right / b-wrong questions
    a_only = []
    for q in sorted(q for q in rows if ok[A][q] and not ok[B][q]):
        ta, tb = turns[A][q], turns[B][q]
        a_only.append({"qid": q, "db": rows[q]["db"], "difficulty": rows[q]["difficulty"], "question": questions[q]["question"],
                       "layer_identical": rows[q]["db"] in identical, "coverage": rows[q]["coverage"],
                       "b_used_new_metrics": rows[q]["b_used_new_metrics"], "answered_b": bool(tb.get("answered")),
                       "nq_a": ta.get("n_queries"), "nq_b": tb.get("n_queries"), "errors_b": tb.get("error_codes"),
                       "gold": questions[q]["SQL"], "sql_a": ta.get("final_sql"), "sql_b": tb.get("final_sql")})

    # --- T-stats-components
    pairs = [(A, B), (B, C), (A, C), (A, FULL), (RAW, A)]
    per_db = {db: {f"{x}_vs_{y}": paired(ok, x, y, sel(lambda r, db=db: r["db"] == db)) for x, y in pairs} for db in dbs}
    leave_one_out = {db: paired(ok, A, B, sel(lambda r, db=db: r["db"] != db))["diff_pp"] for db in dbs}
    by_diff = {d: {f"{x}_vs_{y}": paired(ok, x, y, sel(lambda r, d=d: r["difficulty"] == d)) for x, y in pairs[:3]}
               for d in ("simple", "moderate", "challenging")}
    answered = {}
    for c in (A, B, C):
        ans = [q for q in rows if rows[q][f"answered_{c}"]]
        answered[c] = {"answered_pct": round(100 * len(ans) / len(rows), 1),
                       "acc_given_answered": round(100 * mean(ok[c][q] for q in ans), 1)}
    both = sel(lambda r: r[f"answered_{A}"] and r[f"answered_{B}"] and r[f"answered_{C}"])
    answered["paired_on_answered_by_all_three"] = {"a_vs_b": paired(ok, A, B, both), "b_vs_c": paired(ok, B, C, both)}

    nq = {}
    for c in (A, B, C):
        right = [rows[q][f"nq_{c}"] or 0 for q in rows if ok[c][q]]
        wrong = [rows[q][f"nq_{c}"] or 0 for q in rows if not ok[c][q]]
        buckets = defaultdict(list)
        for q in rows:
            n = rows[q][f"nq_{c}"] or 0
            buckets["0" if n == 0 else "1" if n == 1 else "2-3" if n <= 3 else "4-7" if n <= 7 else "8+"].append(ok[c][q])
        nq[c] = {"mean": round(mean(right + wrong), 2), "median": median(right + wrong),
                 "mean_if_correct": round(mean(right), 2), "mean_if_wrong": round(mean(wrong), 2),
                 "step_cap": sum(bool(turns[c][q].get("step_cap")) for q in rows),
                 "top5_share_of_queries": round(sum(sorted(right + wrong)[-5:]) / max(1, sum(right + wrong)), 2),
                 "acc_by_nq": {k: {"n": len(v), "acc": round(100 * mean(v), 1)} for k, v in sorted(buckets.items())}}
    more = sel(lambda r: (r[f"nq_{C}"] or 0) > (r[f"nq_{B}"] or 0))
    nq["c_more_queries_than_b"] = {"b_vs_c": paired(ok, B, C, more)}
    nq["c_not_more_queries_than_b"] = {"b_vs_c": paired(ok, B, C, set(rows) - set(more))}

    out = {"per_db_layer": per_db_layer, "coverage_counts": Counter(r["coverage"] for r in rows.values()),
           "paired_by_group": cover_stats, "metric_use": use, "a_right_b_wrong": a_only,
           "covered_questions": [{"qid": q, **{k: rows[q][k] for k in ("db", "coverage", "covering_metrics", "b_used_new_metrics",
                                                                       f"ok_{A}", f"ok_{B}")}, "gold": questions[q]["SQL"]}
                                 for q in covered]}
    stats = {"per_db": per_db, "a_vs_b_leave_one_db_out_diff_pp": leave_one_out, "by_difficulty": by_diff,
             "answered": answered, "n_queries": nq}
    (out_dir / "metric_coverage.json").write_text(json.dumps(out, indent=1, ensure_ascii=False))
    (out_dir / "stats_components.json").write_text(json.dumps(stats, indent=1, ensure_ascii=False))
    (out_dir / "per_question.json").write_text(json.dumps(rows, indent=1, ensure_ascii=False))

    def line(name, s):
        if s:
            print(f"  {name:<40} n={s['n']:>3} {s['acc_a']:>5}->{s['acc_b']:<5} {s['diff_pp']:+6}pp CI{s['ci95_pp']} p={s['p_mcnemar']}")
    print("layers:", json.dumps(per_db_layer))
    print("coverage:", dict(out["coverage_counts"]), "use:", use)
    for g, s in cover_stats.items():
        line(f"a->b {g}", s["a_vs_b"])
        line(f"b->c {g}", s["b_vs_c"])
    for db, s in per_db.items():
        line(f"a->b {db}", s[f"{A}_vs_{B}"])
    print("leave-one-out a->b:", leave_one_out)
    print("answered:", json.dumps(answered, default=str)[:600])
    print("nq:", json.dumps({c: nq[c] for c in (A, B, C)}))
    line("b->c when c ran more queries", nq["c_more_queries_than_b"]["b_vs_c"])
    line("b->c otherwise", nq["c_not_more_queries_than_b"]["b_vs_c"])


if __name__ == "__main__":
    _m = {"model": "results", "aggregation": "max", "field": "points"}
    assert metric_cover("k", _m, "select max(t.points) from results as t") == "exact"
    assert metric_cover("k", _m, "select driverid from results order by points desc limit 1") == "argmax"
    assert metric_cover("k", _m, "select max(points) from races") is None
    assert metric_cover("k", _m, "select driverid from results order by points desc nulls last limit 1") == "argmax"
    assert metric_cover("k", _m, "select driverid from results order by points limit 1") is None
    _n = {"model": "results", "aggregation": "min", "field": "points"}
    assert metric_cover("k", _n, "select driverid from results order by points asc nulls last limit 1") == "argmax"
    assert metric_cover("k", _n, "select driverid from results order by points desc limit 1") is None
    main()
