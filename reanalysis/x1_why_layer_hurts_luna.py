"""X1 (outside the runbook): why the layer arm loses to raw SQL for GPT-6 Luna, compared with the other three models.

Per model over all 8 cells (raw = 1 run, layer = 2 runs, relaxed `correct` as logged): raw and layer accuracy, layer
accuracy when answered, share of layer turns unanswered, raw accuracy on those questions (counterfactual cost if the
layer had matched raw there), share of guard-hit turns that still end in an answer, and a keyword triage of why the
unanswered turns stopped. Same abstention rules as E4 / abstention_cost.py, so the numbers match the paper's.
Usage (from experiments/): python3 reanalysis/x1_why_layer_hurts_luna.py results/reanalysis-261130-x1
"""

from __future__ import annotations

import collections
import json
import re
import sys
from pathlib import Path

from grid_data import CELLS, LABEL, MODELS, guarded, load_rows, off_topic, pct, truthy, write

# shortcut: keyword triage of the final answer text, first match wins; hand-label a sample if a paper claim rests on it
REASONS = {"catalog lacks a field/metric/relationship": re.compile(
               r"cannot express|can.t express|not available|isn.t available|no (metric|field|relationship|column)|"
               r"does not (contain|include|have)|doesn.t (contain|include|have)|not in the (catalog|semantic)"),
           "join refused / ambiguous path": re.compile(r"multipl(y|ies) root|relationship path|ambiguous|rejected|governed")}


def reason(r: dict) -> str:
    a = (r.get("answer") or "").lower()
    hit = next((k for k, p in REASONS.items() if p.search(a)), None)
    if hit:
        return hit
    if off_topic(r):
        return "off-topic refusal"
    return "no query, other text" if r.get("n_queries", 0) == 0 else "queried, no usable result"


def model_stats(model: str) -> dict:
    run1, rep = MODELS[model]
    raw_acc, layer_turns, unans, why, flips = [], [], [], collections.Counter(), collections.Counter()
    for rj, lj in CELLS.values():
        raw = load_rows(run1, rj)
        raw_acc += [truthy(r.get("correct")) for r in raw.values()]
        for run in (run1, rep):
            for q, r in load_rows(run, lj).items():
                layer_turns.append(r)
                raw_ok, ok, ans = truthy(raw[q].get("correct")), truthy(r.get("correct")), truthy(r.get("answered"))
                flips["raw right, layer unanswered"] += raw_ok and not ans
                flips["raw right, layer answered wrong"] += raw_ok and ans and not ok
                flips["raw wrong, layer right"] += ok and not raw_ok
                if not ans:
                    unans.append(raw_ok)
                    why[reason(r)] += 1
    answered = [r for r in layer_turns if truthy(r.get("answered"))]
    hit = [r for r in layer_turns if guarded(r)]
    n = len(layer_turns)
    return {"raw_acc_pct": pct(raw_acc), "layer_acc_pct": pct(truthy(r.get("correct")) for r in layer_turns),
            "layer_acc_when_answered_pct": pct(truthy(r.get("correct")) for r in answered),
            "layer_turns": n, "unanswered": len(unans), "unanswered_pct": 100 * len(unans) / n,
            "raw_correct_on_unanswered_pct": pct(unans), "counterfactual_cost_pp": 100 * sum(unans) / n,
            "guard_hit_turns": len(hit), "answered_after_guard_hit_pct": pct(truthy(r.get("answered")) for r in hit),
            "unanswered_reasons": dict(why.most_common()),
            "gap_decomposition_pp": {k: 100 * v / n for k, v in flips.items()}}


def main() -> None:
    out_dir = Path(sys.argv[1])
    res = {m: model_stats(m) for m in MODELS}
    luna = res["luna"]
    assert sum(luna["unanswered_reasons"].values()) == luna["unanswered"]
    for s in res.values():  # layer − raw = saves − both kinds of losses (per layer turn, raw paired by question)
        d = s["gap_decomposition_pp"]
        net = d["raw wrong, layer right"] - d["raw right, layer unanswered"] - d["raw right, layer answered wrong"]
        assert abs(net - (s["layer_acc_pct"] - s["raw_acc_pct"])) < 1e-9
    md = ["# X1. Why the layer loses to raw SQL for Luna (relaxed, 8 cells, layer = 2 runs)", "",
          "| model | raw % | layer % | layer % when answered | layer unanswered % | raw right on those % | "
          "cost pp | answered after guard hit % |", "|---|---|---|---|---|---|---|---|"]
    for m, s in res.items():
        md.append(f"| {LABEL[m]} | {s['raw_acc_pct']:.1f} | {s['layer_acc_pct']:.1f} | "
                  f"{s['layer_acc_when_answered_pct']:.1f} | {s['unanswered_pct']:.1f} ({s['unanswered']}) | "
                  f"{s['raw_correct_on_unanswered_pct']:.1f} | {s['counterfactual_cost_pp']:.1f} | "
                  f"{s['answered_after_guard_hit_pct']:.1f} ({s['guard_hit_turns']}) |")
    md += ["", "Where the gap comes from (pp of layer turns; layer − raw = saves − losses):", "",
           "| model | raw wrong, layer right | raw right, layer unanswered | raw right, layer answered wrong | net |",
           "|---|---|---|---|---|"]
    for m, s in res.items():
        d = s["gap_decomposition_pp"]
        md.append(f"| {LABEL[m]} | +{d['raw wrong, layer right']:.1f} | −{d['raw right, layer unanswered']:.1f} | "
                  f"−{d['raw right, layer answered wrong']:.1f} | {s['layer_acc_pct'] - s['raw_acc_pct']:+.1f} |")
    md += ["", "Unanswered layer turns by reason (keyword triage of the final answer, first match wins):", "",
           "| model | " + " | ".join(REASONS) + " | off-topic refusal | no query, other text | queried, no usable result |",
           "|---|---|---|---|---|---|"]
    cols = list(REASONS) + ["off-topic refusal", "no query, other text", "queried, no usable result"]
    md += [f"| {LABEL[m]} | " + " | ".join(str(s["unanswered_reasons"].get(c, 0)) for c in cols) + " |"
           for m, s in res.items()]
    write(out_dir, "X1-why-layer-hurts-luna.md", "\n".join(md) + "\n")
    write(out_dir, "X1.json", json.dumps(res, indent=1))
    print("\n".join(md))


if __name__ == "__main__":
    main()
