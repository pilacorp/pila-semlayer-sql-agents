"""Paired significance between ablation conditions: same questions, so McNemar (exact binomial on the
discordant pairs) plus a paired bootstrap CI of the accuracy difference, overall and per difficulty.

Usage: python stats_paired_conditions.py results/ablation-<run> [--out stats.json]
"""

from __future__ import annotations

import argparse
import json
import random
from itertools import combinations
from math import comb
from pathlib import Path

ORDER = ["no_semantic", "a_tables_columns", "b_plus_metrics", "c_plus_concepts", "b_heldout", "c_heldout", "semantic_full"]


def mcnemar_exact(b: int, c: int) -> float:
    """Two-sided exact McNemar p-value: b = only A right, c = only B right."""
    n = b + c
    if n == 0:
        return 1.0
    tail = sum(comb(n, k) for k in range(min(b, c) + 1)) / 2 ** n
    return min(1.0, 2 * tail)


def bootstrap_diff(pairs: list[tuple[int, int]], iters: int = 10000, seed: int = 0) -> tuple[float, float]:
    rng, n = random.Random(seed), len(pairs)
    diffs = sorted(sum(y - x for x, y in (pairs[rng.randrange(n)] for _ in range(n))) / n for _ in range(iters))
    return diffs[int(0.025 * iters)], diffs[int(0.975 * iters) - 1]


def compare(by: dict, a: str, b: str, qids: set) -> dict:
    pairs = [(int(by[a][q]), int(by[b][q])) for q in sorted(qids)]
    only_a, only_b = sum(x and not y for x, y in pairs), sum(y and not x for x, y in pairs)
    lo, hi = bootstrap_diff(pairs) if pairs else (0.0, 0.0)
    return {"a": a, "b": b, "n": len(pairs), "acc_a": round(100 * sum(x for x, _ in pairs) / len(pairs), 1),
            "acc_b": round(100 * sum(y for _, y in pairs) / len(pairs), 1), "only_a": only_a, "only_b": only_b,
            "diff_pp": round(100 * (only_b - only_a) / len(pairs), 1), "ci95_pp": [round(100 * lo, 1), round(100 * hi, 1)],
            "p_mcnemar": round(mcnemar_exact(only_a, only_b), 5)}


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("run_dir", type=Path)
    ap.add_argument("--out", default="stats_paired.json")
    args = ap.parse_args()
    by: dict[str, dict[str, bool]] = {}
    level: dict[str, str] = {}
    for p in args.run_dir.glob("*/turns.jsonl"):
        for line in p.read_text().splitlines():
            if line.strip():
                r = json.loads(line)
                by.setdefault(r["condition"], {})[str(r["question_id"])] = bool(r.get("correct"))
                level[str(r["question_id"])] = r["difficulty"]
    conds = [c for c in ORDER if c in by]
    out = []
    for a, b in combinations(conds, 2):
        common = set(by[a]) & set(by[b])
        row = compare(by, a, b, common)
        row["by_difficulty"] = {d: compare(by, a, b, {q for q in common if level[q] == d})
                                for d in sorted({level[q] for q in common})}
        out.append(row)
        print(f"{a:>18} vs {b:<18} n={row['n']} {row['acc_a']} -> {row['acc_b']} "
              f"diff {row['diff_pp']:+}pp CI{row['ci95_pp']} p={row['p_mcnemar']} (only_a {row['only_a']}, only_b {row['only_b']})")
    (args.run_dir / args.out).write_text(json.dumps(out, indent=1))


if __name__ == "__main__":
    assert mcnemar_exact(0, 0) == 1.0 and abs(mcnemar_exact(0, 10) - 2 / 1024) < 1e-12
    assert mcnemar_exact(5, 5) == 1.0
    main()
