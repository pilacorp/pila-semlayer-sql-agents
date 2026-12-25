"""Which supplied definitions compare a column with a value that the data does not hold. No model is called.

  python3 check_definition_literals.py

Reads the definitions from the stored catalogs of arm raw_full. Needs psycopg and BIRD mini-dev in PostgreSQL, with one
database per BIRD database, named by its db_id. Set the connection with libpq's variables (PGHOST, PGPORT, PGUSER, PGPASSWORD).
"""
import psycopg
import sqlglot
from sqlglot import exp

import run_submit_grid as grid
from grounded_bench.results_store import ResultsStore


def absent_values(sql: str, conn: psycopg.Connection) -> list[tuple[str, str]]:
    """(column, literal) pairs of = and IN comparisons whose literal is in no row; ('unchecked', sql) if unresolved."""
    out = []
    tree = sqlglot.parse_one(sql, dialect="postgres")
    for node in [*tree.find_all(exp.EQ), *tree.find_all(exp.In)]:
        column = node.this
        literals = [node.expression] if isinstance(node, exp.EQ) else node.expressions
        if not isinstance(column, exp.Column):
            out.append(("unchecked", node.sql("postgres")))
            continue
        table = column.table
        if select := node.find_ancestor(exp.Select):
            names = {t.alias_or_name: t.name for t in select.find_all(exp.Table)}
            table = names.get(table) or (next(iter(names.values())) if not table and len(names) == 1 else table)
        if not table:
            out.append(("unchecked", node.sql("postgres")))
            continue
        for x in literals:
            if isinstance(x, exp.Literal) and not conn.execute(
                    f'SELECT 1 FROM "{table}" WHERE "{column.name}"::text = %s LIMIT 1', (x.this,)).fetchone():
                out.append((f"{table}.{column.name}", x.this))
    return out


def main() -> None:
    total, flagged = 0, []
    store = ResultsStore(grid.STORE)
    catalogs = {t["db_id"]: t["hashes"]["catalog"] for t in store.turns("grid-261225") if t["arm"] == "raw_full"}
    for db, blob in sorted(catalogs.items()):
        with psycopg.connect(dbname=db, autocommit=True) as conn:
            for d in store.get_blob(blob)["definitions"]:
                total += 1
                if absent := absent_values(d["sql"], conn):
                    flagged.append((db, d["name"], absent))
    unresolved = sum(all(column == "unchecked" for column, _ in absent) for _, _, absent in flagged)
    print(f"{total} definitions: {len(flagged) - unresolved} hold a value absent from the data, {unresolved} could not be checked")
    for f in flagged:
        print(*f)


if __name__ == "__main__":
    main()
