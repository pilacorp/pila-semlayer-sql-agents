"""E-grid-ool: the 16-cell grid on the 283 out-of-language (tier-2) questions, four models; no model calls.

Same estimators as Table 3 (r0.table: raw = one run, layer = mean of two runs, seed-0 bootstrap) plus the
numbers the tier-2 subsection needs: answer rates, layer noise floor, Holm over content effects, DB-cluster
CIs, the division split (do metrics/concepts distilled from this tier's evidence recover ratio questions?),
the distilled objects themselves, and both tiers pooled (476 questions). Strict = E1 re-execution.

Usage (from experiments/, after `set -a; . ./bench.env; set +a`):
  python3 reanalysis/r3_tier2_grid.py strict results/reanalysis-261204-tier2   # re-execute SQL (product harness + BIRD DBs)
  python3 reanalysis/r3_tier2_grid.py report results/reanalysis-261204-tier2
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent)]

import yaml  # noqa: E402

import grid_data as gd  # noqa: E402
from grid_data import CELLS, LABEL, RES, effect, fmt, gain_diffs, load_model, main_effect_diffs, pct, qids_of  # noqa: E402

TIER1 = dict(gd.MODELS)
# one run per arm on tier 2 (D-tier2-single-layer-run): the run dir doubles as its own "replicate", so
# load_model's two-run layer mean equals the single run; a model still running is reported as partial pairs
TIER2 = {m: (f"ablation-261204-grid-ool-{m}", f"ablation-261204-grid-ool-{m}") for m in TIER1}
HAIKU_REP = "ablation-261204-grid-ool-haiku-layer-rep"  # partial replicate, used only as a tier-2 noise floor
DEF_CELLS = [c for c in CELLS if "m" in c.split("+") or "c" in c.split("+")]  # cells carrying distilled objects


def use(models: dict) -> None:
    """Point grid_data (and every module that imported its MODELS dict) at one tier's runs."""
    gd.MODELS.clear()
    gd.MODELS.update(models)


def divides(expr) -> bool:
    """A division outside string literals ('2015/2016' is a value, not a ratio)."""
    return "/" in re.sub(r"'[^']*'", "", str(expr or ""))


def layer_objects(cache: Path) -> dict:
    """Distilled metrics / calculated fields in the full layer of each DB, and how many of them divide."""
    out = {"metrics": 0, "concepts": 0, "metrics_divide": 0, "concepts_divide": 0}
    for f in sorted(cache.glob("mdl_*_sem_full.yaml")):
        doc = yaml.safe_load(f.read_text())
        objs = json.loads((cache / f.name.replace("mdl_", "evidence_objects_").replace("_sem_full.yaml", ".json")).read_text())
        names = {o.get("name") for kind in ("metrics", "concepts") for o in objs.get(kind, []) if isinstance(o, dict)}
        for k, m in (doc.get("metrics") or {}).items():
            if k.split(".", 1)[1] in names:
                out["metrics"] += 1
                out["metrics_divide"] += divides(m.get("expression"))
        for model in doc["models"].values():
            for fname, fld in model["fields"].items():
                if fld.get("calculated"):
                    out["concepts"] += 1
                    out["concepts_divide"] += divides(fld.get("expression"))
    return out


def rates(g: dict, qids, key: str) -> dict:
    """% of turns with `key` truthy (answered) or with no query run, per arm, pooled over the eight cells."""
    def flag(r):
        return (r.get("n_queries", 0) == 0) if key == "no_query" else gd.truthy(r.get(key))
    raw = [flag(g[c]["raw_rows"][q]) for c in CELLS for q in qids]
    lay = [flag(run[q]) for c in CELLS for run in g[c]["layer_rows"] for q in qids]
    return {"raw": pct(raw), "layer": pct(lay)}


