"""Round 2, M3.1–M3.3: uncertainty of the X1 gap decomposition (no model calls).

Per layer turn paired with the raw turn of the same question and cell:
  rescue rate = P(layer right | raw wrong); harm rate = P(layer answered wrong | raw right);
  abstain-harm rate = P(layer unanswered | raw right). Rates are ratios of sums over questions.
M3.1 CIs by question and by DB cluster (seed 0, 10,000 draws) + CI of "Luna rescue rate − other model's" (paired draws).
M3.2 noise floor: the same flows between layer run 1 (as baseline) and layer run 2, 4 models.
M3.3 the decomposition under strict scoring for Haiku (8 cells) and Luna (7 cells, raw d logged no SQL).
Usage (from experiments/): python3 reanalysis/r2_x1_gap_uncertainty.py results/reanalysis-261201-r2
"""

from __future__ import annotations

import json
import random
import sys
from pathlib import Path

from e1_strict_tables import scorable
from grid_data import CELLS, ITERS, LABEL, MODELS, load_rows, strict_from_e1, truthy, write

KEYS = ("n", "base_right", "base_wrong", "rescue", "harm_wrong", "harm_unans")
RATES = {"rescue": ("rescue", "base_wrong"), "harm_wrong": ("harm_wrong", "base_right"),
         "harm_unans": ("harm_unans", "base_right")}


def counts(pairs) -> dict[int, list[int]]:
    """pairs: (qid, base_ok, new_ok, new_answered) -> per-question counts in KEYS order."""
    out: dict[int, list[int]] = {}
    for q, b, ok, ans in pairs:
        c = out.setdefault(q, [0] * len(KEYS))
        c[0] += 1
        c[1 + (not b)] += 1
        c[3] += ok and not b
        c[4] += b and ans and not ok
        c[5] += b and not ans
    return out


def rate(cnt: dict[int, list[int]], units, name: str) -> float:
    num, den = (KEYS.index(k) for k in RATES[name])
    return 100 * sum(cnt[q][num] for u in units for q in u) / sum(cnt[q][den] for u in units for q in u)


def boot(cnts: dict[str, dict], groups: list[list[int]], stat, seed: int = 0) -> list[float]:
    """Percentile CI of stat(units) with groups (questions or DBs) resampled together across models."""
    rng, vals = random.Random(seed), []
    for _ in range(ITERS):
        vals.append(stat([groups[rng.randrange(len(groups))] for _ in groups]))
    vals.sort()
    return [vals[int(0.025 * ITERS)], vals[int(0.975 * ITERS) - 1]]


def grid_pairs(model: str, score=None, cells=None):
    """(qid, raw ok, layer ok, layer answered) for every layer turn; score(row, run, job) overrides relaxed."""
    run1, rep = MODELS[model]
    sc = score or (lambda r, run, job: truthy(r.get("correct")))
    for c in cells or CELLS:
        rj, lj = CELLS[c]
        raw = load_rows(run1, rj)
        for run in (run1, rep):
            for q, r in load_rows(run, lj).items():
                yield q, sc(raw[q], run1, rj), sc(r, run, lj), truthy(r.get("answered"))


def noise_pairs(model: str):
    run1, rep = MODELS[model]
    for _, lj in CELLS.values():
        a, b = load_rows(run1, lj), load_rows(rep, lj)
        for q in a:
            yield q, truthy(a[q].get("correct")), truthy(b[q].get("correct")), truthy(b[q].get("answered"))


def flows_pp(cnt: dict[int, list[int]]) -> dict[str, float]:
    n = sum(c[0] for c in cnt.values())
    return {k: 100 * sum(c[KEYS.index(k)] for c in cnt.values()) / n for k in ("rescue", "harm_wrong", "harm_unans")}


