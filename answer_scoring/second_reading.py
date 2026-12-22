"""Second blind reading of 200 judged answers by two Claude Opus 5.6 readers: agreement with the judges, and the corrected drop with their grades."""
import json
import os
from collections import Counter

import numpy as np
from turn_table import HERE, MODELS, TURNS, one_value, table


def lines(name):
    return [json.loads(x) for x in open(os.path.join(HERE, "judge", name))]


judged = {x["id"]: x for x in lines("graded_answers.jsonl")}
turn = {(t["tier"], t["model"], t["arm"], t["q"]): t for t in TURNS if t["cell"] == "none" and t["run"] == 1}
rows = [{**judged[x["id"]], **x} for x in lines("second_reading.jsonl")]
for x in rows:
    t = turn[x["tier"], x["model"], x["arm"], x["q"]]
    x["credit"] = t["one_value"] and t["in_text"] and not x["relaxed"]  # right by the text rule only
    x["judges"] = x["astra"] if x["astra"] == x["neon"] else "U"
    x["readers"] = x["opus_1"] if x["opus_1"] == x["opus_2"] else "U"


def agreement(a, b, items, label):
    u, v, n = [x[a] for x in items], [x[b] for x in items], len(items)
    po = sum(p == q for p, q in zip(u, v)) / n
    pe = sum(u.count(c) * v.count(c) for c in "CWU") / n**2
    print(f"{label}: n={n} agree {100*po:.1f}% kappa {(po-pe)/(1-pe):.3f}", dict(Counter(p + q for p, q in zip(u, v))))


agreement("opus_1", "opus_2", rows, "readers with each other")
for r in ("opus_1", "opus_2"):
    for j in ("astra", "neon"):
        agreement(r, j, rows, f"{r} with {j}")
agreement("readers", "judges", [x for x in rows if x["credit"]], "text-only credits, both readers with both judges")
agreement("readers", "judges", [x for x in rows if not x["credit"]], "random others, both readers with both judges")

everything = one_value(1)
flags = json.load(open(os.path.join(HERE, "question_flags.json")))
suspect = {x["q"] for x in rows if x["gold_suspect"] and x["tier"] == 1} | set(flags["gold_wrong"])
rng = np.random.default_rng(0)
for label, qs in (("all one-value questions", everything), ("without questions whose gold any reading suspects", [q for q in everything if q not in suspect])):
    at = {q: k for k, q in enumerate(qs)}
    w = np.vstack([np.ones((1, len(qs))), rng.multinomial(len(qs), np.full(len(qs), 1 / len(qs)), 10000)])
    for who in ("judges", "readers"):
        rate, count = {}, {}
        for arm in ("raw", "layer"):
            ok, n = np.zeros(len(qs)), np.zeros(len(qs))
            for x in rows:
                if x["credit"] and x["arm"] == arm and x["q"] in at:
                    ok[at[x["q"]]] += x[who] == "C"
                    n[at[x["q"]]] += 1
            rate[arm], count[arm] = (w @ ok) / np.maximum(w @ n, 1), f"{ok.sum():.0f}/{n.sum():.0f}"
        out = []
        for m, name in MODELS.items():
            t = {(a, k): table(1, m, a, k, qs).mean(1) for a in ("raw", "layer") for k in ("relaxed", "low", "high")}
            add = {a: rate[a] * (w @ (t[a, "low"] - t[a, "relaxed"])) for a in ("raw", "layer")}
            drop = (add["raw"] - add["layer"] - w @ (t["layer", "high"] - t["layer", "low"])) / w.sum(1)
            out.append("%s %.1f [%.1f, %.1f]" % (name, drop[0], *np.percentile(drop[1:], [2.5, 97.5])))
        print(f"corrected drop, {label} (n={len(qs)}), {who} accept raw {count['raw']} layer {count['layer']}: " + "; ".join(out))
