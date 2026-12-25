"""Scores of a stored turn. Live runs and offline rescoring call the same function on the same record."""

from __future__ import annotations

import datetime as dt
import itertools
import json
from bisect import bisect_left, bisect_right
from collections import defaultdict
from decimal import Decimal, InvalidOperation
from typing import Any, Callable

from grounded_bench.answer_scoring import _norm, rows_match

MIN_DIGITS = 3  # significant digits a rounded number must show
# (first name, surname) columns of a gold query; one joined column is accepted in their place
NAME_COLUMNS = (("forename", "surname"), ("first_name", "last_name"))


def encode(value: Any) -> Any:
    """JSON form of a database or typed value that decode() reverses without losing its type."""
    if value is None or isinstance(value, (bool, int, float, str)):
        return value
    if isinstance(value, Decimal):
        return {"$decimal": str(value)}
    if isinstance(value, (list, tuple)):
        return {"$list": [encode(v) for v in value]}
    if isinstance(value, dict):
        return {"$json": json.dumps(value, sort_keys=True, default=str)}
    return {"$" + type(value).__name__: str(value)}


def decode(value: Any) -> Any:
    if not isinstance(value, dict):
        return value
    (tag, inner), = value.items()
    if tag == "$decimal":
        return Decimal(inner)
    if tag == "$list":
        return [decode(v) for v in inner]
    if tag == "$json":
        return json.loads(inner)
    return (tag, inner)  # dates and the like: equal when type and text are equal


def encode_rows(rows: Any) -> list[list[Any]]:
    return [[encode(v) for v in r] for r in rows]


def decode_rows(rows: Any) -> list[tuple]:
    return [tuple(decode(v) for v in r) for r in rows]


def as_number(value: Any) -> Decimal | None:
    """Typed number, or a string that is one ("1,234.50", "66.7%")."""
    if isinstance(value, bool) or value is None:
        return None
    if isinstance(value, str):
        text = value.strip().removesuffix("%").strip()
        head = text.lstrip("+-").split(".")[0]
        if "," in text:
            groups = head.split(",")
            if not (1 <= len(groups[0]) <= 3 and all(len(g) == 3 for g in groups[1:])):
                return None
            text = text.replace(",", "")
        if "_" in text:
            return None
        value = text
    elif not isinstance(value, (int, float, Decimal)):
        return None
    try:
        number = Decimal(str(value))
    except InvalidOperation:
        return None
    return number if number.is_finite() else None


def _tolerance(number: Decimal) -> Decimal:
    """Half a unit of the last digit shown, when enough digits are shown; otherwise float noise only."""
    _, digits, exponent = number.as_tuple()
    noise = Decimal("1e-9") * max(Decimal(1), abs(number))
    return max(noise, Decimal(5).scaleb(exponent - 1) * Decimal("1.000001")) if len(digits) >= MIN_DIGITS else noise


def typed_number_matches(typed: Decimal, gold: Any) -> bool:
    """Equal to gold, or gold rounded to the precision the typed number shows."""
    target = as_number(gold)
    return target is not None and abs(typed - target) <= _tolerance(typed) and (typed != 0 or target == 0)


def _iso(value: Any) -> dt.datetime | None:
    try:
        return dt.datetime.fromisoformat(str(value).strip())
    except ValueError:
        return None


def typed_value_matches(typed: Any, gold: Any) -> bool:
    if gold is None:
        return typed is None or (isinstance(typed, str) and typed.strip().lower() == "null")
    if typed is None:
        return False
    if isinstance(gold, bool):
        return typed == gold or str(typed).strip().lower() == str(gold).lower()
    number = as_number(typed)
    if isinstance(gold, (int, float, Decimal)):
        return number is not None and typed_number_matches(number, gold)
    if isinstance(gold, str):
        if isinstance(typed, str):
            return typed.strip() == gold.strip()
        target = as_number(gold)  # an id kept as text, typed without quotes
        return number is not None and target is not None and number == target
    if isinstance(gold, tuple) and gold and str(gold[0]).startswith("$"):  # dates and other tagged types
        a, b = _iso(typed), _iso(gold[1])
        return str(typed).strip() == gold[1] or (a is not None and a == b)
    try:
        return json.loads(str(typed)) == json.loads(json.dumps(gold, default=str))
    except ValueError:
        return False


def _typed_key(value: Any) -> Any:
    number = as_number(value)
    return number.normalize() if number is not None else str(value).strip()


def typed_rows_match(typed: list[list[Any]], gold: list[tuple]) -> bool:
    """rows_match for typed values: extra columns are fine, extra or missing rows are not."""
    if not gold or not typed:
        return not gold and not typed
    wanted = list({tuple(_norm(v) for v in r): r for r in gold}.values())
    width = len(typed[0])
    if len(typed) < len(wanted) or width < len(wanted[0]) or any(len(r) != width for r in typed):
        return False

    def covers(cells: list[Any], column: list[Any]) -> bool:
        return (all(any(typed_value_matches(c, g) for g in column) for c in cells)
                and all(any(typed_value_matches(c, g) for c in cells) for g in column))

    candidates = [[i for i in range(width) if covers([r[i] for r in typed], [g[j] for g in wanted])]
                  for j in range(len(wanted[0]))]
    for cols in itertools.product(*candidates):
        if len(set(cols)) < len(cols):
            continue
        rows = list({tuple(_typed_key(r[i]) for i in cols): [r[i] for i in cols] for r in typed}.values())
        if len(rows) != len(wanted):
            continue

        def same(row: list[Any], g: tuple) -> bool:
            return all(typed_value_matches(c, v) for c, v in zip(row, g))

        if all(any(same(r, g) for g in wanted) for r in rows) and all(any(same(r, g) for r in rows) for g in wanted):
            return True
    return False


