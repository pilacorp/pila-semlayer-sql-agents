"""Two blinded LLM judges on base-cell answers: agreement, check of the text rule, and gaps with bounds."""
import json
import os
from collections import Counter, defaultdict

import numpy as np
from turn_table import DB, HERE, MODELS, TURNS, one_value, show, show_bounds, table

ITEMS = [json.loads(x) for x in open(os.path.join(HERE, "judge/graded_answers.jsonl"))]
TURN = {(t["tier"], t["model"], t["arm"], t["q"]): t for t in TURNS if t["cell"] == "none" and t["run"] == 1}
for x in ITEMS:
    x["t"] = TURN[x["tier"], x["model"], x["arm"], x["q"]]
    x["both"] = x["astra"] if x["astra"] == x["neon"] else "U"


def agreement(items, name):
    a, b, n = [x["astra"] for x in items], [x["neon"] for x in items], len(items)
    po = sum(p == q for p, q in zip(a, b)) / n
    pe = sum(a.count(c) * b.count(c) for c in "CWU") / n**2
    print(f"{name}: n={n} agree {100*po:.1f}% kappa {(po-pe)/(1-pe):.3f}", dict(Counter(p + q for p, q in zip(a, b))))


agreement(ITEMS, "all")
for m in MODELS:
    agreement([x for x in ITEMS if x["model"] == m], m)
for tier in (1, 2):
    for arm in ("raw", "layer"):
        c = defaultdict(Counter)
        for x in ITEMS:
            t = x["t"]
            if x["tier"] == tier and x["arm"] == arm and t["one_value"]:
                c["text holds gold" if t["in_text"] else "relaxed EX only" if t["relaxed"] else "neither, cut" if t["cut"] else "neither, uncut"][x["both"]] += 1
        print(f"text rule vs judges (U: undecided or split), tier {tier} {arm}:", {k: dict(v) for k, v in c.items()})
    c = Counter((x["arm"], x["both"]) for x in ITEMS if x["tier"] == tier and x["relaxed"])
    print(f"relaxed-EX-right turns, tier {tier}:", dict(c))


def gap(tier, model, keep, label, weight=None):
    q = defaultdict(dict)
    for x in ITEMS:
        if x["tier"] == tier and x["model"] == model and keep(x):
            q[x["q"]][x["arm"]] = x
    qs = [k for k, v in sorted(q.items()) if len(v) == 2]
    f = lambda g: np.array([[100.0 * g(q[k][arm]) for arm in ("raw", "layer")] for k in qs])
    ex, low = f(lambda x: x["relaxed"]), f(lambda x: x["both"] == "C")
    # an undecided answer from a turn without a successful query is counted as wrong
    high = f(lambda x: x["both"] == "C" or (x["both"] == "U" and x["t"]["answered"]))
    e = ex[:, 1] - ex[:, 0]
    lo, hi = low[:, 1] - high[:, 0], high[:, 1] - low[:, 0]
    print(f"tier {tier} {MODELS[model]} {label} n={len(qs)}: last query {ex[:,0].mean():.1f}/{ex[:,1].mean():.1f} {show(e, qs, tier)}\n"
          f"     answers raw {low[:,0].mean():.1f}-{high[:,0].mean():.1f} layer {low[:,1].mean():.1f}-{high[:,1].mean():.1f} gap {show_bounds(lo, hi, qs, tier)}\n"
          f"     smallest change {show(hi - e, qs, tier)}")


for tier in (1, 2):
    for m in MODELS:
        if any(x["tier"] == tier and x["model"] == m for x in ITEMS):
            gap(tier, m, lambda x: True, "all judged")
            gap(tier, m, lambda x: x["t"]["one_value"], "one-value")
            gap(tier, m, lambda x: not x["t"]["one_value"], "multi-value")


# How often the judges confirm an answer that only the text rule credits, and what that does to the smallest drop.
for arm in ("raw", "layer"):
    x = [x for x in ITEMS if x["tier"] == 1 and x["arm"] == arm and x["t"]["one_value"] and x["t"]["in_text"] and not x["t"]["cut"]]
    print("uncut filter-passing answers that hold the gold value,", arm, len(x), "rejected by both judges", sum(i["both"] == "W" for i in x))
credits = {(m, arm): [x for x in ITEMS if x["tier"] == 1 and x["model"] == m and x["arm"] == arm
                      and x["t"]["one_value"] and x["t"]["in_text"] and not x["relaxed"]] for m in MODELS for arm in ("raw", "layer")}
for arm in ("raw", "layer"):
    print("text-only credits accepted by both judges,", arm,
          {m: f"{sum(x['both'] == 'C' for x in credits[m, arm])}/{len(credits[m, arm])}" for m in MODELS})
qs = one_value(1)
Q = {q: k for k, q in enumerate(qs)}
rng = np.random.default_rng(0)
B = 10000
draw = {"questions": rng.multinomial(len(qs), np.full(len(qs), 1 / len(qs)), B)}
db = np.array([DB[1, q] for q in qs])
names = sorted(set(db))
draw["databases"] = rng.multinomial(len(names), np.full(len(names), 1 / len(names)), B)[:, [names.index(d) for d in db]]
# accepted and all text-only credits per question
acc, tot = {}, {}
for key, x in credits.items():
    acc[key], tot[key] = np.zeros(len(qs)), np.zeros(len(qs))
    for y in x:
        acc[key][Q[y["q"]]] += y["both"] == "C"
        tot[key][Q[y["q"]]] += 1


def rates(arm, models, w):
    a, n = sum(acc[m, arm] for m in models), sum(tot[m, arm] for m in models)
    return (w @ a) / np.maximum(w @ n, 1)


print("drop of the gap when every cut layer answer counts as right and text-only credits count at the judges' rate;")
print("questions (or databases) are resampled for the gap and the rates together")
for m, name in MODELS.items():
    t = {(arm, k): table(1, m, arm, k, qs).mean(1) for arm in ("raw", "layer") for k in ("relaxed", "low", "high", "high_tight")}
    base = t["layer", "relaxed"] - t["raw", "relaxed"]
    add = {arm: t[arm, "low"] - t[arm, "relaxed"] for arm in ("raw", "layer")}
    for upper in ("high", "high_tight"):
        cut = t["layer", upper] - t["layer", "low"]
        for label, models, full in (("pooled rates", list(MODELS), False), ("all layer credits accepted", list(MODELS), True), ("own rates", [m], False)):
            out = []
            for how, w in [("point", np.ones((1, len(qs))))] + list(draw.items()):
                n = w.sum(1)
                pr, pl = rates("raw", models, w), 1.0 if full else rates("layer", models, w)
                drop = -(pl * (w @ add["layer"]) + w @ cut - pr * (w @ add["raw"])) / n
                gap = (w @ base) / n - drop
                out.append(f"drop {drop[0]:.1f}, gap at most {gap[0]:+.1f}" if how == "point" else
                           f"{how}: drop [%.1f, %.1f] gap [%.1f, %.1f]" % (*np.percentile(drop, [2.5, 97.5]), *np.percentile(gap, [2.5, 97.5])))
            print(f"  {name} {upper} {label}: " + " | ".join(out))
