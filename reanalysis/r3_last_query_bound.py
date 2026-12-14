"""Bound how much scoring only the last successful query can cost each arm.

A turn is scored on the rows of its last successful query (answer_scoring.score). If an earlier query held
the answer, a wrong turn might have been right. Logs keep only the final SQL, so this gives an upper bound:
the share of wrong turns that ran at least two successful queries, per model, tier and arm, pooled over the
8 content cells (run 1). Adding the layer's share to its pooled gain bounds the gain under any rescoring.
Usage:
  python3 reanalysis/r3_last_query_bound.py results/reanalysis-261204-tier2
"""
import json
import sys
from pathlib import Path

import grid_data as gd

TIERS = {"tier1": {m: gd.MODELS[m][0] for m in gd.MODELS},
         "tier2": {m: f"ablation-261204-grid-ool-{m}" for m in gd.MODELS}}


def multi_ok(r: dict) -> bool:
    return (r.get("n_queries") or 0) - (r.get("n_errors") or 0) >= 2


def arm_stats(run: str, arm: int) -> dict:
    rows = [r for pair in gd.CELLS.values() for r in gd.load_rows(run, pair[arm]).values()]
    wrong = [r for r in rows if not gd.truthy(r["correct"])]
    return {"turns": len(rows), "acc": 100 * (len(rows) - len(wrong)) / len(rows),
            "wrong_multi_pct_of_turns": 100 * sum(map(multi_ok, wrong)) / len(rows)}


def main() -> None:
    out = Path(sys.argv[1])
    res = {t: {m: {"raw": arm_stats(run, 0), "layer": arm_stats(run, 1)} for m, run in runs.items()}
           for t, runs in TIERS.items()}
    for t in res.values():
        for s in t.values():  # layer gain if every multi-query wrong layer turn were right and no raw turn were
            s["gain"] = s["layer"]["acc"] - s["raw"]["acc"]
            s["gain_upper"] = s["gain"] + s["layer"]["wrong_multi_pct_of_turns"]
    (out / "last_query_bound.json").write_text(json.dumps(res, indent=1))
    for t, ms in res.items():
        for m, s in ms.items():
            print(f"{t} {gd.LABEL[m]:20s} gain {s['gain']:+.1f}  upper {s['gain_upper']:+.1f}  "
                  f"wrong&>=2 ok queries: raw {s['raw']['wrong_multi_pct_of_turns']:.1f}% layer "
                  f"{s['layer']['wrong_multi_pct_of_turns']:.1f}% of turns")


if __name__ == "__main__":
    assert multi_ok({"n_queries": 3, "n_errors": 1}) and not multi_ok({"n_queries": 2, "n_errors": 1})
    main()
