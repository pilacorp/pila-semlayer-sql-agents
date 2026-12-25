"""How two result sets are compared: `rows_match` is the relaxed execution match of the last-query rule."""

from __future__ import annotations

import itertools
import json
from decimal import Decimal
from typing import Any


def _norm(value: Any) -> Any:
    if isinstance(value, (Decimal, float)):
        return round(float(value), 4)
    if isinstance(value, str):
        return value.strip()
    if isinstance(value, list):  # array_agg results: hashable, element-wise (used to raise in rows_match)
        return tuple(_norm(v) for v in value)
    if isinstance(value, dict):  # json/jsonb objects: canonical text, as e1_reexecute_final_sql.hashable does
        return json.dumps(value, sort_keys=True, default=str)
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
