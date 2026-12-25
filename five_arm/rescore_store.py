"""Recompute every score from the stored rows, without a model or a database.

  python3 rescore_store.py [run ...] [--out scores.jsonl]

The store is never changed. A new scoring rule goes in grounded_bench/submit_scoring.py.
Exit code 1 when a recomputed score differs from the stored one.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

import run_submit_grid as grid


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("runs", nargs="*", help="default: every run")
    ap.add_argument("--out", type=Path, help="write the recomputed scores, one line per turn")
    args = ap.parse_args()
    grid.load_settings()
    from grounded_bench.results_store import ResultsStore
    from grounded_bench.submit_scoring import score_turn
    store, lines, changed = ResultsStore(grid.STORE), [], 0
    for run in args.runs or store.runs():
        n = 0
        for t in store.turns(run):
            n += 1
            new = score_turn(t, store.load_rows)
            lines.append({**{k: t[k] for k in ("key", "run", "model", "arm", "replicate", "question_id", "db_id")}, **new})
            if new != t["scores"]:
                changed += 1
                print(f"changed: {run} {t['model']} {t['arm']} q{t['question_id']}: {t['scores']} -> {new}")
        print(f"{run}: {n} turns rescored")
    print(f"{changed} scores differ from the stored ones")
    if args.out:
        args.out.write_text("".join(json.dumps(x) + "\n" for x in lines))
    return int(changed > 0)


if __name__ == "__main__":
    sys.exit(main())
