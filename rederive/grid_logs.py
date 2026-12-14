"""Shared loaders for the independent re-derivation (M1): runs, cells, turn logs, questions."""
from __future__ import annotations

import json
from pathlib import Path

EXP = Path(__file__).resolve().parents[1]
RES = EXP / "results"
OUT = RES / "rederive-261201"

MODELS = ["ds41", "qwen", "haiku", "luna"]  # paper order: DeepSeek, Qwen, Haiku, Luna
RUNS = {"ds41": ("ablation-261103-grid-ds41", "ablation-261108-ds41-layer-rep"),
        "qwen": ("ablation-261103-grid-qwen", "ablation-261108-qwen-layer-rep"),
        "haiku": ("ablation-261110-grid-haiku", "ablation-261110-grid-haiku-layer-rep"),
        "luna": ("ablation-261109-grid-luna", "ablation-261109-grid-luna-layer-rep")}
# paper cell -> (raw job, layer job); job sem_concepts (extra DS/Qwen replicate) is ignored
CELLS = {"none": ("raw", "sem"), "m": ("raw_metrics", "sem_metrics"), "c": ("raw_concepts", "sem_concept"),
         "d": ("raw_note", "sem_note"), "m+c": ("raw_metric_concept", "sem_metric_concept"),
         "m+d": ("raw_metric_note", "sem_metric_note"), "c+d": ("raw_concept_note", "sem_concept_note"),
         "m+c+d": ("raw_full", "sem_full")}

QUESTIONS = {str(q["question_id"]): q for q in json.loads((EXP / "data/eligible_questions.json").read_text())}
QIDS = sorted(QUESTIONS, key=int)
assert len(QIDS) == 193


def truthy(v) -> bool:
    return v is True or v == "True"


def load(run: str, job: str) -> dict[str, dict]:
    """question_id -> turn record (last record wins if a question was re-run)."""
    rows = (json.loads(x) for x in (RES / run / job / "turns.jsonl").read_text().splitlines() if x.strip())
    return {str(r["question_id"]): r for r in rows}


def jobs(model: str):
    """Yield (arm, cell, run_no, run, job) for the 8 raw cells (run 1) and 8 layer cells x 2 runs."""
    r1, rep = RUNS[model]
    for cell, (rj, lj) in CELLS.items():
        yield "raw", cell, 1, r1, rj
        yield "layer", cell, 1, r1, lj
        yield "layer", cell, 2, rep, lj


# ---- statistics (seed 0, 10,000 resamples, percentile CI as in stats_paired_conditions.bootstrap_diff)
import random  # noqa: E402

ITERS = 10000


def boot_ci(vals: list[float], iters: int = ITERS, seed: int = 0) -> tuple[float, float]:
    """Percentile CI of the mean of per-question values, questions resampled with replacement."""
    rng, n = random.Random(seed), len(vals)
    means = sorted(sum(vals[rng.randrange(n)] for _ in range(n)) / n for _ in range(iters))
    return means[int(0.025 * iters)], means[int(0.975 * iters) - 1]


def cluster_ci(vals: dict[str, float], iters: int = ITERS, seed: int = 0) -> tuple[float, float]:
    """Resample the 11 databases with replacement, keep all their questions; statistic = pooled per-question mean."""
    dbs = sorted({QUESTIONS[q]["db_id"] for q in vals})
    s = {d: sum(v for q, v in vals.items() if QUESTIONS[q]["db_id"] == d) for d in dbs}
    n = {d: sum(QUESTIONS[q]["db_id"] == d for q in vals) for d in dbs}
    rng, k, stats = random.Random(seed), len(dbs), []
    for _ in range(iters):
        draw = [dbs[rng.randrange(k)] for _ in range(k)]
        stats.append(sum(s[d] for d in draw) / sum(n[d] for d in draw))
    stats.sort()
    return stats[int(0.025 * iters)], stats[int(0.975 * iters) - 1]


def pct(x: float) -> float:
    return round(100 * x, 1)


def summary(vals: dict[str, float] | list[float]) -> dict:
    """Mean and question-bootstrap CI in pp, questions in numeric id order."""
    v = [vals[q] for q in sorted(vals, key=int)] if isinstance(vals, dict) else vals
    lo, hi = boot_ci(v)
    return {"pp": pct(sum(v) / len(v)), "ci": [pct(lo), pct(hi)], "n": len(v)}


assert boot_ci([1.0] * 5) == (1.0, 1.0)
