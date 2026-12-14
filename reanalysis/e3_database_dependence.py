"""E3: does the interface gain depend on which databases are in the benchmark?

Per-DB pooled gain, leave-one-DB-out (11 drops) and a DB-cluster bootstrap (resample 11 DBs with replacement,
keep all their questions; ratio-of-sums mean), 10,000 resamples, seed 20261201. Same for the DiDs of the paper
and for DeepSeek's layer-arm main effect of d.
Usage: python reanalysis/e3_database_dependence.py results/reanalysis-261130-e3
"""

from __future__ import annotations

import csv
import io
import json
import random
import sys
from pathlib import Path

from grid_data import CELLS, ITERS, LABEL, MODELS, SEED, effect, gain_diffs, load_model, main_effect_diffs, qids_of, write

PAPER_CI = {"ds41": (14.9, 24.5), "qwen": (11.3, 20.7), "haiku": (1.9, 12.8), "luna": (-13.7, -3.4),
            "haiku-ds41": (-17.6, -7.1), "luna-ds41": (-34.4, -22.0), "ds41-qwen": (-0.7, 8.3)}


def cluster_ci(diffs: dict[int, float], db_of: dict[int, str], seed: int = SEED) -> dict:
    dbs = sorted(set(db_of.values()))
    s = {d: sum(v for q, v in diffs.items() if db_of[q] == d) for d in dbs}
    n = {d: sum(db_of[q] == d for q in diffs) for d in dbs}
    rng = random.Random(seed)
    means = []
    for _ in range(ITERS):
        pick = [dbs[rng.randrange(len(dbs))] for _ in dbs]
        means.append(sum(s[d] for d in pick) / sum(n[d] for d in pick))
    means.sort()
    return {"pp": 100 * sum(s.values()) / sum(n.values()),
            "ci95": [100 * means[int(0.025 * ITERS)], 100 * means[int(0.975 * ITERS) - 1]]}


def lodo(diffs: dict[int, float], db_of: dict[int, str]) -> dict[str, float]:
    return {d: 100 * sum(v for q, v in diffs.items() if db_of[q] != d) / sum(db_of[q] != d for q in diffs)
            for d in sorted(set(db_of.values()))}


def main() -> None:
    out_dir = Path(sys.argv[1])
    grids = {m: load_model(m) for m in MODELS}
    q = qids_of(grids["ds41"])
    db_of = {i: grids["ds41"]["none"]["raw_rows"][i]["db_id"] for i in q}
    dbs = sorted(set(db_of.values()))
    gain = {m: dict(zip(q, gain_diffs(g, CELLS, q))) for m, g in grids.items()}
    series = dict(gain)
    for a, b in (("haiku", "ds41"), ("luna", "ds41"), ("ds41", "qwen")):
        series[f"{a}-{b}"] = {i: gain[a][i] - gain[b][i] for i in q}
    series["ds41 layer main d"] = dict(zip(q, main_effect_diffs(grids["ds41"], "layer", "d", q)))

    res = {"n_per_db": {d: sum(v == d for v in db_of.values()) for d in dbs}, "series": {}}
    for name, diffs in series.items():
        res["series"][name] = {"question_bootstrap": effect([diffs[i] for i in q]), "cluster_bootstrap": cluster_ci(diffs, db_of),
                               "per_db": {d: 100 * sum(v for i, v in diffs.items() if db_of[i] == d) /
                                          res["n_per_db"][d] for d in dbs}, "lodo": lodo(diffs, db_of)}
    order_full = sorted(MODELS, key=lambda m: -res["series"][m]["question_bootstrap"]["pp"])
    flips = {d: o for d in dbs if (o := sorted(MODELS, key=lambda m: -res["series"][m]["lodo"][d])) != order_full}
    res |= {"order_full": order_full, "order_changes_when_dropping": flips}

    md = ["# E3. Database dependence", "", "| DB | n | " + " | ".join(LABEL[m] for m in MODELS) + " |",
          "|---|---|" + "---|" * len(MODELS)]
    md += [f"| {d} | {res['n_per_db'][d]} | " + " | ".join(f"{res['series'][m]['per_db'][d]:+.1f}" for m in MODELS) + " |"
           for d in dbs]
    md += ["", "| series | point | CI per question | CI per DB cluster | paper CI | LODO min–max |", "|---|---|---|---|---|---|"]
    for name, r in res["series"].items():
        qb, cb, lo = r["question_bootstrap"], r["cluster_bootstrap"], r["lodo"]
        paper = PAPER_CI.get(name)
        md.append(f"| {name} | {qb['pp']:+.1f} | [{qb['ci95'][0]:.1f}, {qb['ci95'][1]:.1f}] | "
                  f"[{cb['ci95'][0]:.1f}, {cb['ci95'][1]:.1f}] | {list(paper) if paper else '-'} | "
                  f"{min(lo.values()):+.1f} – {max(lo.values()):+.1f} |")
    md += ["", f"Order by pooled gain: {' > '.join(order_full)}. Changes under LODO: "
           + (", ".join(f"drop {d}: {' > '.join(o)}" for d, o in flips.items()) or "none") + "."]
    buf = io.StringIO()
    w = csv.writer(buf)
    w.writerow(["series", "dropped_db", "pooled_pp"])
    for name, r in res["series"].items():
        for d, v in r["lodo"].items():
            w.writerow([name, d, f"{v:.4f}"])
    write(out_dir, "E3-per-db.md", "\n".join(md) + "\n")
    write(out_dir, "E3-lodo.csv", buf.getvalue())
    write(out_dir, "E3-cluster-bootstrap.json", json.dumps(res, indent=1))
    print("\n".join(md))


if __name__ == "__main__":
    main()