def run_rows(run: str, job: str) -> dict | None:
    """Non-error turns of one cell, or None while the cell is incomplete (< 283 questions)."""
    path = RES / run / job / "turns.jsonl"
    if not path.exists():
        return None
    rows = {r["question_id"]: r for r in map(json.loads, filter(str.strip, path.read_text().splitlines()))
            if not r.get("error")}
    return rows if len(rows) == 283 else None


def complete(m: str) -> bool:
    return all(run_rows(TIER2[m][0], j) for pair in CELLS.values() for j in pair)


def haiku_noise() -> dict:
    """Tier-2 noise floor: Haiku layer replicate - run 1 on the replicate cells that finished."""
    out = {}
    for c, (_, lj) in CELLS.items():
        a, b = run_rows(TIER2["haiku"][0], lj), run_rows(HAIKU_REP, lj)
        if a and b:
            x, y = ({q: gd.truthy(r[q].get("correct")) for q in a} for r in (a, b))
            out[c] = {"diff_pp": pct(y.values()) - pct(x.values()), "disagree_pct": pct(x[q] != y[q] for q in x)}
    return out


def partial_pairs(run: str, div: set) -> dict:
    """Content cells whose raw and layer arms both finished (Luna, or a model still running)."""
    out = {}
    for c, (rj, lj) in CELLS.items():
        a, b = run_rows(run, rj), run_rows(run, lj)
        if a and b:
            d = {q: float(gd.truthy(b[q]["correct"])) - float(gd.truthy(a[q]["correct"])) for q in a}
            out[c] = {"raw": pct(gd.truthy(a[q]["correct"]) for q in a), "layer": pct(gd.truthy(b[q]["correct"]) for q in a),
                      "gain": effect(list(d.values()), 0), "gain_divides": effect([v for q, v in d.items() if q in div], 0)}
    return out


def subset(g: dict, keep) -> dict:
    q = [i for i in qids_of(g) if keep(i)]
    cells = {c: {"raw": pct(g[c]["raw"][i] for i in q), "layer": pct(g[c]["layer"][i] for i in q),
                 "gain": effect(gain_diffs(g, [c], q), 0)} for c in CELLS}
    return {"n": len(q), "cells": cells, "pooled": effect(gain_diffs(g, CELLS, q), 0),
            "layer_m": effect(main_effect_diffs(g, "layer", "m", q), 0),
            "raw_m": effect(main_effect_diffs(g, "raw", "m", q), 0),
            "layer_c": effect(main_effect_diffs(g, "layer", "c", q), 0),
            "layer_defs_minus_nodefs": effect([sum(g[c]["layer"][i] for c in DEF_CELLS) / len(DEF_CELLS)
                                               - (g["none"]["layer"][i] + g["d"]["layer"][i]) / 2 for i in q], 0)}


