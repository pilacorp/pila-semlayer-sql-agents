"""Shared loader: bounds per turn, question-by-cell averages, bootstrap intervals."""
import gzip
import json
import os

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
CELLS = ["none", "m", "c", "d", "m+c", "m+d", "c+d", "m+c+d"]
MODELS = {"ds41": "DeepSeek V4.1 Flash", "qwen": "Qwen3.8-flash", "haiku": "Claude Haiku 5.5", "luna": "GPT-6 Luna"}
TURNS = [json.loads(x) for x in gzip.open(HERE + "/turn_flags.jsonl.gz")]
DB = {(t["tier"], t["q"]): t["db"] for t in TURNS}

for t in TURNS:
    if not t["one_value"]:
        continue
    t["low"] = t["relaxed"] or t["in_text"]
    unknown = t["cut"] and not t["low"]
    # a cut answer cannot hold the gold value if no query ran, or if the only result shown lacks it
    impossible = not t["answered"] or (t["n_ok"] == 1 and t["in_last_result"] is False)
    t["impossible"] = impossible
    t["high"] = t["low"] or unknown
    t["high_no_query"] = t["low"] or (unknown and t["answered"])
    t["high_tight"] = t["low"] or (unknown and not impossible)


def one_value(tier):
    return sorted({t["q"] for t in TURNS if t["tier"] == tier and t["one_value"]})


def table(tier, model, arm, key, qs, cells=CELLS):
    """questions x cells, in percent, averaged over runs."""
    row = {q: i for i, q in enumerate(qs)}
    s = np.zeros((len(qs), len(cells)))
    n = s.copy()
    for t in TURNS:
        if t["tier"] == tier and t["model"] == model and t["arm"] == arm and t["q"] in row and t["cell"] in cells:
            if t[key] is not None:
                s[row[t["q"]], cells.index(t["cell"])] += t[key]
                n[row[t["q"]], cells.index(t["cell"])] += 1
    return 100 * s / np.where(n > 0, n, np.nan)


def ci(v, qs, tier, by_db=False, b=10000):
    v, rng = np.asarray(v, float), np.random.default_rng(0)
    if not by_db:
        return np.percentile(v[rng.integers(0, len(v), (b, len(v)))].mean(1), [2.5, 97.5])
    db = np.array([DB[tier, q] for q in qs])
    names = sorted(set(db))
    s, n = np.array([v[db == d].sum() for d in names]), np.array([(db == d).sum() for d in names])
    i = rng.integers(0, len(names), (b, len(names)))
    return np.percentile(s[i].sum(1) / n[i].sum(1), [2.5, 97.5])


def show(v, qs, tier):
    a, d = ci(v, qs, tier), ci(v, qs, tier, True)
    return f"{np.mean(v):+.1f} [{a[0]:.1f}, {a[1]:.1f}] db [{d[0]:.1f}, {d[1]:.1f}]"


def show_bounds(lo, hi, qs, tier):
    q = ci(lo, qs, tier)[0], ci(hi, qs, tier)[1]
    d = ci(lo, qs, tier, True)[0], ci(hi, qs, tier, True)[1]
    return f"[{lo.mean():+.1f}, {hi.mean():+.1f}] CI [{q[0]:.1f}, {q[1]:.1f}] db [{d[0]:.1f}, {d[1]:.1f}]"