def main() -> None:
    out_dir = Path(sys.argv[1])
    grid = {m: counts(grid_pairs(m)) for m in MODELS}
    qids = sorted(grid["luna"])
    db_of = {q: r["db_id"] for q, r in load_rows(MODELS["ds41"][0], "raw").items()}
    by_q = [[q] for q in qids]
    by_db = [[q for q in qids if db_of[q] == d] for d in sorted(set(db_of.values()))]
    res: dict = {"rates": {}, "luna_minus": {}, "noise_flows_pp": {}, "grid_flows_pp": {}, "strict": {}}
    md = ["# R2-M3. Uncertainty of the X1 gap decomposition (seed 0)", "", "## M3.1 Conditional rates (relaxed, 8 cells)", "",
          "| model | rate | % | CI by question | CI by DB cluster |", "|---|---|---|---|---|"]
    for m, cnt in grid.items():
        for name in RATES:
            pt = rate(cnt, by_q, name)
            ci_q = boot(grid, by_q, lambda u, c=cnt, n=name: rate(c, u, n))
            ci_db = boot(grid, by_db, lambda u, c=cnt, n=name: rate(c, u, n))
            res["rates"][f"{m}:{name}"] = {"pct": pt, "ci_question": ci_q, "ci_db": ci_db}
            md.append(f"| {LABEL[m]} | {name} | {pt:.1f} | [{ci_q[0]:.1f}, {ci_q[1]:.1f}] | [{ci_db[0]:.1f}, {ci_db[1]:.1f}] |")
    md += ["", "Luna's rate minus each other model's (paired resampling of the same questions / DBs):", "",
           "| rate | vs | Luna − other (pp) | CI by question | CI by DB cluster |", "|---|---|---|---|---|"]
    for name in RATES:
        for o in ("ds41", "qwen", "haiku"):
            def diff(u, n=name, o=o):
                return rate(grid["luna"], u, n) - rate(grid[o], u, n)
            pt, ci_q, ci_db = diff(by_q), boot(grid, by_q, diff), boot(grid, by_db, diff)
            res["luna_minus"][f"{name}:{o}"] = {"pp": pt, "ci_question": ci_q, "ci_db": ci_db}
            md.append(f"| {name} | {LABEL[o]} | {pt:+.1f} | [{ci_q[0]:.1f}, {ci_q[1]:.1f}] | [{ci_db[0]:.1f}, {ci_db[1]:.1f}] |")

    md += ["", "## M3.2 Noise floor: flows between layer run 1 and run 2 vs flows raw → layer (pp of layer turns)", "",
           "| model | raw→layer: rescue / harm wrong / harm unanswered | run1→run2: rescue / harm wrong / harm unanswered |",
           "|---|---|---|"]
    for m in MODELS:
        g, nz = flows_pp(grid[m]), flows_pp(counts(noise_pairs(m)))
        res["grid_flows_pp"][m], res["noise_flows_pp"][m] = g, nz
        md.append(f"| {LABEL[m]} | +{g['rescue']:.1f} / −{g['harm_wrong']:.1f} / −{g['harm_unans']:.1f} | "
                  f"+{nz['rescue']:.1f} / −{nz['harm_wrong']:.1f} / −{nz['harm_unans']:.1f} |")

    strict = strict_from_e1()
    md += ["", "## M3.3 Decomposition under strict (pp of layer turns; rates in %)", "",
           "| model | cells | rescue pp | harm wrong pp | harm unanswered pp | net pp | rescue % | harm wrong % |",
           "|---|---|---|---|---|---|---|---|"]
    for m in ("haiku", "luna"):
        cells = [c for c in CELLS if scorable(m, c)]
        cnt = counts(grid_pairs(m, strict, cells))
        f = flows_pp(cnt)
        net = f["rescue"] - f["harm_wrong"] - f["harm_unans"]
        res["strict"][m] = {"cells": cells, "flows_pp": f, "net_pp": net,
                            **{f"{k}_pct": rate(cnt, by_q, k) for k in RATES}}
        md.append(f"| {LABEL[m]} | {len(cells)} | +{f['rescue']:.1f} | −{f['harm_wrong']:.1f} | −{f['harm_unans']:.1f} | "
                  f"{net:+.1f} | {res['strict'][m]['rescue_pct']:.1f} | {res['strict'][m]['harm_wrong_pct']:.1f} |")
    write(out_dir, "R2-M3-x1-gap-uncertainty.md", "\n".join(md) + "\n")
    write(out_dir, "R2-M3.json", json.dumps(res, indent=1))
    print("\n".join(md))


if __name__ == "__main__":
    toy = counts([(1, True, False, True), (1, False, True, True), (2, True, False, False), (2, True, True, True)])
    assert toy == {1: [2, 1, 1, 1, 1, 0], 2: [2, 2, 0, 0, 0, 1]}
    assert rate(toy, [[1], [2]], "harm_wrong") == 100 / 3 and rate(toy, [[1], [2]], "rescue") == 100.0
    main()
