"""Which questions a supplied definition applies to, decided from the reference SQL and the definitions' formulas only.

  python3 definition_questions.py [--check] [--sample 20]

The rule. It never looks at a model's answers or scores.

1. Columns are resolved to table.column. Letter case and quotes are ignored, in names and in text values.
2. From each SQL text we collect its *tests* and its *aggregates*.
   A test is a pair (column, value) of a comparison, LIKE, IN, or BETWEEN; a null test has the value NULL.
   Operator and negation are ignored, because a question may ask for the opposite of a definition.
   A function around the column (SUBSTRING, CAST) is ignored. When two columns are compared, each has the value COLUMN.
   An aggregate is a pair (function, column). ORDER BY column DESC LIMIT 1 counts as MAX, ascending as MIN.
3. A definition applies to a question when all its tests and all its aggregates occur in the reference.
   In a formula "key = (SELECT id FROM t WHERE c = v)" the test is t.c = v, and the key must occur in the reference too.
   A formula without a test or an aggregate, such as first name || surname, applies when all its columns are selected.
4. A question is a definition question when at least one of the 194 definitions applies.

The definitions are those shown to the SQL agent (arm raw_full). No model and no database is needed. The result,
definition_questions.json, lists for each question the definitions that apply; --check compares it with a fresh one.
"""
import argparse
import json
import random
import sys
from pathlib import Path
from typing import Any

import sqlglot
from sqlglot import exp

import run_submit_grid as grid

RUN = "grid-261225"
TARGET = Path(__file__).resolve().parent / "definition_questions.json"
COMPARISONS = (exp.EQ, exp.NEQ, exp.GT, exp.GTE, exp.LT, exp.LTE, exp.Like, exp.ILike)
Pairs = set[tuple[str, str]]


class Parts:
    """Tests, aggregates and columns of one SQL text. `schema` maps a table to its columns."""

    def __init__(self, tree: exp.Expression, schema: dict[str, set[str]]):
        self.schema = schema
        self.tests: Pairs = set()
        self.aggregates: Pairs = set()
        self.keys: set[str] = set()  # keys compared with a lookup subquery
        self.selected: set[str] = set()
        self.columns = {self.name(c) for c in tree.find_all(exp.Column)}
        for node in tree.find_all(*COMPARISONS):
            self.add_test(node.this, [node.expression])
        for node in tree.find_all(exp.In):
            self.add_test(node.this, node.expressions)
        for node in tree.find_all(exp.Between):
            self.add_test(node.this, [node.args["low"], node.args["high"]])
        for node in tree.find_all(exp.Is):
            self.add_test(node.this, [node.expression])
        for node in tree.find_all(exp.AggFunc):
            if column := node.find(exp.Column):
                self.aggregates.add((node.key, self.name(column)))
        if isinstance(tree, exp.Select):
            self.selected = {self.name(c) for e in tree.expressions for c in e.find_all(exp.Column)}
            order, limit = tree.args.get("order"), tree.args.get("limit")
            if order and limit and limit.expression.name == "1" and not order.expressions[0].find(exp.AggFunc):
                first = order.expressions[0]
                if column := first.find(exp.Column):
                    self.aggregates.add(("max" if first.args.get("desc") else "min", self.name(column)))

    def name(self, column: exp.Column) -> str:
        select, table = column.find_ancestor(exp.Select), column.table.lower()
        tables = {t.alias_or_name.lower(): t.name.lower() for t in select.find_all(exp.Table)} if select else {}
        if not table:  # an unqualified column belongs to the one table in scope that has it
            owners = {t for t in tables.values() if column.name.lower() in self.schema.get(t, ())}
            if len(owners) != 1:
                raise ValueError(f"cannot resolve {column.sql()}")
            return f"{owners.pop()}.{column.name.lower()}"
        return f"{tables.get(table, table)}.{column.name.lower()}"

    def add_test(self, left: exp.Expression, right: list[exp.Expression]) -> None:
        column = left if isinstance(left, exp.Column) else left.find(exp.Column)
        if column is None:
            return
        for value in right:
            if isinstance(value, exp.Subquery):
                self.keys.add(self.name(column))  # the lookup's own WHERE is collected as a test by itself
            elif isinstance(value, exp.Column):
                self.tests |= {(self.name(column), "COLUMN"), (self.name(value), "COLUMN")}
            elif isinstance(value, exp.Null):
                self.tests.add((self.name(column), "NULL"))
            else:
                self.tests.add((self.name(column), same_value(value.sql("postgres").strip("'"))))


def same_value(text: str) -> str:
    if len(text) < 6 or "." in text:  # 2.0 = 2, but 201309 stays a text
        try:
            return f"{float(text):g}"
        except ValueError:
            pass
    return text.replace("''", "'").lower()


def applies(definition: Parts, reference: Parts) -> bool:
    if definition.tests or definition.aggregates:
        return (definition.tests <= reference.tests and definition.aggregates <= reference.aggregates
                and definition.keys <= reference.columns)
    return bool(definition.columns) and definition.columns <= reference.selected


def matches() -> dict[int, list[str]]:
    grid.load_settings()
    from grounded_bench.results_store import ResultsStore
    store, blobs = ResultsStore(grid.STORE), {}
    for t in store.turns(RUN):
        if t["arm"] == "raw_full":
            blobs[t["db_id"]] = t["hashes"]["catalog"]
    known = {}
    for db, blob in blobs.items():
        catalog = store.get_blob(blob)
        schema = {t["table"].lower(): {c["name"].lower() for c in t["columns"]} for t in catalog["tables"]}
        known[db] = schema, {d["name"]: Parts(sqlglot.parse_one(d["sql"], dialect="postgres"), schema)
                             for d in catalog["definitions"]}
    out = {}
    for q in sorted(json.loads((grid.ROOT / "data/eligible_questions.json").read_text()), key=lambda q: q["question_id"]):
        schema, definitions = known[q["db_id"]]
        reference = Parts(sqlglot.parse_one(q["SQL"], dialect="postgres"), schema)
        out[q["question_id"]] = sorted(n for n, d in definitions.items() if applies(d, reference))
    return out


def definition_questions() -> set[int]:
    """The questions to which at least one definition applies, from the committed file."""
    return {int(q) for q, names in json.loads(TARGET.read_text()).items() if names}


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--check", action="store_true", help="compare with the committed file instead of writing it")
    ap.add_argument("--sample", type=int, default=0, help="print this many random questions (seed 0) for a check by hand")
    args = ap.parse_args()
    found = matches()
    fresh: dict[str, Any] = {str(q): names for q, names in found.items()}
    if args.check:
        if json.loads(TARGET.read_text()) != fresh:
            sys.exit(f"{TARGET.name} differs from a fresh computation")
    else:
        TARGET.write_text(json.dumps(fresh, indent=0) + "\n")
    print(f"{sum(map(bool, found.values()))} of {len(found)} questions have a definition that applies")
    if args.sample:
        questions = {q["question_id"]: q for q in json.loads((grid.ROOT / "data/eligible_questions.json").read_text())}
        for q in sorted(random.Random(0).sample(sorted(found), args.sample)):
            print(f"\n{q} {questions[q]['db_id']}: {questions[q]['question']}\n  hint: {questions[q]['evidence']}\n"
                  f"  {questions[q]['SQL']}\n  -> {', '.join(found[q]) or 'none'}")


if __name__ == "__main__":
    main()
