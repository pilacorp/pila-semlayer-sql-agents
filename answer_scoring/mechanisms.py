"""Why turns whose answer holds the gold value fail relaxed EX, and how accuracy varies with query count."""
from collections import Counter

from turn_table import MODELS, TURNS


def reason(t):
    if not t["answered"]:
        return "no successful query"
    if not t["sql_logged"]:
        return "SQL not logged"
    if (t["last_width"] or 0) > 8:
        return "over 8 columns"
    if t["in_last_result"]:
        return "in last result, extra rows"
    return "not in last result, 2+ queries" if (t["n_ok"] or 0) >= 2 else "not in last result, 1 query"


for m, name in MODELS.items():
    for arm in ("raw", "layer"):
        x = [t for t in TURNS if t["tier"] == 1 and t["model"] == m and t["arm"] == arm and t["one_value"]]
        wrong = [t for t in x if not t["relaxed"]]
        hit = [t for t in wrong if t["in_text"]]
        print(f"{name} {arm}: turns {len(x)}, EX-wrong {len(wrong)}, answer holds gold {len(hit)}", dict(Counter(map(reason, hit))))
        by = {k: [t for t in x if min(t["n_queries"], 3) == k] for k in (1, 2, 3)}
        print("   queries:", {k: f"n={len(v)} EX {100*sum(t['relaxed'] for t in v)/len(v):.0f} answer {100*sum(t['low'] for t in v)/len(v):.0f}" for k, v in by.items() if v},
              f"2+ queries {100*sum(t['n_queries'] >= 2 for t in x)/len(x):.0f}%, cut {100*sum(t['cut'] for t in x)/len(x):.0f}%")
print("check of the tightening rule on uncut EX-wrong turns: wrong / used")
for tier in (1, 2):
    for arm in ("layer", "raw"):
        x = [t for t in TURNS if t["tier"] == tier and t["arm"] == arm and t["one_value"] and not t["relaxed"] and not t["cut"] and t["impossible"]]
        print(tier, arm, sum(t["in_text"] for t in x), "/", len(x))
print("same, filter-passing layer arm by model:", {m: "%d/%d" % (sum(t["in_text"] for t in x), len(x)) for m in MODELS for x in [[
    t for t in TURNS if t["tier"] == 1 and t["model"] == m and t["arm"] == "layer" and t["one_value"] and not t["relaxed"] and not t["cut"] and t["impossible"]]]})
