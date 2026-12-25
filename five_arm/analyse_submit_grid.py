"""Accuracy and paired contrasts of one submit-step run, as plain text. Calls no model.

  python3 analyse_submit_grid.py <run> [--rescore] [--replicate 1] [--exclude 765,1275]
"""

from __future__ import annotations

import argparse
import json
import sys
from math import comb

import numpy as np

import run_submit_grid as grid

CONTRASTS = (("sem", "raw", "interface only"), ("raw_full", "raw", "definitions to read"),
             ("sem_full", "raw_full", "executable with hidden formulas vs written out"))
SECONDARY = (("sem_full", "sem", "what the definitions add inside the layer"),
             ("sem_full_shown", "sem_full", "showing the formulas of executable definitions"),
             ("sem_full_shown", "raw_full", "executable and shown vs written out"))
DRAWS = 10_000


def mcnemar_exact(b: int, c: int) -> float:
    """Two-sided exact p on the discordant questions."""
    n = b + c
    return min(1.0, 2 * sum(comb(n, k) for k in range(min(b, c) + 1)) / 2 ** n) if n else 1.0


def holm(ps: list[float]) -> list[float]:
    out, running = [0.0] * len(ps), 0.0
    for rank, i in enumerate(sorted(range(len(ps)), key=ps.__getitem__)):
        running = max(running, min(1.0, (len(ps) - rank) * ps[i]))
        out[i] = running
    return out


def interval(diff: np.ndarray, groups: list[str] | None = None) -> tuple[float, float]:
    """95% percentile bootstrap of the mean difference over questions, or over whole groups."""
    rng = np.random.default_rng(0)
    if groups is None:
        sums, sizes = diff.astype(float), np.ones(len(diff))
    else:
        names = sorted(set(groups))
        where = np.array([names.index(g) for g in groups])
        sums, sizes = np.bincount(where, diff, len(names)), np.bincount(where, minlength=len(names))
    pick = rng.integers(0, len(sums), (DRAWS, len(sums)))
    low, high = np.percentile(sums[pick].sum(1) / sizes[pick].sum(1), [2.5, 97.5])
    return float(low), float(high)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("run")
    ap.add_argument("--replicate", type=int, default=1)
    ap.add_argument("--rescore", action="store_true", help="recompute the scores from the stored rows first")
    ap.add_argument("--exclude", default="", help="comma-separated question ids to leave out (sensitivity check)")
    args = ap.parse_args()
    excluded = {int(i) for i in args.exclude.split(",") if i.strip()}
    grid.load_settings()
    from grounded_bench.results_store import ResultsStore
    from grounded_bench.submit_scoring import score_turn
    store = ResultsStore(grid.STORE)
    cells: dict[tuple[str, str], dict[int, dict]] = {}
    for t in store.turns(args.run):
        if t["replicate"] == args.replicate and t["question_id"] not in excluded:
            t["s"] = score_turn(t, store.load_rows) if args.rescore else t["scores"]
            t["tokens"] = [sum((c["usage"] or {}).get(k) or 0 for c in t["calls"])
                           for k in ("prompt_tokens", "completion_tokens")]
            cells.setdefault((t["model"], t["arm"]), {})[t["question_id"]] = {
                k: t[k] for k in ("s", "end", "steps", "db_id", "tokens", "calls")}
    if not cells:
        sys.exit(f"no turns in run {args.run}")
    models = sorted({m for m, _ in cells})

    planned: dict[tuple[str, str], set[int]] = {}
    manifest = store.root / args.run / "manifest.json"
    for s in (json.loads(manifest.read_text())["sessions"].values() if manifest.exists() else ()):
        if s["config"]["replicate"] == args.replicate:
            for arm in s["config"]["arms"]:
                planned.setdefault((s["config"]["model"], arm), set()).update(set(s["config"]["question_ids"]) - excluded)
    failed: dict[tuple[str, str], int] = {}
    for a in store.attempts(args.run):
        if a["replicate"] == args.replicate and a["question_id"] not in excluded:
            failed[(a["model"], a["arm"])] = failed.get((a["model"], a["arm"]), 0) + 1

    print(f"run {args.run}, replicate {args.replicate}"
          + (f", without questions {sorted(excluded)}" if excluded else "") + "\n")
    print("ACCURACY (submitted answer is the primary score; missing = no finished turn, infrastructure;\n"
          "none = not submitted, of which large = request too large)")
    print(f"{'model':22}{'arm':10}{'n':>4}{'submitted':>11}{'last query':>12}{'rows':>6}{'query':>7}{'cannot':>8}"
          f"{'none':>6}{'large':>7}{'cut':>5}{'missing':>9}{'failed try':>12}{'steps':>7}{'tok in':>10}{'tok out':>9}")
    for model in models:
        for arm in (*grid.ARMS, *grid.EXTRA_ARMS):
            turns = list(cells.get((model, arm), {}).values())
            if not turns:
                continue
            by = [t["s"]["submitted_by"] for t in turns]
            cut = sum(any(c["finish_reason"] == "length" for c in t["calls"]) for t in turns)
            missing = len(planned.get((model, arm), set()) - set(cells[(model, arm)]))
            print(f"{model:22}{arm:10}{len(turns):4}{100 * np.mean([t['s']['submitted'] for t in turns]):10.1f}%"
                  f"{100 * np.mean([t['s']['last_query_relaxed'] for t in turns]):11.1f}%"
                  f"{by.count('rows'):6}{by.count('query'):7}{by.count('cannot_answer'):8}{by.count('none'):6}"
                  f"{sum(t['end'] == 'too_large' for t in turns):7}{cut:5}"
                  f"{missing:9}{failed.get((model, arm), 0):12}{np.mean([t['steps'] for t in turns]):7.1f}"
                  f"{np.mean([t['tokens'][0] for t in turns]):10.0f}{np.mean([t['tokens'][1] for t in turns]):9.0f}")

    note = f"points, 95% bootstrap ({DRAWS} draws, seed 0), exact McNemar p, Holm over the models"
    for score, title, contrasts in (("submitted", "MAIN CONTRASTS BY SUBMITTED ANSWER (primary)", CONTRASTS),
                                    ("last_query_relaxed", "MAIN CONTRASTS BY LAST QUERY (secondary)", CONTRASTS),
                                    ("submitted", "SECONDARY CONTRASTS BY SUBMITTED ANSWER", SECONDARY)):
        print(f"\n{title}\n{note}")
        for a, b, label in contrasts:
            print_contrast(cells, models, a, b, label, score)
    print_difference_of_differences(cells, models)


