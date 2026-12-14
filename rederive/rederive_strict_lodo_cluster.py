"""E1 (strict), E3 (LODO, DB-cluster bootstrap, per-DB decomposition) and the relaxed pooled gains, recomputed
from results/rederive-261201/strict-turns.jsonl (own re-execution + logged relaxed flags).

Writes results/rederive-261201/values-strict-lodo-cluster.json.
"""
import json
from collections import defaultdict

from grid_logs import CELLS, MODELS, OUT, QIDS, QUESTIONS, cluster_ci, pct, summary

TURNS = [json.loads(x) for x in (OUT / "strict-turns.jsonl").read_text().splitlines()]
DBS = sorted({q["db_id"] for q in QUESTIONS.values()})


def per_q(model: str, key: str) -> dict:
    """arm -> cell -> qid -> score (raw: run 1, layer: mean of runs 1-2); missing turns count as 0."""
    acc = defaultdict(lambda: defaultdict(lambda: defaultdict(list)))
    for t in TURNS:
        if t["model"] == model:
            acc[t["arm"]][t["cell"]][t["question_id"]].append(float(t[key]))
    runs = {"raw": 1, "layer": 2}
    return {arm: {c: {q: sum(acc[arm][c][q]) / runs[arm] for q in QIDS} for c in CELLS} for arm in runs}


def gain(s: dict, cells) -> dict:
    """Per-question interface gain pooled over the given content rows."""
    return {q: sum(s["layer"][c][q] - s["raw"][c][q] for c in cells) / len(cells) for q in QIDS}


def main_effect(cell_scores: dict, f: str) -> dict:
    w = [c for c in CELLS if f in c.split("+")]
    wo = [c for c in CELLS if c not in w]
    return {q: (sum(cell_scores[c][q] for c in w) - sum(cell_scores[c][q] for c in wo)) / 4 for q in QIDS}


def cell_acc(s: dict, arm: str) -> dict:
    return {c: pct(sum(s[arm][c].values()) / 193) for c in CELLS}


def reject_rate(model: str, arm: str, cells, denom: str) -> dict:
    """Share of relaxed-correct turns (logged flag, or own re-execution) that strict match rejects."""
    ts = [t for t in TURNS if t["model"] == model and t["arm"] == arm and t["cell"] in cells and t[denom]]
    return {"pct": pct(sum(not t["strict"] for t in ts) / len(ts)), "rejected": sum(not t["strict"] for t in ts),
            "denominator_turns": len(ts)}


out = {"relaxed": {}, "strict": {}, "lodo": {}, "cluster": {}}
gains = {}
for m in MODELS:
    rel = per_q(m, "logged_correct")
    gains[m] = gain(rel, list(CELLS))
    out["relaxed"][m] = {"cell_raw": cell_acc(rel, "raw"), "cell_layer": cell_acc(rel, "layer"),
                         "pooled_8rows": summary(gains[m])}
    # LODO: drop one database, pooled gain over the rest
    lodo = {d: pct(sum(v for q, v in gains[m].items() if QUESTIONS[q]["db_id"] != d)
                   / sum(QUESTIONS[q]["db_id"] != d for q in QIDS)) for d in DBS}
    out["lodo"][m] = {"min": min(lodo.values()), "max": max(lodo.values()), "per_dropped_db": lodo}
    lo, hi = cluster_ci(gains[m])
    out["cluster"][m] = {"pp": pct(sum(gains[m].values()) / 193), "ci": [pct(lo), pct(hi)]}

out["lodo"]["ordering_ds>qwen>haiku>luna_every_drop"] = all(
    out["lodo"]["ds41"]["per_dropped_db"][d] > out["lodo"]["qwen"]["per_dropped_db"][d]
    > out["lodo"]["haiku"]["per_dropped_db"][d] > out["lodo"]["luna"]["per_dropped_db"][d] for d in DBS)
for m in ("qwen", "haiku", "luna"):
    did = {q: gains[m][q] - gains["ds41"][q] for q in QIDS}
    lo, hi = cluster_ci(did)
    out["cluster"][f"{m}-ds41"] = {"pp": pct(sum(did.values()) / 193), "ci": [pct(lo), pct(hi)],
                                    "question_boot": summary(did)}

# Luna per-DB decomposition of the pooled relaxed gain: sum_db (n_db/193) * delta_db
dec = {}
for d in DBS:
    qs = [q for q in QIDS if QUESTIONS[q]["db_id"] == d]
    delta = sum(gains["luna"][q] for q in qs) / len(qs)
    dec[d] = {"n": len(qs), "delta_db_pp": pct(delta), "contribution_pp": round(100 * len(qs) / 193 * delta, 2)}
total = sum(v["contribution_pp"] for v in dec.values())
out["luna_per_db"] = {"sum_pp": round(total, 2), "per_db": dec,
                      "codebase_share_of_total": round(dec["codebase_community"]["contribution_pp"] / total, 3)}

# E1 strict
seven = [c for c in CELLS if c != "d"]
for m in MODELS:
    st, rel = per_q(m, "strict"), per_q(m, "logged_correct")
    e = {"turns_with_sql": {a: sum(t["has_sql"] for t in TURNS if t["model"] == m and t["arm"] == a)
                            for a in ("raw", "layer")},
         "cell_layer": cell_acc(st, "layer"), "layer_main_effects": {f: summary(main_effect(st["layer"], f))
                                                                     for f in "mcd"}}
    if m in ("haiku", "luna"):
        rows = list(CELLS) if m == "haiku" else seven
        e["cell_raw"] = cell_acc(st, "raw")
        e["pooled_strict"] = summary(gain(st, rows)) | {"rows": len(rows)}
        e["pooled_relaxed_same_rows"] = summary(gain(rel, rows)) | {"rows": len(rows)}
        if m == "haiku":  # Luna's raw d cell has no SQL, so its raw strict main effects are not defined
            e["interaction"] = {f: summary({q: main_effect(st["layer"], f)[q] - main_effect(st["raw"], f)[q]
                                            for q in QIDS}) for f in "mcd"}
        e["reject_rate"] = {f"{arm}_{den}": reject_rate(m, arm, rows if arm == "raw" else list(CELLS), den)
                            for arm in ("raw", "layer") for den in ("logged_correct", "relaxed")}
        if m == "luna":
            e["reject_rate"]["layer_7rows_logged_correct"] = reject_rate(m, "layer", seven, "logged_correct")
            e["pooled_strict_8rows_d_raw_as_wrong"] = summary(gain(st, list(CELLS)))
    out["strict"][m] = e
out["strict"]["requeried_haiku_luna"] = sum(out["strict"][m]["turns_with_sql"][a]
                                            for m in ("haiku", "luna") for a in ("raw", "layer"))
out["strict"]["requeried_ds_qwen_layer"] = sum(out["strict"][m]["turns_with_sql"]["layer"] for m in ("ds41", "qwen"))

(OUT / "values-strict-lodo-cluster.json").write_text(json.dumps(out, indent=1))
print(json.dumps(out, indent=1))
