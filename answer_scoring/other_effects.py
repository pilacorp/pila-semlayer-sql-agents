"""Abstention cost and content main effects under both scoring rules, one-value questions."""
from collections import defaultdict

import numpy as np
from turn_table import CELLS, MODELS, TURNS, one_value, show, show_bounds, table

for tier in (1, 2):
    qs = one_value(tier)
    print(f"== tier {tier}: cost of layer turns without a successful query")
    for m, name in MODELS.items():
        sel = [t for t in TURNS if t["tier"] == tier and t["model"] == m and t["one_value"]]
        raw = {(t["q"], t["cell"]): t for t in sel if t["arm"] == "raw"}
        layer = [t for t in sel if t["arm"] == "layer"]
        out = f"{name}: {100*np.mean([not t['answered'] for t in layer]):.1f}% of turns"
        for k in ("relaxed", "low"):
            by = defaultdict(list)
            for t in layer:
                by[t["q"]].append(0 if t["answered"] else 100 * (raw[t["q"], t["cell"]][k] - float(t[k])))
            out += f" | {k} {show([np.mean(by[q]) for q in qs], qs, tier)}"
        print(out)
    print(f"== tier {tier}: main effect of each content kind")
    for m, name in MODELS.items():
        for kind in "mcd":
            w = np.array([0.25 if kind in c.split("+") else -0.25 for c in CELLS])
            for arm in ("raw", "layer"):
                a = {k: table(tier, m, arm, k, qs) for k in ("relaxed", "low", "high_no_query")}
                lo = np.where(w > 0, a["low"], a["high_no_query"]) @ w
                hi = np.where(w > 0, a["high_no_query"], a["low"]) @ w
                print(f"{name} {arm} {kind}: last query {show(a['relaxed'] @ w, qs, tier)} | visible answers {show(a['low'] @ w, qs, tier)} | bounds {show_bounds(lo, hi, qs, tier)}")
