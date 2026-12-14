"""E1 steps 4-7: strict (BIRD EX) version of Table 3 from E1-turns.jsonl (written by e1_reexecute_final_sql.py).

- cross-check: relaxed on re-executed SQL vs logged `correct` (must agree on >= 99% of turns that have SQL)
- strict table for models whose raw turns logged SQL (Haiku, Luna); layer-only strict for DeepSeek/Qwen
- relaxed-right / strict-wrong turns: rule-based class + 20 sampled per model (10 raw + 10 layer, seed 20261201)
  (a) only extra columns, same distinct rows as gold; (b) extra columns change the rows (more distinct rows);
  (c) other (same width, column order differs, ...). The sample is checked by hand in E1-manual-check.md.
Usage: python reanalysis/e1_strict_tables.py results/reanalysis-261130-e1
"""

from __future__ import annotations

import csv
import io
import json
import random
import sys
from collections import Counter
from pathlib import Path

from grid_data import (CELLS, LABEL, MODELS, SEED, effect, fmt, gain_diffs, load_model, load_rows, main_effect_diffs,
                       pct, qids_of, write)


def scorable(model: str, cell: str) -> bool:
    """False when a run of the cell did not log final_sql at all (older harness; e.g. Luna raw d, 191/193 rows)."""
    run1, rep = MODELS[model]
    rj, lj = CELLS[cell]
    runs = [load_rows(run, job) for run, job in ((run1, rj), (run1, lj), (rep, lj))]
    return all(sum("final_sql" not in r for r in rows.values()) <= len(rows) // 2 for rows in runs)


def klass(t: dict) -> str:
    if t["pred_cols"] and t["gold_cols"] and t["pred_cols"] > t["gold_cols"]:
        distinct_pred = len({tuple(map(str, r)) for r in t["pred_sample"]})
        distinct_gold = len({tuple(map(str, r)) for r in t["gold_sample"]})
        same = t["pred_rows"] == t["gold_rows"] if t["pred_rows"] > 5 or t["gold_rows"] > 5 else distinct_pred == distinct_gold
        return "a" if same else "b"
    return "c"


def main() -> None:
    out_dir = Path(sys.argv[1])
    turns = [json.loads(line) for line in (out_dir / "E1-turns.jsonl").read_text().splitlines()]
    by_key = {(t["run"], t["job"], t["question_id"]): t for t in turns}
    res: dict = {"models": {}}
    md = ["# E1. Strict scoring (BIRD EX) of the grid", ""]

    # step 4: cross-check per model x arm
    md += ["## Cross-check: relaxed on re-run vs logged relaxed", "", "| model | arm | turns with SQL | agree % | "
           "no SQL | rerun error | rerun timeout |", "|---|---|---|---|---|---|---|"]
    for (m, arm), ts in sorted(Counter((t["model"], t["arm"]) for t in turns).items()):
        sel = [t for t in turns if t["model"] == m and t["arm"] == arm]
        with_sql = [t for t in sel if t["has_sql"]]
        status = Counter(t["status"] for t in sel)
        agree = pct(t["relaxed"] == t["logged_correct"] for t in with_sql) if with_sql else None
        res["models"].setdefault(m, {})[f"crosscheck_{arm}"] = {
            "turns": len(sel), "with_sql": len(with_sql), "agree_pct": agree, "status": dict(status),
            "disagree": [(t["job"], t["run_no"], t["question_id"], t["logged_correct"], t["relaxed"], t["status"])
                         for t in with_sql if t["relaxed"] != t["logged_correct"]]}
        md.append(f"| {m} | {arm} | {len(with_sql)} | {agree:.2f} | {status['no_sql']} | {status['error']} | "
                  f"{status['timeout']} |" if agree is not None else
                  f"| {m} | {arm} | 0 | n/a (no SQL logged) | {status['no_sql']} | - | - |")

    # step 5: strict tables
    strict = lambda row, run, job: float(by_key[(run, job, row["question_id"])]["strict"])  # noqa: E731
    for m in ("haiku", "luna"):
        g, gl = load_model(m, strict), load_model(m)
        q = qids_of(g)
        ok = [c for c in CELLS if scorable(m, c)]
        rows = {c: {"raw": pct(g[c]["raw"][i] for i in q), "layer": pct(g[c]["layer"][i] for i in q),
                    "gain": effect(gain_diffs(g, [c], q)) if c in ok else None,
                    "relaxed_gain": effect(gain_diffs(gl, [c], q))} for c in CELLS}
        pooled, pooled_rel = effect(gain_diffs(g, ok, q)), effect(gain_diffs(gl, ok, q))
        arms = ("raw", "layer") if len(ok) == len(CELLS) else ("layer",)
        me = {f: {arm: effect(main_effect_diffs(g, arm, f, q)) for arm in arms} for f in "mcd"}
        if len(arms) == 2:
            for f in "mcd":
                me[f]["interaction"] = effect([l - r for r, l in zip(main_effect_diffs(g, "raw", f, q),
                                                                     main_effect_diffs(g, "layer", f, q))])
        res["models"][m] |= {"strict_cells": ok, "strict_rows": rows, "strict_pooled": pooled,
                             "relaxed_pooled_same_cells": pooled_rel, "strict_main_effects": me}
        star = lambda e: fmt(e) + ("*" if e["ci_excludes_0"] else "") if e else "n/a"  # noqa: E731
        md += ["", f"## {LABEL[m]}: strict accuracy (relaxed Δ for reference)", "",
               "| content | raw | layer | Δ strict [CI] | Δ relaxed [CI] |", "|---|---|---|---|---|"]
        md += [f"| {c} | {r['raw']:.1f}{'' if c in ok else ' (SQL not logged)'} | {r['layer']:.1f} | {star(r['gain'])} | "
               f"{fmt(r['relaxed_gain'])} |" for c, r in rows.items()]
        md.append(f"| pooled ({len(ok)} rows) | | | {star(pooled)} | {fmt(pooled_rel)} |")
        md += [f"| main {f} raw / layer / interaction | | | " + " / ".join(
            star(me[f].get(k)) for k in ("raw", "layer", "interaction")) + " | |" for f in "mcd"]
    for m in ("ds41", "qwen"):  # raw turns logged no SQL: layer arm only
        g = load_model(m, strict)
        q = qids_of(g)
        layer = {c: pct(g[c]["layer"][i] for i in q) for c in CELLS}
        me = {f: effect(main_effect_diffs(g, "layer", f, q)) for f in "mcd"}
        res["models"][m] |= {"strict_layer_acc": layer, "strict_layer_main_effects": me}
        md += ["", f"## {LABEL[m]}: layer arm only (raw SQL not logged)", "",
               "| " + " | ".join(CELLS) + " |", "|" + "---|" * len(CELLS), "| " + " | ".join(f"{v:.1f}" for v in layer.values()) + " |",
               "", "Layer main effects strict: " + ", ".join(f"{f} {fmt(e)}" for f, e in me.items())]

    # step 6: relaxed-right strict-wrong
    flips = [t for t in turns if t["relaxed"] and not t["strict"]]
    for t in flips:
        t["class"] = klass(t)
    md += ["", "## Relaxed right, strict wrong", "", "| model | arm | turns | % of relaxed-right | a | b | c |",
           "|---|---|---|---|---|---|---|"]
    for m in ("haiku", "luna", "ds41", "qwen"):
        for arm in ("raw", "layer"):
            sel = [t for t in flips if t["model"] == m and t["arm"] == arm]
            right = sum(t["relaxed"] for t in turns if t["model"] == m and t["arm"] == arm)
            if not right:
                continue
            c = Counter(t["class"] for t in sel)
            res["models"][m][f"flips_{arm}"] = {"n": len(sel), "relaxed_right": right, "classes": dict(c)}
            md.append(f"| {m} | {arm} | {len(sel)} | {100 * len(sel) / right:.1f} | {c['a']} | {c['b']} | {c['c']} |")
    rng = random.Random(SEED)
    sample = []
    for m in ("haiku", "luna"):
        for arm in ("raw", "layer"):
            pool = sorted((t for t in flips if t["model"] == m and t["arm"] == arm),
                          key=lambda t: (t["job"], t["run_no"], t["question_id"]))
            sample += rng.sample(pool, min(10, len(pool)))
    buf = io.StringIO()
    w = csv.writer(buf)
    w.writerow(["question_id", "model", "arm", "cell", "run", "class_rule", "class_manual", "note", "pred_colnames",
                "pred_cols", "gold_cols", "pred_rows", "gold_rows", "pred_sample", "gold_sample", "final_sql", "gold_sql"])
    for t in sample:
        w.writerow([t["question_id"], t["model"], t["arm"], t["cell"], t["run_no"], t["class"], "", "",
                    "|".join(t["pred_colnames"]), t["pred_cols"], t["gold_cols"], t["pred_rows"], t["gold_rows"],
                    json.dumps(t["pred_sample"]), json.dumps(t["gold_sample"]), t["final_sql"], t["gold_sql"]])
    csv_path = out_dir / "E1-relaxed-vs-strict-disagreements.csv"
    if not csv_path.exists():  # keep the hand-filled class_manual / note columns on reruns
        write(out_dir, csv_path.name, buf.getvalue())
    write(out_dir, "E1-strict-table.md", "\n".join(md) + "\n")
    write(out_dir, "E1-strict.json", json.dumps(res, indent=1, default=str))
    print("\n".join(md))


if __name__ == "__main__":
    main()
