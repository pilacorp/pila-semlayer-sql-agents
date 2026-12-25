"""The layer's gain by last query in the earlier grid and in the submit-step grid, on the same one-value questions.

  python3 compare_with_last_query_grid.py [--json]

Reads answer_scoring/turn_flags.jsonl.gz and the results store. No model, no database.
"""
import json
import sys

import numpy as np

import run_submit_grid as grid

sys.path.insert(0, str(grid.ROOT / "answer_scoring"))
from turn_table import TURNS, ci, one_value, table  # noqa: E402

MODELS = {"ds41": "deepseek-v4.1-flash", "qwen": "qwen3.8-flash"}


def summary(raw: np.ndarray, layer: np.ndarray, questions: list[int]) -> dict:
    d = layer - raw
    return {"raw": float(raw.mean()), "layer": float(layer.mean()), "gap": float(d.mean()),
            "ci_questions": ci(d, questions, 1).tolist(), "ci_databases": ci(d, questions, 1, True).tolist()}


def compare() -> dict:
    grid.load_settings()
    from analyse_submit_outcomes import load
    from grounded_bench.results_store import ResultsStore
    cells, questions = load(ResultsStore(grid.STORE), "grid-261225", set()), one_value(1)
    out = {"questions": len(questions), "models": {}}
    for old, new in MODELS.items():
        def now(arm: str, key: str) -> np.ndarray:
            return np.array([100.0 * cells[(new, arm)][q][key] for q in questions])

        def before(arm: str, cell: list[str] | None) -> np.ndarray:
            return table(1, old, arm, "relaxed", questions, **({"cells": cell} if cell else {})).mean(1)

        first = [t["n_ok"] > 1 for t in TURNS if t["tier"] == 1 and t["model"] == old and t["arm"] == "layer"
                 and t["cell"] == "none" and t["one_value"]]
        out["models"][new] = {
            "earlier, mean of eight content cells": summary(before("raw", None), before("layer", None), questions),
            "earlier, no definitions": summary(before("raw", ["none"]), before("layer", ["none"]), questions),
            "now, sem - raw, last query": summary(now("raw", "last_query"), now("sem", "last_query"), questions),
            "now, sem - raw, submitted rows": summary(now("raw", "correct"), now("sem", "correct"), questions),
            "layer turns with two or more queries": {
                "earlier": 100 * float(np.mean(first)),
                "now": 100 * float(np.mean([cells[(new, "sem")][q]["good_queries"] > 1 for q in questions]))}}
    return out


if __name__ == "__main__":
    res = compare()
    if "--json" in sys.argv:
        print(json.dumps(res, indent=1))
        sys.exit()
    for model, rows in res["models"].items():
        print(f"{model}, {res['questions']} questions")
        for name, r in rows.items():
            print(f"  {name:42}", f"raw {r['raw']:.1f} layer {r['layer']:.1f} gap {r['gap']:+.1f} "
                  f"questions [{r['ci_questions'][0]:.1f}, {r['ci_questions'][1]:.1f}] "
                  f"databases [{r['ci_databases'][0]:.1f}, {r['ci_databases'][1]:.1f}]" if "gap" in r
                  else f"earlier {r['earlier']:.0f}% now {r['now']:.0f}%")
