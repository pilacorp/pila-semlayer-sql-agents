"""Round 2, M2: robustness of the strict (BIRD EX) results, from E1-turns.jsonl (no model calls).

M2.1 DB-cluster bootstrap + leave-one-database-out of the pooled strict gain (Haiku, Luna)
M2.2 pooled strict gain CI with seeds 0, 1, 2, 3, 20261201
M2.3 strict noise floor: layer run 1 vs run 2 per cell (4 models)
M2.4 strict main effects / interactions with Holm as in the paper: one family of 12 layer main effects
     (4 models x m/c/d), one family of Haiku's 3 interactions; raw main effects uncorrected (Haiku only)
Luna's raw d cell logged no SQL, so Luna's pooled gain uses 7 rows and its raw main effects / interactions are n/a.
Seed 0 everywhere unless stated (paper convention). p = summarize_factorial_grid.bootstrap_p (paper's Holm input).
Usage (from experiments/): python3 reanalysis/r2_strict_robustness.py results/reanalysis-261201-r2
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from e1_strict_tables import scorable  # noqa: E402
from e3_database_dependence import cluster_ci, lodo  # noqa: E402
from grid_data import (CELLS, LABEL, MODELS, effect, fmt, gain_diffs, load_model, load_rows, main_effect_diffs,  # noqa: E402
                       pct, qids_of, strict_from_e1, write)
from stats_paired_conditions import mcnemar_exact  # noqa: E402
from summarize_factorial_grid import bootstrap_p  # noqa: E402

SEEDS = (0, 1, 2, 3, 20261201)


def holm(pvals: dict) -> dict:
    """Holm step-down at 0.05: {test: (threshold, survives)}; testing stops at the first failure."""
    out, alive = {}, True
    for i, (k, p) in enumerate(sorted(pvals.items(), key=lambda kv: kv[1])):
        thr = 0.05 / (len(pvals) - i)
        alive = alive and p <= thr
        out[k] = (thr, alive)
    return out


def test(diffs: list[float]) -> dict:
    return {**effect(diffs, seed=0), "p_boot": bootstrap_p(diffs)}


def main() -> None:
    out_dir = Path(sys.argv[1])
    strict = strict_from_e1()
    grids = {m: load_model(m, strict) for m in MODELS}
    q = qids_of(grids["ds41"])
    db_of = {i: grids["ds41"]["none"]["raw_rows"][i]["db_id"] for i in q}
    res: dict = {"pooled": {}, "noise": {}, "layer_main": {}, "haiku_interaction": {}, "raw_main": {}}
    md = ["# R2-M2. Strict robustness (BIRD EX, seed 0 unless stated)", "",
          "## M2.1–M2.2 Pooled strict gain (layer − raw)", "",
          "| model | rows | seed 0 | seed 1 | seed 2 | seed 3 | seed 20261201 | DB-cluster CI (seed 0) | LODO min..max |",
          "|---|---|---|---|---|---|---|---|---|"]
    for m in ("haiku", "luna"):
        ok = [c for c in CELLS if scorable(m, c)]
        diffs = gain_diffs(grids[m], ok, q)
        by_seed = {s: effect(diffs, seed=s) for s in SEEDS}
        cl = cluster_ci(dict(zip(q, diffs)), db_of, seed=0)
        lo = lodo(dict(zip(q, diffs)), db_of)
        res["pooled"][m] = {"cells": ok, "by_seed": by_seed, "cluster": cl, "lodo": lo}
        md.append(f"| {LABEL[m]} | {len(ok)} | " + " | ".join(fmt(by_seed[s]) for s in SEEDS)
                  + f" | [{cl['ci95'][0]:.1f}, {cl['ci95'][1]:.1f}] | {min(lo.values()):+.1f}..{max(lo.values()):+.1f} |")

    md += ["", "## M2.3 Strict noise floor: layer run 2 − run 1 per cell", "",
           "| model | run2 − run1 range (pp) | smallest McNemar p | disagree % range |", "|---|---|---|---|"]
    for m, (run1, rep) in MODELS.items():
        cells = {}
        for c, (_, lj) in CELLS.items():
            a, b = load_rows(run1, lj), load_rows(rep, lj)
            sa = {i: strict(a[i], run1, lj) for i in q}
            sb = {i: strict(b[i], rep, lj) for i in q}
            only_a, only_b = sum(sa[i] > sb[i] for i in q), sum(sb[i] > sa[i] for i in q)
            cells[c] = {"run1": pct(sa.values()), "run2": pct(sb.values()), "diff_pp": pct(sb.values()) - pct(sa.values()),
                        "p": mcnemar_exact(only_a, only_b), "disagree_pct": 100 * (only_a + only_b) / len(q)}
        res["noise"][m] = cells
        d = [v["diff_pp"] for v in cells.values()]
        dis = [v["disagree_pct"] for v in cells.values()]
        md.append(f"| {LABEL[m]} | {min(d):+.1f} to {max(d):+.1f} | {min(v['p'] for v in cells.values()):.3f} | "
                  f"{min(dis):.1f}–{max(dis):.1f} |")

    for m in MODELS:
        for f in "mcd":
            res["layer_main"][f"{m}:{f}"] = test(main_effect_diffs(grids[m], "layer", f, q))
    for f in "mcd":
        r, l_ = main_effect_diffs(grids["haiku"], "raw", f, q), main_effect_diffs(grids["haiku"], "layer", f, q)
        res["raw_main"][f"haiku:{f}"] = test(r)
        res["haiku_interaction"][f"haiku:{f}"] = test([b - a for a, b in zip(r, l_)])
    md += ["", "## M2.4 Strict main effects and interactions (Holm at 0.05 within each family)", "",
           "| family | test | effect pp [CI] | p_boot | Holm threshold | survives Holm |", "|---|---|---|---|---|---|"]
    for fam in ("layer_main", "haiku_interaction"):
        h = holm({k: v["p_boot"] for k, v in res[fam].items()})
        for k, v in res[fam].items():
            v["holm_threshold"], v["holm_survives"] = h[k]
            md.append(f"| {fam} | {k} | {fmt(v)} | {v['p_boot']:.4f} | {h[k][0]:.4f} | {'yes' if h[k][1] else 'no'} |")
    for k, v in res["raw_main"].items():
        md.append(f"| raw_main (uncorrected) | {k} | {fmt(v)} | {v['p_boot']:.4f} | – | – |")
    md += ["", "Luna raw main effects / interactions: n/a (raw d cell logged no SQL). DeepSeek/Qwen raw: no SQL logged."]
    assert len(res["layer_main"]) == 12 and len(res["haiku_interaction"]) == 3
    write(out_dir, "R2-M2-strict-robustness.md", "\n".join(md) + "\n")
    write(out_dir, "R2-M2.json", json.dumps(res, indent=1))
    print("\n".join(md))


if __name__ == "__main__":
    assert holm({"a": 0.001, "b": 0.03, "c": 0.02}) == {"a": (0.05 / 3, True), "c": (0.025, True), "b": (0.05, True)}
    assert holm({"a": 0.02, "b": 0.001})["a"] == (0.05, True) and holm({"a": 0.04, "b": 0.03})["b"] == (0.025, False)
    main()
