"""Layer minus raw under last-query and answer scoring, with bounds for cut answers."""
import json
import os

from turn_table import HERE, MODELS, one_value, show, show_bounds, table

FLAGS = json.load(open(os.path.join(HERE, "question_flags.json")))


def gaps(tier, qs, upper):
    for m, name in MODELS.items():
        a = {(arm, k): table(tier, m, arm, k, qs).mean(1) for arm in ("raw", "layer") for k in ["relaxed", "low"] + upper}
        ex = a["layer", "relaxed"] - a["raw", "relaxed"]
        print(f"{name}: last query raw {a['raw','relaxed'].mean():.1f} layer {a['layer','relaxed'].mean():.1f} gap {show(ex, qs, tier)}")
        for k in upper:
            lo, hi = a["layer", "low"] - a["raw", k], a["layer", k] - a["raw", "low"]
            print(f"   {k}: raw {a['raw','low'].mean():.1f}-{a['raw',k].mean():.1f} layer {a['layer','low'].mean():.1f}-{a['layer',k].mean():.1f}"
                  f" gap {show_bounds(lo, hi, qs, tier)}")
            print(f"      smallest change of the gap {show(hi - ex, qs, tier)}")


if __name__ == "__main__":
    q1, q2 = one_value(1), one_value(2)
    print(f"== filter-passing, one-value, n={len(q1)}")
    gaps(1, q1, ["high", "high_tight"])
    print(f"\n== filter-rejected, one-value, n={len(q2)}")
    gaps(2, q2, ["high", "high_no_query"])
    refused, wrong = set(FLAGS["joins_refused"]), set(FLAGS["gold_wrong"])
    changed = set(FLAGS["changed_in_arcwise_plat"])
    for name, qs in (("joins the layer can resolve", [q for q in q1 if q not in refused]),
                     ("joins the layer refuses", [q for q in q1 if q in refused]),
                     ("without wrong gold queries", [q for q in q1 if q not in wrong]),
                     ("unchanged by the Arcwise-Plat corrections", [q for q in q1 if q not in changed]),
                     ("neither changed nor flagged", [q for q in q1 if q not in changed | wrong])):
        print(f"\n== filter-passing, {name}, n={len(qs)}")
        gaps(1, qs, ["high", "high_tight"])
    print("\n== strict and relaxed EX beside visible answers (cells with strict scores only)")
    for tier, m, cells in ((1, "haiku", None), (1, "luna", ["none", "m", "c", "m+c", "m+d", "c+d", "m+c+d"]),
                           *((2, m, None) for m in MODELS)):
        qs = one_value(tier)
        kw = {"cells": cells} if cells else {}
        import numpy as np
        d = [np.nanmean(table(tier, m, "layer", k, qs, **kw), 1) - np.nanmean(table(tier, m, "raw", k, qs, **kw), 1)
             for k in ("strict", "relaxed", "low")]
        print(tier, m, *(f"{k} {show(v, qs, tier)}" for k, v in zip(("strict", "relaxed", "answers"), d)))