def spread(diff: np.ndarray, groups: list[str]) -> str:
    q, g = interval(diff), interval(diff, groups)
    return (f"n={len(diff):<4}{100 * diff.mean():+6.1f}  questions [{100 * q[0]:+.1f}, {100 * q[1]:+.1f}]"
            f"  databases [{100 * g[0]:+.1f}, {100 * g[1]:+.1f}]")


def paired(cells: dict, model: str, arms: list[str], signs: list[int], score: str) -> tuple[np.ndarray, list[str]]:
    """Signed sum of the arms' scores on every question that all of them finished."""
    turns = [cells.get((model, arm), {}) for arm in arms]
    shared = sorted(set.intersection(*map(set, turns)))
    return (np.array([sum(s * int(t[q]["s"][score]) for s, t in zip(signs, turns)) for q in shared], dtype=int),
            [turns[0][q]["db_id"] for q in shared])


def print_contrast(cells: dict, models: list[str], a: str, b: str, label: str, score: str) -> None:
    """Nothing is printed when no model has both arms."""
    rows = [(m, *paired(cells, m, [a, b], [1, -1], score)) for m in models]
    rows = [r for r in rows if len(r[1])]
    ps = [mcnemar_exact(int((d > 0).sum()), int((d < 0).sum())) for _, d, _ in rows]
    if rows:
        print(f"{a} - {b} ({label})")
    for (model, d, dbs), p, p_holm in zip(rows, ps, holm(ps)):
        print(f"  {model:22}{spread(d, dbs)}  won {int((d > 0).sum())} lost {int((d < 0).sum())}"
              f"  p={p:.4f} Holm p={p_holm:.4f}")


def print_difference_of_differences(cells: dict, models: list[str]) -> None:
    rows = [(m, *paired(cells, m, ["sem_full_shown", "raw_full", "sem", "raw"], [1, -1, -1, 1], "submitted"))
            for m in models]
    if any(len(d) for _, d, _ in rows):
        print("\nDIFFERENCE OF DIFFERENCES BY SUBMITTED ANSWER (secondary, exploratory)\n"
              "(sem_full_shown - raw_full) - (sem - raw)")
    for model, d, dbs in rows:
        if len(d):
            print(f"  {model:22}{spread(d, dbs)}")


if __name__ == "__main__":
    main()
