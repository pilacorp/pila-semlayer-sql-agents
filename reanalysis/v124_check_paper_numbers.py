"""V1 (unrounded interface-gain CIs for Haiku/Luna), V2 (the "84 pairwise comparisons"), V4 (answer rates).

Seed 20261201 (runbook); V1 also reports seed 0 (the paper's) since CI edges near 0 can flip with the seed.
Usage: python reanalysis/v124_check_paper_numbers.py results/reanalysis-261130-v
"""

from __future__ import annotations

import json
import sys
from itertools import combinations
from pathlib import Path

from grid_data import CELLS, LABEL, MODELS, effect, load_model, pct, qids_of, truthy, write

CONTENT = [c for c in CELLS if c != "none"]


def v1(grids: dict) -> tuple[dict, list[str]]:
    out, md = {}, ["## V1. Interface gain per row, unrounded CI (4 dp)", ""]
    for m in ("haiku", "luna"):
        g, q = grids[m], qids_of(grids[m])
        rows = {}
        md += [f"### {LABEL[m]}", "", "| cell | Δ pp | CI seed 20261201 | CI seed 0 | contains 0 (20261201 / 0) |",
               "|---|---|---|---|---|"]
        for c in CELLS:
            d = [g[c]["layer"][i] - g[c]["raw"][i] for i in q]
            a, b = effect(d), effect(d, seed=0)
            rows[c] = {"seed20261201": a, "seed0": b}
            md.append(f"| {c} | {a['pp']:+.4f} | [{a['ci95'][0]:.4f}, {a['ci95'][1]:.4f}] | "
                      f"[{b['ci95'][0]:.4f}, {b['ci95'][1]:.4f}] | "
                      f"{'Y' if not a['ci_excludes_0'] else 'N'} / {'Y' if not b['ci_excludes_0'] else 'N'} |")
        zero = [c for c in CELLS if not rows[c]["seed20261201"]["ci_excludes_0"]]
        below = [c for c in CELLS if rows[c]["seed20261201"]["ci95"][1] < 0]
        out[m] = {"rows": rows, "ci_contains_0": zero, "ci_below_0": below}
        md += ["", f"CI contains 0: {', '.join(zero)} ({len(zero)}/8). CI below 0: {len(below)}/8.", ""]
    return out, md


def pairwise(grids: dict, arm: str, cells: list[str]) -> dict:
    out = {}
    for m, g in grids.items():
        q = qids_of(g)
        sig = []
        for a, b in combinations(cells, 2):
            e = effect([g[b][arm][i] - g[a][arm][i] for i in q], seed=0)
            e2 = effect([g[b][arm][i] - g[a][arm][i] for i in q])
            if e["ci_excludes_0"] or e2["ci_excludes_0"]:
                sig.append({"a": a, "b": b, "seed0": e, "seed20261201": e2})
        out[m] = {"n_pairs": len(list(combinations(cells, 2))), "significant": sig}
    return out


def v2(grids: dict) -> tuple[dict, list[str]]:
    variants = {f"{arm}_{len(cells)}cells": pairwise(grids, arm, cells)
                for arm in ("layer", "raw") for cells in (CONTENT, list(CELLS))}
    md = ["## V2. Pairwise content comparisons", "",
          "Source of the paper's 84: `summarize_factorial_grid.py` key `layer_pairwise_content` = layer arm only, "
          "7 content cells (none excluded) -> 21 pairs x 4 models = 84. Listed below: pairs whose CI excludes 0 "
          "under seed 0 (paper) or seed 20261201.", ""]
    for name, res in variants.items():
        total = sum(r["n_pairs"] for r in res.values())
        n0 = sum(sum(s["seed0"]["ci_excludes_0"] for s in r["significant"]) for r in res.values())
        n1 = sum(sum(s["seed20261201"]["ci_excludes_0"] for s in r["significant"]) for r in res.values())
        md += [f"### {name}: {total} comparisons, CI excludes 0: seed0 = {n0}, seed20261201 = {n1} "
               f"(chance ≈ {0.05 * total:.1f})", "", "| model | pair (b − a) | Δ pp | CI seed0 | CI seed20261201 |",
               "|---|---|---|---|---|"]
        for m, r in res.items():
            for s in r["significant"]:
                a, b = s["seed0"], s["seed20261201"]
                md.append(f"| {m} | {s['b']} − {s['a']} | {a['pp']:+.1f} | [{a['ci95'][0]:.1f}, {a['ci95'][1]:.1f}] | "
                          f"[{b['ci95'][0]:.1f}, {b['ci95'][1]:.1f}] |")
        md.append("")
    return variants, md


def v4(grids: dict) -> tuple[dict, list[str]]:
    out = {}
    md = ["## V4. Answer rates (answered = a successful query backed the answer)", "",
          "| model | cell | raw answered % | raw queries/question | layer answered % (2 runs) | layer queries/question |",
          "|---|---|---|---|---|---|"]
    for m, g in grids.items():
        out[m] = {}
        for c in CELLS:
            raw, layers = g[c]["raw_rows"].values(), [r for run in g[c]["layer_rows"] for r in run.values()]
            row = {"raw_answered_pct": pct(truthy(r.get("answered")) for r in raw),
                   "raw_queries_mean": sum(r.get("n_queries", 0) for r in raw) / len(raw),
                   "layer_answered_pct": pct(truthy(r.get("answered")) for r in layers),
                   "layer_queries_mean": sum(r.get("n_queries", 0) for r in layers) / len(layers)}
            out[m][c] = row
            md.append(f"| {m} | {c} | {row['raw_answered_pct']:.1f} | {row['raw_queries_mean']:.2f} | "
                      f"{row['layer_answered_pct']:.1f} | {row['layer_queries_mean']:.2f} |")
    lows = {m: min(r["raw_answered_pct"] for r in v.values()) for m, v in out.items()}
    md += ["", "Min raw answered % over the 8 cells: " + ", ".join(f"{m} {v:.1f}" for m, v in lows.items()), ""]
    return out, md


def main() -> None:
    out_dir = Path(sys.argv[1])
    grids = {m: load_model(m) for m in MODELS}
    res, md = {}, ["# V1, V2, V4: checks of numbers already in the paper", ""]
    for name, fn in (("V1", v1), ("V2", v2), ("V4", v4)):
        r, part = fn(grids)
        res[name] = r
        md += part
    write(out_dir, "V124.md", "\n".join(md) + "\n")
    write(out_dir, "V124.json", json.dumps(res, indent=1))
    print("\n".join(md))


if __name__ == "__main__":
    main()
