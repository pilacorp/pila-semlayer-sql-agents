"""2 interfaces x 2^3 content factorial: per-cell accuracy, main effects and paired contrasts.

The layer arm may have replicate runs (--layer-rep); each layer cell is then scored per question as the
mean over all runs, so no single run acts as the baseline.

Usage: python summarize_factorial_grid.py results/ablation-261103-grid-ds41 \
           [--layer-rep results/ablation-261108-ds41-layer-rep] [--out stats.json]
"""

from __future__ import annotations

import argparse
import json
import random
from itertools import combinations
from pathlib import Path

from stats_paired_conditions import bootstrap_diff, mcnemar_exact

# content cell -> (raw job, layer job); sem_concepts duplicates sem_metric_concept and is kept as a replicate
CELLS = {
    "none": ("raw", "sem"),
    "metrics": ("raw_metrics", "sem_metrics"),
    "concepts": ("raw_concepts", "sem_concept"),
    "notes": ("raw_note", "sem_note"),
    "metrics+concepts": ("raw_metric_concept", "sem_metric_concept"),
    "metrics+notes": ("raw_metric_note", "sem_metric_note"),
    "concepts+notes": ("raw_concept_note", "sem_concept_note"),
    "full": ("raw_full", "sem_full"),
}
FACTORS = {"metrics": "m", "concepts": "c", "notes": "d"}
FACTOR_CELLS = {"none": "", "metrics": "m", "concepts": "c", "notes": "d", "metrics+concepts": "mc",
                "metrics+notes": "md", "concepts+notes": "cd", "full": "mcd"}


def load(run: Path, job: str) -> dict:
    rows = (json.loads(line) for line in (run / job / "turns.jsonl").read_text().splitlines() if line.strip())
    return {r["question_id"]: r for r in rows}


def correct(d: dict) -> dict[int, float]:
    """Errored turns count as wrong."""
    return {q: float(bool(r.get("correct"))) for q, r in d.items()}


def averaged(runs: list[dict]) -> dict[int, float]:
    """Per-question mean correctness over replicate runs, on the questions every run has."""
    qids = set.intersection(*(set(r) for r in runs))
    return {q: sum(r[q] for r in runs) / len(runs) for q in qids}


def contrast(by: dict, a: str, b: str) -> dict:
    """b - a over the shared questions; exact McNemar only when both cells are single runs (0/1)."""
    qids = sorted(set(by[a]) & set(by[b]))
    pairs = [(by[a][q], by[b][q]) for q in qids]
    lo, hi = bootstrap_diff(pairs)
    out = {"a": a, "b": b, "n": len(pairs), "diff_pp": round(100 * sum(y - x for x, y in pairs) / len(pairs), 1),
           "ci95_pp": [round(100 * lo, 1), round(100 * hi, 1)]}
    if all(v in (0.0, 1.0) for p in pairs for v in p):
        only_a, only_b = sum(x > y for x, y in pairs), sum(y > x for x, y in pairs)
        out["p"] = round(mcnemar_exact(only_a, only_b), 4)
        out["disagree_pct"] = round(100 * (only_a + only_b) / len(pairs), 1)
    return out


def bootstrap_p(diffs: list[float], iters: int = 20000, seed: int = 0) -> float:
    """Two-sided p from a bootstrap of the mean-centred per-question differences (null: mean 0)."""
    rng, n = random.Random(seed), len(diffs)
    mean = sum(diffs) / n
    centred = [d - mean for d in diffs]
    hits = sum(abs(sum(centred[rng.randrange(n)] for _ in range(n)) / n) >= abs(mean) for _ in range(iters))
    return (hits + 1) / (iters + 1)


def main_effect(cell_scores: dict[str, dict[int, float]], factor: str) -> dict:
    """Mean of the four cells containing the factor minus the four without it, paired per question."""
    with_f = [c for c, f in FACTOR_CELLS.items() if factor in f]
    without = [c for c, f in FACTOR_CELLS.items() if factor not in f]
    qids = sorted(set.intersection(*(set(cell_scores[c]) for c in FACTOR_CELLS)))
    per_q = {q: (sum(cell_scores[c][q] for c in without) / 4, sum(cell_scores[c][q] for c in with_f) / 4)
             for q in qids}
    out = contrast({"without": {q: v[0] for q, v in per_q.items()},
                    "with": {q: v[1] for q, v in per_q.items()}}, "without", "with")
    out["p_boot"] = round(bootstrap_p([w - wo for wo, w in per_q.values()]), 4)
    return out


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("run", type=Path)
    ap.add_argument("--layer-rep", type=Path, action="append", default=[],
                    help="replicate run(s) holding all eight layer cells")
    ap.add_argument("--out", type=Path)
    args = ap.parse_args()

    raw = {k: correct(load(args.run, r)) for k, (r, _) in CELLS.items()}
    layer_runs = {k: [correct(load(args.run, s))] + [correct(load(rep, s)) for rep in args.layer_rep]
                  for k, (_, s) in CELLS.items()}
    layer = {k: averaged(v) for k, v in layer_runs.items()}

    acc = lambda d: round(100 * sum(d.values()) / len(d), 1)  # noqa: E731
    out: dict = {
        "layer_runs": 1 + len(args.layer_rep),
        "cells": {k: {"raw": acc(raw[k]), "layer_runs": [acc(r) for r in layer_runs[k]], "layer": acc(layer[k])}
                  for k in CELLS},
        "interface_gain": {k: contrast({"raw": raw[k], "layer": layer[k]}, "raw", "layer") for k in CELLS},
        "main_effects": {arm: {f: main_effect(scores, code) for f, code in FACTORS.items()}
                         for arm, scores in (("raw", raw), ("layer", layer))},
        "layer_pairwise_content": sorted(
            (contrast(layer, a, b) for a, b in combinations([k for k in CELLS if k != "none"], 2)),
            key=lambda r: (r.get("p", 1.0), -abs(r["diff_pp"]))),
    }
    if args.layer_rep:
        # replicate agreement: first run vs each replicate, per layer cell
        out["layer_replicate"] = {
            k: [contrast({"first": runs[0], "rep": rep}, "first", "rep") for rep in runs[1:]]
            for k, runs in layer_runs.items()}
    text = json.dumps(out, indent=1)
    if args.out:
        args.out.write_text(text)
    print(text)


if __name__ == "__main__":
    main()