def report(out_dir: Path) -> None:
    from e3_database_dependence import cluster_ci
    from r0_reproduce_table3 import table
    from r2_strict_robustness import holm, test
    from summarize_coverage import division_ids

    use(TIER2)
    strict_path = out_dir / "E1-turns.jsonl"
    strict = gd.strict_from_e1(strict_path) if strict_path.exists() else None
    div = division_ids()
    full = [m for m in TIER2 if complete(m)]
    res: dict = {"objects": layer_objects(RES / TIER2["ds41"][0] / "cache"), "models": {}, "noise_haiku": haiku_noise(),
                 "partial": {m: partial_pairs(run, div) for m, run in
                             [(m, TIER2[m][0]) for m in TIER2 if m not in full]}}
    fam: dict = {"layer_main": {}, "raw_main": {}, "interaction": {}}
    for m in full:
        g = load_model(m)
        q = qids_of(g)
        assert len(q) == 283, (m, len(q))
        db_of = {i: g["none"]["raw_rows"][i]["db_id"] for i in q}
        t = table(m, 0)
        r = {"relaxed": t, "answered": rates(g, q, "answered"), "no_query": rates(g, q, "no_query"),
             "pooled_cluster": cluster_ci(dict(zip(q, gain_diffs(g, CELLS, q))), db_of, seed=0),
             "division": subset(g, lambda i: i in div), "no_division": subset(g, lambda i: i not in div)}
        if strict:
            r["strict"] = table(m, 0, strict)
        for f in "mcd":
            raw_d, lay_d = main_effect_diffs(g, "raw", f, q), main_effect_diffs(g, "layer", f, q)
            fam["raw_main"][f"{m}:{f}"] = test(raw_d)
            fam["layer_main"][f"{m}:{f}"] = test(lay_d)
            fam["interaction"][f"{m}:{f}"] = test([b - a for a, b in zip(raw_d, lay_d)])
        res["models"][m] = r
    for name, tests in fam.items():
        for k, (thr, ok) in holm({k: v["p_boot"] for k, v in tests.items()}).items():
            tests[k] |= {"holm_threshold": thr, "holm_survives": ok}
    res["holm"] = fam

    # both tiers, 476 questions: per-question scores of each tier's own grid, paired by question
    use(TIER1)
    tier1 = {m: load_model(m) for m in TIER1}
    use(TIER2)
    res["both_tiers"] = {}  # tier-1 layer cells are two-run means, tier-2 cells one run
    for m in full:
        g2, g1 = load_model(m), tier1[m]
        q1, q2 = qids_of(g1), qids_of(g2)
        assert not set(q1) & set(q2)
        diffs = gain_diffs(g1, CELLS, q1) + gain_diffs(g2, CELLS, q2)
        res["both_tiers"][m] = {"n": len(diffs), "pooled": effect(diffs, 0), "cells": {
            c: {"raw": pct([g1[c]["raw"][i] for i in q1] + [g2[c]["raw"][i] for i in q2]),
                "layer": pct([g1[c]["layer"][i] for i in q1] + [g2[c]["layer"][i] for i in q2]),
                "gain": effect(gain_diffs(g1, [c], q1) + gain_diffs(g2, [c], q2), 0)} for c in CELLS}}
    for m, cells in res["partial"].items():  # partial models: per finished pair only, no pooled row
        g1 = tier1[m]
        q1 = qids_of(g1)
        res["both_tiers"][m] = {"n": len(q1) + 283, "pooled": None, "cells": {}}
        for c in cells:
            a, b = (run_rows(TIER2[m][0], j) for j in CELLS[c])
            d2 = [float(gd.truthy(b[q]["correct"])) - float(gd.truthy(a[q]["correct"])) for q in a]
            res["both_tiers"][m]["cells"][c] = {"gain": effect(gain_diffs(g1, [c], q1) + d2, 0)}
    (out_dir / "tier2_grid.json").write_text(json.dumps(res, indent=1, default=str))
    (out_dir / "tier2_grid.md").write_text(markdown(res))
    print(markdown(res))