def _query_number(value: Any) -> Decimal | None:
    """A number from a query with the digits it shows. Text is not a number here, and 1.23e+20 is not a rounded one."""
    number = None if isinstance(value, str) else as_number(value)
    if number is not None and number.as_tuple().exponent > 0:
        return number.quantize(Decimal(1)) if abs(number) < Decimal("1e27") else None
    return number


def _column_links(cells: list[Any], column: list[Any]) -> dict[Any, set[Any]] | None:
    """Normalised query value -> the gold values it equals or rounds; None unless both sides are covered."""
    gold = {_norm(g) for g in column}
    numbers = sorted((n, _norm(g)) for g in set(map(_hashable, column)) if (n := _query_number(g)) is not None)
    keys, links = [n for n, _ in numbers], {}
    for value in set(map(_hashable, cells)):
        key = _norm(value)
        found = links.setdefault(key, set())
        if key in gold:
            found.add(key)
        if keys and (n := _query_number(value)) is not None:
            reach = _tolerance(n)
            near = numbers[bisect_left(keys, n - reach):bisect_right(keys, n + reach)]
            found.update(g for target, g in near if typed_number_matches(n, target))
        if not found:
            return None
    return links if set().union(*links.values()) == gold else None


def _hashable(value: Any) -> Any:
    return value if isinstance(value, (int, float, str, Decimal, type(None))) else _norm(value)


def query_rows_match(rows: list[tuple], gold: list[tuple]) -> bool:
    """rows_match for a chosen query, with the rounding rule of typed numbers and no limit of 8 columns."""
    if not rows or not gold:
        return not rows and not gold
    wanted = list({tuple(_norm(v) for v in r) for r in gold})
    options = []
    for j in range(len(gold[0])):
        column = [g[j] for g in gold]
        options.append([(i, links) for i in range(len(rows[0]))
                        if (links := _column_links([r[i] for r in rows], column)) is not None])
        if not options[-1]:
            return False
    where: list[dict[Any, list[int]]] = [defaultdict(list) for _ in gold[0]]
    for n, row in enumerate(wanted):
        for j, value in enumerate(row):
            where[j][value].append(n)
    normal = [[_norm(v) for v in r] for r in rows]
    for choice in itertools.product(*options):
        if len({i for i, _ in choice}) < len(choice):
            continue
        shown = {tuple(r[i] for i, _ in choice) for r in normal}
        if len(shown) != len(wanted):
            continue
        reached: set[int] = set()
        for row in shown:
            targets = [links[v] for v, (_, links) in zip(row, choice)]
            # start from the most selective cell, then check the others
            start = min(range(len(row)), key=lambda j: sum(len(where[j][g]) for g in targets[j]))
            hits = [n for g in targets[start] for n in where[start][g]
                    if all(wanted[n][j] in targets[j] for j in range(len(row)))]
            if not hits:
                break
            reached.update(hits)
        else:
            if len(reached) == len(wanted):
                return True
    return False


def gold_forms(gold: list[tuple], columns: list[str] | None) -> list[list[tuple]]:
    """The gold rows and, when the gold query returns first name and surname, the rows with both in one column."""
    names = list(columns or [])
    for first, last in NAME_COLUMNS:
        if names.count(first) == names.count(last) == 1:
            a, b = names.index(first), names.index(last)
            if all(isinstance(r[a], str) and isinstance(r[b], str) for r in gold):
                joined = [tuple(f"{v.strip()} {r[b].strip()}" if i == a else v for i, v in enumerate(r) if i != b)
                          for r in gold]
                return [gold, joined]
    return [gold]


def score_turn(turn: dict[str, Any], load_rows: Callable[[Any], list[tuple]]) -> dict[str, Any]:
    """`submitted` is the primary score; `last_query_relaxed` is the published rule on the same turn."""
    gold, submission = load_rows(turn["gold"]["rows"]), turn["submission"]
    forms = gold_forms(gold, turn["gold"].get("columns"))
    good = [q for q in turn["queries"] if q["status"] == "success"]
    if submission is None:
        by, right = "none", False
    elif submission["cannot_answer"]:
        by, right = "cannot_answer", False
    elif submission["use_query"] is not None:
        chosen = next(q for q in good if q["n"] == submission["use_query"])
        rows = load_rows(chosen["rows"])
        by, right = "query", any(query_rows_match(rows, g) for g in forms)
    else:
        typed = [list(r) for r in decode_rows(submission["rows"])]
        by, right = "rows", any(typed_rows_match(typed, g) for g in forms)
    return {"submitted": right, "submitted_by": by,
            "last_query_relaxed": bool(good) and rows_match(load_rows(good[-1]["rows"]), gold)}
