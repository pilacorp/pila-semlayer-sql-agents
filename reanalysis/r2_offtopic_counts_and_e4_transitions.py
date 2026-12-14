"""Round 2, M4.1 + M3.4: off-topic counts under both detectors, and E4 state transitions (no model calls).

M4.1 Per model over all 16 layer runs: off-topic refusals by
  (A) abstention_cost.json / E4 rule: off_topic(turn) on unanswered turns (the paper's 2.5/1.0/2.5/5.1%), and
  (B) X1 first-match triage (catalog / join wording is checked first), with every denominator stated.
M3.4 Luna, cells d and none: questions refused off-topic in any grid turn; per (question, cell, run) the state in the
  grid vs without the rule (E4): right / answered wrong / unanswered / off-topic refusal; transition counts, accuracy and
  answer rate on those questions.
Usage (from experiments/): python3 reanalysis/r2_offtopic_counts_and_e4_transitions.py results/reanalysis-261201-r2
"""

from __future__ import annotations

import json
import sys
from collections import Counter
from pathlib import Path

from grid_data import CELLS, LABEL, MODELS, load_rows, off_topic, pct, truthy, write
from x1_why_layer_hurts_luna import reason

E4 = ("ablation-261130-e4-luna-no-offtopic", "ablation-261130-e4-luna-no-offtopic-rep")
STATES = ("right", "answered wrong", "unanswered", "off-topic refusal")


def state(r: dict) -> str:
    if truthy(r.get("answered")):
        return "right" if truthy(r.get("correct")) else "answered wrong"
    return "off-topic refusal" if off_topic(r) else "unanswered"


def main() -> None:
    out_dir = Path(sys.argv[1])
    res: dict = {"offtopic": {}, "e4": {}}
    md = ["# R2-M4.1 Off-topic refusals: two detectors, same denominators", "",
          "| model | layer turns | unanswered | (A) off_topic rule | (A) % of layer turns | (A) % of unanswered | "
          "(B) X1 first-match | (B) % of layer turns |", "|---|---|---|---|---|---|---|---|"]
    for m, runs in MODELS.items():
        turns = [r for _, lj in CELLS.values() for run in runs for r in load_rows(run, lj).values()]
        un = [r for r in turns if not truthy(r.get("answered"))]
        a, b = sum(map(off_topic, un)), sum(reason(r) == "off-topic refusal" for r in un)
        res["offtopic"][m] = {"layer_turns": len(turns), "unanswered": len(un), "A_rule": a, "B_x1_first_match": b}
        md.append(f"| {LABEL[m]} | {len(turns)} | {len(un)} | {a} | {100 * a / len(turns):.1f} | {100 * a / len(un):.1f} | "
                  f"{b} | {100 * b / len(turns):.1f} |")
    md += ["", "(A) − (B) = refusals whose text also matches the catalog/join wording that X1 checks first.", ""]

    grid = MODELS["luna"]
    md += ["# R2-M3.4 E4 on the questions the grid refused as off-topic (Luna, cells d and none, 2 runs)", ""]
    for cell in ("d", "none"):
        lj = CELLS[cell][1]
        g = [load_rows(r, lj) for r in grid]
        n = [load_rows(r, lj) for r in E4]
        qs = sorted(q for q in g[0] if any(off_topic(run[q]) for run in g))
        trans = Counter((state(g[i][q]), state(n[i][q])) for q in qs for i in (0, 1))
        gt, nt = [g[i][q] for q in qs for i in (0, 1)], [n[i][q] for q in qs for i in (0, 1)]
        stats = {"questions": len(qs), "turns": len(gt),
                 "grid": {"acc_pct": pct(truthy(r.get("correct")) for r in gt), "answered_pct": pct(truthy(r.get("answered")) for r in gt)},
                 "no_offtopic": {"acc_pct": pct(truthy(r.get("correct")) for r in nt), "answered_pct": pct(truthy(r.get("answered")) for r in nt)},
                 "transitions": {f"{a} -> {b}": v for (a, b), v in sorted(trans.items())}}
        res["e4"][cell] = stats
        md += [f"## cell {cell}: {len(qs)} questions, {len(gt)} turn pairs (run i of grid vs run i of E4)", "",
               f"Accuracy {stats['grid']['acc_pct']:.1f}% → {stats['no_offtopic']['acc_pct']:.1f}%; "
               f"answered {stats['grid']['answered_pct']:.1f}% → {stats['no_offtopic']['answered_pct']:.1f}%", "",
               "| grid \\ no-offtopic | " + " | ".join(STATES) + " |", "|---|" + "---|" * len(STATES)]
        md += [f"| {a} | " + " | ".join(str(trans.get((a, b), 0)) for b in STATES) + " |" for a in STATES]
        # held-out check: select on grid run 1 only, compare grid run 2 with both E4 runs (no selection on the outcome)
        q1 = sorted(q for q in g[0] if off_topic(g[0][q]))
        g2, e = [g[1][q] for q in q1], [n[i][q] for q in q1 for i in (0, 1)]
        stats["held_out"] = {"questions": len(q1),
                             "grid_run2": {"acc_pct": pct(truthy(r.get("correct")) for r in g2), "answered_pct": pct(truthy(r.get("answered")) for r in g2)},
                             "no_offtopic": {"acc_pct": pct(truthy(r.get("correct")) for r in e), "answered_pct": pct(truthy(r.get("answered")) for r in e)}}
        h = stats["held_out"]
        md += ["", f"Held-out (refused in grid run 1: {len(q1)} q): grid run 2 accuracy {h['grid_run2']['acc_pct']:.1f}%, answered "
               f"{h['grid_run2']['answered_pct']:.1f}% → E4 {h['no_offtopic']['acc_pct']:.1f}%, {h['no_offtopic']['answered_pct']:.1f}%", ""]
        assert sum(trans.values()) == 2 * len(qs)
    write(out_dir, "R2-M4.1-M3.4-offtopic-and-e4-transitions.md", "\n".join(md) + "\n")
    write(out_dir, "R2-M4.1-M3.4.json", json.dumps(res, indent=1))
    print("\n".join(md))


if __name__ == "__main__":
    main()