def markdown(res: dict) -> str:
    ms = list(res["models"])
    md = ["# E-grid-ool: tier-2 grid (283 questions, relaxed unless stated, seed 0)", "",
          f"Distilled objects in the full layer (DeepSeek cache): {res['objects']}", "",
          "| cell | " + " | ".join(f"{LABEL[m]} raw / layer / Δ" for m in ms) + " |", "|---" * (len(ms) + 1) + "|"]
    for c in CELLS:
        md.append(f"| {c} | " + " | ".join(
            f"{x['raw']:.1f} / {x['layer']:.1f} / {fmt(x['gain'])}"
            for x in (res["models"][m]["relaxed"]["rows"][c] for m in ms)) + " |")
    md.append("| pooled | " + " | ".join(fmt(res["models"][m]["relaxed"]["rows"]["pooled"]["gain"]) for m in ms) + " |")
    if all("strict" in res["models"][m] for m in ms):
        md.append("| pooled, strict | " + " | ".join(fmt(res["models"][m]["strict"]["rows"]["pooled"]["gain"])
                                                  for m in ms) + " |")
    md.append("| pooled, DB-cluster CI | " + " | ".join(
        "[{:.1f}, {:.1f}]".format(*res["models"][m]["pooled_cluster"]["ci95"]) for m in ms) + " |")
    md += ["", "## Answer rates, no-query rates (% of turns)", ""]
    for m in ms:
        r = res["models"][m]
        md.append(f"- {LABEL[m]}: answered raw {r['answered']['raw']:.1f} / layer {r['answered']['layer']:.1f}; "
                  f"no query raw {r['no_query']['raw']:.1f} / layer {r['no_query']['layer']:.1f}")
    nz = res["noise_haiku"]
    if nz:
        d, dis = [v["diff_pp"] for v in nz.values()], [v["disagree_pct"] for v in nz.values()]
        md.append(f"- Haiku layer noise floor ({len(nz)} replicate cells: {', '.join(nz)}): replicate−run1 "
                  f"{min(d):+.1f} to {max(d):+.1f} pp, disagree {min(dis):.0f}–{max(dis):.0f}%")
    if res["partial"]:  # models whose grid is incomplete: per finished pair only
        md += ["", "## Incomplete grids (cells whose raw and layer arms both finished; one run)", ""]
    for m, cells in res["partial"].items():
        md += [f"- {LABEL[m]} {c}: {x['raw']:.1f} → {x['layer']:.1f}, Δ {fmt(x['gain'])}; divides Δ {fmt(x['gain_divides'])}"
               for c, x in cells.items()] or [f"- {LABEL[m]}: no complete pair"]
    md += ["", "## Content effects (Holm at 0.05 within each family)", "", "| family | test | pp [CI] | p | Holm |",
           "|---|---|---|---|---|"]
    for fam, tests in res["holm"].items():
        md += [f"| {fam} | {k} | {fmt(v)} | {v['p_boot']:.4f} | {'yes' if v['holm_survives'] else 'no'} |"
               for k, v in tests.items()]
    md += ["", "## Division split (gold SQL divides vs not)", ""]
    for m in ms:
        for part in ("division", "no_division"):
            s = res["models"][m][part]
            md.append(f"- {LABEL[m]} {part} (n={s['n']}): pooled Δ {fmt(s['pooled'])}; none "
                      f"{s['cells']['none']['raw']:.1f}→{s['cells']['none']['layer']:.1f}, m+c+d "
                      f"{s['cells']['m+c+d']['raw']:.1f}→{s['cells']['m+c+d']['layer']:.1f}; layer m {fmt(s['layer_m'])}, raw m {fmt(s['raw_m'])}, "
                      f"layer c {fmt(s['layer_c'])}, layer defs−nodefs {fmt(s['layer_defs_minus_nodefs'])}")
    md += ["", "## Both tiers pooled (476 questions)", ""]
    for m, b in res["both_tiers"].items():
        if b["pooled"] is None:
            md.append(f"- {LABEL[m]} (incomplete grid): " + "; ".join(f"{c} Δ {fmt(x['gain'])}" for c, x in b["cells"].items()))
            continue
        md.append(f"- {LABEL[m]}: pooled Δ {fmt(b['pooled'])}; none {b['cells']['none']['raw']:.1f}→"
                  f"{b['cells']['none']['layer']:.1f}; d {b['cells']['d']['raw']:.1f}→{b['cells']['d']['layer']:.1f} "
                  f"({fmt(b['cells']['d']['gain'])})")
    return "\n".join(md) + "\n"


def main() -> None:
    step, out_dir = sys.argv[1], Path(sys.argv[2])
    out_dir.mkdir(parents=True, exist_ok=True)
    if step == "strict":
        use(TIER2)
        import e1_reexecute_final_sql as e1
        sys.argv = [sys.argv[0], str(out_dir), *[m for m in TIER2 if complete(m)]]
        e1.main()
    else:
        report(out_dir)


if __name__ == "__main__":
    assert divides("{a} / {b}") and not divides("{season} = '2015/2016'")
    main()
