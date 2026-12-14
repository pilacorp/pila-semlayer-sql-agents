"""Select BIRD questions whose gold SQL the current SMQ (QuerySpec v1) can express.

QuerySpec v1 = one root model, measures from fixed aggregates (count/sum/avg/min/max),
dimensions, AND-ed simple filters, order_by on outputs, limit. Anything else
(subqueries, CASE, arithmetic, window functions, OR, LIKE, HAVING, set ops) is out
of scope for this pilot: it measures the semantic layer (stage 1), not
expressiveness (stage 2).
"""

from __future__ import annotations

import sqlglot
from sqlglot import exp

_AGGS = (exp.Count, exp.Sum, exp.Avg, exp.Min, exp.Max)
_ALLOWED_PRED = (exp.EQ, exp.NEQ, exp.GT, exp.GTE, exp.LT, exp.LTE, exp.In, exp.Is, exp.Between)
_FORBIDDEN = (exp.Subquery, exp.Union, exp.Case, exp.Window, exp.With, exp.Cast, exp.Like, exp.ILike, exp.Or)
_ARITH = (exp.Add, exp.Sub, exp.Mul, exp.Div)


def _simple_operand(node: exp.Expression) -> bool:
    if isinstance(node, (exp.Column, exp.Literal, exp.Null, exp.Boolean, exp.Tuple)):
        return True
    return isinstance(node, exp.Neg) and isinstance(node.this, exp.Literal)


def _predicate_ok(node: exp.Expression) -> bool:
    if isinstance(node, exp.And):
        return _predicate_ok(node.left) and _predicate_ok(node.right)
    if isinstance(node, exp.Paren):
        return _predicate_ok(node.this)
    if isinstance(node, exp.Not) and isinstance(node.this, exp.Is):
        return _predicate_ok(node.this)
    if not isinstance(node, _ALLOWED_PRED):
        return False
    return all(_simple_operand(child) for child in node.iter_expressions())


def _aggregate_ok(node: exp.Expression) -> bool:
    arg = node.this
    if isinstance(arg, exp.Distinct):
        return isinstance(node, exp.Count) and all(isinstance(e, exp.Column) for e in arg.expressions)
    return isinstance(arg, (exp.Column, exp.Star))


def _projection_ok(node: exp.Expression) -> bool:
    node = node.this if isinstance(node, exp.Alias) else node
    if isinstance(node, exp.Column):
        return True
    return isinstance(node, _AGGS) and _aggregate_ok(node)


def is_expressible(sql: str) -> bool:
    try:
        tree = sqlglot.parse_one(sql, read="postgres")
    except Exception:  # noqa: BLE001 - unparsable gold is simply excluded
        return False
    if not isinstance(tree, exp.Select):
        return False
    if any(tree.find_all(*_FORBIDDEN)) or any(isinstance(n, _ARITH) for n in tree.walk()):
        return False
    if tree.args.get("having") or tree.args.get("distinct"):
        return False
    if not all(_projection_ok(p) for p in tree.expressions):
        return False
    where = tree.args.get("where")
    if where is not None and not _predicate_ok(where.this):
        return False
    order = tree.args.get("order")
    for item in order.expressions if order else []:
        key = item.this
        if not (isinstance(key, exp.Column) or (isinstance(key, _AGGS) and _aggregate_ok(key))):
            return False
    return True
