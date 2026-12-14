"""Coverage tier: the questions the layer's query language cannot express.

Compares, for each model run on data/coverage_questions.json, the raw-SQL arm with the layer arm,
by difficulty, and estimates accuracy over the whole benchmark (expressible 193 + coverage 283).

Usage: python3 summarize_coverage.py [run ...]
"""

from __future__ import annotations

import glob
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
EXPRESSIBLE = {"n": 193, "acc": {"DeepSeek": 49.2, "Qwen": 48.2}, "raw": {"DeepSeek": 31.6, "Qwen": 31.1}}
DIFFS = ("simple", "moderate", "challenging")


def load(run: str, sub: str) -> list[dict]:
    return [json.loads(line) for p in glob.glob(str(ROOT / "results" / run / sub / "turns.jsonl"))
            for line in Path(p).read_text().splitlines()]


def agg(rows: list[dict]) -> dict:
    n = len(rows)
    return {"n": n, "acc": 100 * sum(bool(r.get("correct")) for r in rows) / n,
            "ans": 100 * sum(bool(r.get("answered")) for r in rows) / n,
            "by": {d: (len(rs), 100 * sum(bool(r.get("correct")) for r in rs) / len(rs))
                   for d in DIFFS for rs in [[r for r in rows if r["difficulty"] == d]]}}


def division_ids() -> set[int]:
    """Questions whose gold SQL divides; the tier-2 layer has no calculated field or ratio metric."""
    import sqlglot
    from sqlglot import exp
    qs = json.loads((ROOT / "data/coverage_questions.json").read_text())
    return {q["question_id"] for q in qs
            if any(True for _ in sqlglot.parse_one(q["SQL"], read="postgres").find_all(exp.Div))}


def split_by_division(raw_rows: list[dict], lay_rows: list[dict]) -> None:
    from stats_paired_conditions import bootstrap_diff, mcnemar_exact
    div, lay = division_ids(), {r["question_id"]: bool(r["correct"]) for r in lay_rows}
    raw = {r["question_id"]: bool(r["correct"]) for r in raw_rows}
    for name, keep in (("gold divides", lambda q: q in div), ("no division", lambda q: q not in div)):
        pairs = [(int(raw[q]), int(lay[q])) for q in sorted(raw) if keep(q)]
        b, c = sum(x > y for x, y in pairs), sum(y > x for x, y in pairs)
        lo, hi = bootstrap_diff(pairs)
        print(f"  {name:12s} n={len(pairs):3d}  raw {100 * sum(x for x, _ in pairs) / len(pairs):5.1f}"
              f"  layer {100 * sum(y for _, y in pairs) / len(pairs):5.1f}"
              f"  diff {100 * (c - b) / len(pairs):+5.1f} CI [{100 * lo:.1f}, {100 * hi:.1f}]"
              f"  McNemar p={mcnemar_exact(b, c):.4f}")


def main() -> None:
    runs = sys.argv[1:] or ["ablation-261028-coverage-ds", "ablation-261028-coverage-qwen"]
    name_of = {"ablation-261028-coverage-ds": "DeepSeek", "ablation-261028-coverage-qwen": "Qwen"}
    for run in runs:
        raw_rows, lay_rows = load(run, "no_semantic"), load(run, "semantic_full")
        raw, lay = agg(raw_rows), agg(lay_rows)
        model = name_of.get(run, run)
        print(f"\n## {model}  (n={raw['n']})")
        print(f"raw: acc {raw['acc']:.1f} answered {raw['ans']:.1f} | layer: acc {lay['acc']:.1f} answered {lay['ans']:.1f}")
        for d in DIFFS:
            print(f"  {d:12s} n={raw['by'][d][0]:3d}  raw {raw['by'][d][1]:5.1f}  layer {lay['by'][d][1]:5.1f}")
        total = EXPRESSIBLE["n"] + raw["n"]
        for arm, cov, key in (("raw", raw["acc"], "raw"), ("layer", lay["acc"], "acc")):
            full = (EXPRESSIBLE["n"] * EXPRESSIBLE[key][model] + raw["n"] * cov) / total
            print(f"  whole benchmark ({total} q), {arm}: {full:.1f}%")
        split_by_division(raw_rows, lay_rows)


if __name__ == "__main__":
    main()
