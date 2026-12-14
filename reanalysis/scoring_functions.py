"""Relaxed and strict answer matching, copied verbatim from the harness so the artifact runs without it.

_norm, rows_match: grounded_bench/answer_scoring.py. _set, strict_bird, strict_colperm: rescore_strict_match.py.
Re-executing SQL (E1) needs the BIRD Postgres load; the per-turn results of that step ship as
results/reanalysis-261130-e1/E1-turns.jsonl.
"""

from __future__ import annotations

import itertools
from decimal import Decimal
from typing import Any


def _norm(value: Any) -> Any:
    if isinstance(value, (Decimal, float)):
        return round(float(value), 4)
    if isinstance(value, str):
        return value.strip()
    return value


def rows_match(pred: list[tuple] | None, gold: list[tuple]) -> bool:
    """Relaxed EX: gold column set equals some injective projection of predicted columns.

    Predicted results may carry extra columns (a group label, the ordering measure);
    BIRD strict EX would count those as wrong although the answer is right.
    """
    if pred is None:
        return False
    gold_set = {tuple(_norm(v) for v in r) for r in gold}
    if not gold:
        return not pred
    width, pred_width = len(gold[0]), len(pred[0]) if pred else 0
    if pred_width < width or pred_width > 8:
        return False
    for cols in itertools.permutations(range(pred_width), width):
        if {tuple(_norm(r[i]) for i in cols) for r in pred} == gold_set:
            return True
    return False


def _set(rows: list[tuple]) -> set[tuple]:
    return {tuple(_norm(v) for v in r) for r in rows}


def strict_bird(pred: list[tuple] | None, gold: list[tuple]) -> bool:
    """BIRD EX: set(pred) == set(gold), column order as returned (row order ignored)."""
    return pred is not None and _set(pred) == _set(gold)


def strict_colperm(pred: list[tuple] | None, gold: list[tuple]) -> bool:
    """Same column count as gold, any column order."""
    if pred is None:
        return False
    if not gold or not pred:
        return not gold and not pred
    if len(pred[0]) != len(gold[0]) or len(gold[0]) > 8:
        return strict_bird(pred, gold)
    g = _set(gold)
    return any({tuple(_norm(r[i]) for i in p) for r in pred} == g for p in itertools.permutations(range(len(gold[0]))))


if __name__ == "__main__":
    assert strict_bird([(1, "a")], [(1, "a"), (1, "a")]) and not strict_bird([("a", 1)], [(1, "a")])
    assert strict_colperm([("a", 1)], [(1, "a")]) and not strict_colperm([(1, "a", 2)], [(1, "a")])
    assert rows_match([(1, "a", 2)], [(1, "a")]) and not rows_match([(2,)], [(1,)])
    print("ok")
