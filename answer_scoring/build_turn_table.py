"""One row per grid turn: relaxed and strict EX, whether the logged answer contains the gold value, and
whether the last result does. Needs the benchmark PostgreSQL (read-only) and the turn logs.

usage: build_turn_table.py <artifact results dir> [out.jsonl.gz]
"""
import collections
import decimal
import gzip
import json
import os
import sys
from concurrent.futures import ThreadPoolExecutor

HERE = os.path.dirname(os.path.abspath(__file__))
EXP = os.environ.get("BENCH_EXPERIMENTS", os.path.dirname(HERE))
sys.path[:0] = [HERE, EXP, EXP + "/be-dev-c2"]
RES = os.path.abspath(sys.argv[1])
OUT = os.path.abspath(sys.argv[2] if len(sys.argv) > 2 else HERE + "/turn_flags.jsonl.gz")
os.chdir(EXP)
import psycopg  # noqa: E402
from grounded_bench.answer_scoring import gold_rows  # noqa: E402
from grounded_bench.bird_postgres_loader import pg_url  # noqa: E402
from text_rule import contains  # noqa: E402

CELLS = {
    "none": ("raw", "sem"), "m": ("raw_metrics", "sem_metrics"), "c": ("raw_concepts", "sem_concept"),
    "d": ("raw_note", "sem_note"), "m+c": ("raw_metric_concept", "sem_metric_concept"),
    "m+d": ("raw_metric_note", "sem_metric_note"), "c+d": ("raw_concept_note", "sem_concept_note"),
    "m+c+d": ("raw_full", "sem_full"),
}
TIER1 = {
    "ds41": ("ablation-261103-grid-ds41", "ablation-261108-ds41-layer-rep"),
    "qwen": ("ablation-261103-grid-qwen", "ablation-261108-qwen-layer-rep"),
    "haiku": ("ablation-261110-grid-haiku", "ablation-261110-grid-haiku-layer-rep"),
    "luna": ("ablation-261109-grid-luna", "ablation-261109-grid-luna-layer-rep"),
}
CUT = 600  # the harness keeps the last 600 characters of an answer


def read(path):
    with open(f"{RES}/{path}") as f:
        return [json.loads(x) for x in f]


def in_result(gold, rows, n_rows):
    """Tolerant: a rounded value, a fraction for a percentage, or the row count all count as present."""
    values = [c for r in rows for c in r]
    if contains(" \n ".join(map(str, values)), gold):
        return True
    if isinstance(gold, (int, float, decimal.Decimal)):
        g = float(gold)
        if g == n_rows:
            return True
        for v in values:
            if isinstance(v, (int, float, decimal.Decimal)) and not isinstance(v, bool):
                if any(abs(x - g) <= 0.01 * abs(g) + 1e-9 for x in (float(v), 100 * float(v), float(v) / 100, -float(v))):
                    return True
    return False


def run_sql(key):
    db, sql = key
    try:
        with psycopg.connect(pg_url(db)) as c:
            c.read_only = True
            c.execute("SET statement_timeout=15000")
            cur = c.execute(sql)
            rows = cur.fetchmany(1000)
            return key, (rows[:50], len(rows), len(cur.description))
    except Exception:
        return key, None


strict = {}
for f in ("reanalysis-261130-e1/E1-turns.jsonl", "reanalysis-261204-tier2/E1-turns.jsonl"):
    for t in read(f):
        strict[t["run"], t["job"], t["question_id"]] = bool(t["strict"])

turns, gold = [], {}
for tier, qfile in ((1, "eligible"), (2, "coverage")):
    questions = json.load(open(f"data/{qfile}_questions.json"))
    with ThreadPoolExecutor(8) as pool:
        results = list(pool.map(lambda q: gold_rows(q["db_id"], q["SQL"]), questions))
    for q, r in zip(questions, results):
        values = {x[0] for x in r} if r and len(r[0]) == 1 else set()
        one = next(iter(values)) if len(values) == 1 and None not in values else None
        gold[tier, q["question_id"]] = (q["db_id"], one)
    for model, (first, second) in TIER1.items():
        runs = [(first, 1), (second, 2)] if tier == 1 else [(f"ablation-261204-grid-ool-{model}", 1)]
        for run, k in runs:
            for cell, conds in CELLS.items():
                for arm, cond in zip(("raw", "layer"), conds):
                    if k == 2 and arm == "raw":
                        continue
                    for t in read(f"{run}/{cond}/turns.jsonl"):
                        db, g = gold[tier, t["question_id"]]
                        answer = t.get("answer") or ""
                        nq, ne = t.get("n_queries") or 0, t.get("n_errors")
                        turns.append(dict(
                            tier=tier, model=model, run=k, cell=cell, arm=arm, q=t["question_id"], db=db,
                            one_value=g is not None, relaxed=bool(t["correct"]),
                            strict=strict.get((run, cond, t["question_id"])) if t.get("final_sql") or not t.get("answered") else None,
                            answered=bool(t.get("answered")),
                            n_queries=nq, n_ok=None if ne is None else nq - ne, cut=len(answer) >= CUT,
                            in_text=None if g is None else contains(answer, g), sql_logged=bool(t.get("final_sql")),
                            _sql=t.get("final_sql")))

need = {(t["db"], t["_sql"]) for t in turns if t["one_value"] and not t["relaxed"] and t["_sql"]}
with ThreadPoolExecutor(16) as pool:
    done = dict(pool.map(run_sql, sorted(need)))
print(len(need), "distinct final queries re-run,", sum(v is None for v in done.values()), "failed")
for t in turns:
    sql = t.pop("_sql")
    v = done.get((t["db"], sql)) if t["one_value"] and not t["relaxed"] and sql else None
    t["in_last_result"] = in_result(gold[t["tier"], t["q"]][1], v[0], v[1]) if v else None
    t["last_width"] = v[2] if v else None
with gzip.GzipFile(OUT, "w", mtime=0) as f:
    f.write("".join(json.dumps(t) + "\n" for t in turns).encode())
print(len(turns), collections.Counter((t["tier"], t["arm"], t["model"]) for t in turns))
