"""R0 gate: recompute Table 3 (tab:eval-main) from the logged relaxed `correct` flags and compare to the paper.

Point estimates are seed-free; CIs use seed 0 (the paper's) for the gate and seed 20261201 for the record.
Usage: python reanalysis/r0_reproduce_table3.py results/reanalysis-261130-r0
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

from grid_data import (CELLS, LABEL, MODELS, effect, gain_diffs, load_model, main_effect_diffs, pct, qids_of,
                       relaxed_logged, write)

# paper anchors from the runbook (pp, 1 decimal); key -> value
ANCHORS = {("ds41", "none", "raw"): 29.5, ("ds41", "none", "layer"): 43.8, ("ds41", "none", "delta"): 14.2,
           ("qwen", "m+c+d", "raw"): 35.8, ("qwen", "m+c+d", "layer"): 52.3,
           ("haiku", "none", "raw"): 36.8, ("haiku", "none", "layer"): 50.5, ("haiku", "none", "delta"): 13.7,
           ("haiku", "m+c+d", "raw"): 47.2, ("haiku", "m+c+d", "layer"): 47.4, ("haiku", "m+c+d", "delta"): 0.3,
           ("luna", "none", "raw"): 56.0, ("luna", "none", "layer"): 51.3, ("luna", "none", "delta"): -4.7,
           ("ds41", "pooled", "delta"): 19.7, ("qwen", "pooled", "delta"): 16.0, ("haiku", "pooled", "delta"): 7.4,
           ("luna", "pooled", "delta"): -8.4, ("ds41", "pooled", "ci_lo"): 14.9, ("ds41", "pooled", "ci_hi"): 24.5,
           ("luna", "pooled", "ci_lo"): -13.7, ("luna", "pooled", "ci_hi"): -3.4}


def table(model: str, seed: int, score=relaxed_logged) -> dict:
    g = load_model(model, score)
    q = qids_of(g)
    rows = {c: {"raw": pct(g[c]["raw"][i] for i in q), "layer": pct(g[c]["layer"][i] for i in q),
                "gain": effect(gain_diffs(g, [c], q), seed)} for c in CELLS}
    rows["pooled"] = {"gain": effect(gain_diffs(g, CELLS, q), seed)}
    me = {f: {arm: effect(main_effect_diffs(g, arm, f, q), seed) for arm in ("raw", "layer")} for f in "mcd"}
    for f in "mcd":
        inter = [lay - raw for raw, lay in zip(main_effect_diffs(g, "raw", f, q), main_effect_diffs(g, "layer", f, q))]
        me[f]["interaction"] = effect(inter, seed)
    turns = sum(len(g[c]["raw_rows"]) + sum(map(len, g[c]["layer_rows"])) for c in CELLS)
    return {"n_questions": len(q), "turns": turns, "rows": rows, "main_effects": me}


def value(t: dict, cell: str, what: str) -> float:
    r = t["rows"][cell]
    return {"raw": r.get("raw"), "layer": r.get("layer"), "delta": r["gain"]["pp"],
            "ci_lo": r["gain"]["ci95"][0], "ci_hi": r["gain"]["ci95"][1]}[what]


def main() -> None:
    out_dir = Path(sys.argv[1])
    paper_seed = {m: table(m, 0) for m in MODELS}
    runbook_seed = {m: table(m, 20261201) for m in MODELS}
    checks, ok = [], True
    for (m, cell, what), want in ANCHORS.items():
        got = round(value(paper_seed[m], cell, what), 1)
        checks.append({"model": m, "cell": cell, "what": what, "paper": want, "recomputed": got, "match": got == want})
        ok &= got == want
    for m, t in paper_seed.items():
        checks.append({"model": m, "cell": "*", "what": "turns", "paper": 4632, "recomputed": t["turns"],
                       "match": t["turns"] == 4632})
        ok &= t["turns"] == 4632

    md = [f"# R0 reproduce Table 3: {'PASS' if ok else 'FAIL'}", "",
          "Relaxed scores from logged `correct`; CI seed 0 (paper's seed). Anchors from runbook.", "",
          "| model | cell | what | paper | recomputed | match |", "|---|---|---|---|---|---|"]
    md += [f"| {c['model']} | {c['cell']} | {c['what']} | {c['paper']} | {c['recomputed']} | {'Y' if c['match'] else '**N**'} |"
           for c in checks]
    md += ["", "## Full table (seed 0)", "", "| content | " + " | ".join(f"{LABEL[m]} raw / layer / Δ" for m in MODELS) + " |",
           "|---|" + "---|" * len(MODELS)]
    for cell in CELLS:
        md.append(f"| {cell} | " + " | ".join(
            f"{t['rows'][cell]['raw']:.1f} / {t['rows'][cell]['layer']:.1f} / {t['rows'][cell]['gain']['pp']:+.1f}"
            + ("*" if t["rows"][cell]["gain"]["ci_excludes_0"] else "") for t in paper_seed.values()) + " |")
    md.append("| pooled | " + " | ".join(
        f"{t['rows']['pooled']['gain']['pp']:+.1f} [{t['rows']['pooled']['gain']['ci95'][0]:.1f}, "
        f"{t['rows']['pooled']['gain']['ci95'][1]:.1f}]" for t in paper_seed.values()) + " |")
    for f in "mcd":
        md.append(f"| main {f} (raw / layer / inter) | " + " | ".join(
            " / ".join(f"{t['main_effects'][f][k]['pp']:+.1f}" + ("*" if t['main_effects'][f][k]['ci_excludes_0'] else "")
                       for k in ("raw", "layer", "interaction")) for t in paper_seed.values()) + " |")
    md += ["", "`*` = 95% CI excludes 0 (paper bolds these)."]
    write(out_dir, "R0-table3.md", "\n".join(md) + "\n")
    write(out_dir, "R0.json", json.dumps({"pass": ok, "checks": checks, "seed0": paper_seed,
                                          "seed20261201": runbook_seed}, indent=1))
    print("\n".join(md[:len(checks) + 6]))


if __name__ == "__main__":
    main()
