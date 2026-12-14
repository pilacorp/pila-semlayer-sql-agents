"""Shared loader + bootstrap for the reanalysis of the 4-model x 2-arm x 8-content grid (no model calls).

Per question: raw score = the single raw run (0/1), layer score = mean of the two layer runs (0, 0.5, 1).
Turns that are missing a correct flag or errored count as wrong. Accuracy is always over all 193 questions.
"""

from __future__ import annotations

import json
import random
from pathlib import Path

EXP = Path(__file__).resolve().parents[1]
RES = EXP / "results"
SEED = 20261201  # runbook seed; the paper's own CIs were computed with seed 0 (stats_paired_conditions)
ITERS = 10_000

# paper cell name -> (raw job dir, layer job dir); sem_concepts in the DS/Qwen grids is an extra replicate, unused
CELLS = {"none": ("raw", "sem"), "m": ("raw_metrics", "sem_metrics"), "c": ("raw_concepts", "sem_concept"),
         "d": ("raw_note", "sem_note"), "m+c": ("raw_metric_concept", "sem_metric_concept"),
         "m+d": ("raw_metric_note", "sem_metric_note"), "c+d": ("raw_concept_note", "sem_concept_note"),
         "m+c+d": ("raw_full", "sem_full")}
MODELS = {"ds41": ("ablation-261103-grid-ds41", "ablation-261108-ds41-layer-rep"),
          "qwen": ("ablation-261103-grid-qwen", "ablation-261108-qwen-layer-rep"),
          "haiku": ("ablation-261110-grid-haiku", "ablation-261110-grid-haiku-layer-rep"),
          "luna": ("ablation-261109-grid-luna", "ablation-261109-grid-luna-layer-rep")}
LABEL = {"ds41": "DeepSeek V4.1 Flash", "qwen": "Qwen3.8-flash", "haiku": "Claude Haiku 5.5", "luna": "GPT-6 Luna"}
FACTOR = {"m": "m", "c": "c", "d": "d"}


# abstention rules shared by E4 and X1 (same as plans/261110-2300-four-model-redraft/abstention_cost.py)
GUARD = ("multiply root rows", "multiple semantic relationship paths", "no semantic relationship")
OFF_TOPIC = ("i can help analyze", "i can help with questions", "i can only help", "business data", "semantic data",
             "i'm here to answer questions about", "can’t weigh in", "can't weigh in", "i can help answer questions about")


def off_topic(r: dict) -> bool:
    return r.get("n_queries", 0) == 0 and any(w in (r.get("answer") or "").lower() for w in OFF_TOPIC)


def guarded(r: dict) -> bool:
    return any(any(k in c for k in GUARD) for c in (r.get("error_codes") or []) if c)


def truthy(v) -> bool:
    return v is True or v == "True"


def load_rows(run: str, job: str) -> dict[int, dict]:
    path = RES / run / job / "turns.jsonl"
    return {r["question_id"]: r for r in map(json.loads, filter(str.strip, path.read_text().splitlines()))}


def strict_from_e1(path: Path = RES / "reanalysis-261130-e1" / "E1-turns.jsonl"):
    """Score fn for load_model: strict (BIRD EX) flag of the re-executed turn; turns without SQL are False."""
    flag = {(t["run"], t["job"], t["question_id"]): t["strict"] for t in map(json.loads, path.read_text().splitlines())}
    return lambda row, run, job: float(flag[(run, job, row["question_id"])])


def relaxed_logged(row: dict, run: str, job: str) -> float:
    return float(truthy(row.get("correct")))


def load_model(model: str, score=relaxed_logged) -> dict:
    """{cell: {"raw": {q: s}, "layer": {q: mean}, "raw_rows": {...}, "layer_rows": [run1, run2]}}.

    `score(row, run_dir, job)` returns a 0/1 score; swap it for strict scoring (E1)."""
    run1, rep = MODELS[model]
    out = {}
    for cell, (rj, lj) in CELLS.items():
        raw, l1, l2 = load_rows(run1, rj), load_rows(run1, lj), load_rows(rep, lj)
        assert set(raw) == set(l1) == set(l2), (model, cell, "question sets differ")
        out[cell] = {"raw": {q: score(r, run1, rj) for q, r in raw.items()},
                     "layer": {q: (score(l1[q], run1, lj) + score(l2[q], rep, lj)) / 2 for q in raw},
                     "raw_rows": raw, "layer_rows": [l1, l2]}
    return out


def qids_of(grid: dict) -> list[int]:
    return sorted(grid["none"]["raw"])


def pct(xs) -> float:
    xs = list(xs)
    return 100 * sum(xs) / len(xs)


def boot_mean_ci(diffs: list[float], seed: int = SEED, iters: int = ITERS) -> tuple[float, float]:
    """95% percentile CI of the mean of paired per-question differences.

    Same draws and percentile indices as stats_paired_conditions.bootstrap_diff, so seed=0 reproduces the paper."""
    rng, n = random.Random(seed), len(diffs)
    means = sorted(sum(diffs[rng.randrange(n)] for _ in range(n)) / n for _ in range(iters))
    return means[int(0.025 * iters)], means[int(0.975 * iters) - 1]


def effect(diffs: list[float], seed: int = SEED) -> dict:
    """Mean difference in pp with unrounded CI (runbook asks for raw numbers in JSON)."""
    lo, hi = boot_mean_ci(diffs, seed)
    return {"n": len(diffs), "pp": 100 * sum(diffs) / len(diffs), "ci95": [100 * lo, 100 * hi],
            "ci_excludes_0": lo > 0 or hi < 0}


def gain_diffs(grid: dict, cells, qids) -> list[float]:
    """Per question: mean over `cells` of (layer - raw)."""
    cells = list(cells)
    return [sum(grid[c]["layer"][q] - grid[c]["raw"][q] for c in cells) / len(cells) for q in qids]


def main_effect_diffs(grid: dict, arm: str, factor: str, qids) -> list[float]:
    """Per question: mean of the 4 cells with the factor minus the 4 without, in one arm."""
    with_f = [c for c in CELLS if factor in c.split("+")]
    without = [c for c in CELLS if factor not in c.split("+")]
    return [sum(grid[c][arm][q] for c in with_f) / 4 - sum(grid[c][arm][q] for c in without) / 4 for q in qids]


def fmt(e: dict) -> str:
    return f"{e['pp']:+.1f} [{e['ci95'][0]:.1f}, {e['ci95'][1]:.1f}]"


def write(out_dir: Path, name: str, text: str) -> None:
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / name).write_text(text)


if __name__ == "__main__":
    assert boot_mean_ci([0.0] * 10, iters=100) == (0.0, 0.0)
    assert main_effect_diffs({c: {"raw": {1: float("m" in c)}} for c in CELLS}, "raw", "m", [1]) == [1.0]
    print("ok")
