"""Interface x content interactions and the all-tier interface gain (review Q1, Q3).

Interaction of a content kind = its main effect in the layer arm minus its main effect in the raw arm,
paired per question. MDE = 2.8 x bootstrap SE (80% power, alpha 0.05).
All-tier gain pools the expressible d cell (layer = two-run mean) with the out-of-language d cell.

Usage: python summarize_interface_content_interaction.py results/ablation-261103-grid-ds41 \
           --layer-rep results/ablation-261108-ds41-layer-rep --ool results/ablation-261028-coverage-ds
"""

from __future__ import annotations

import argparse
import json
import random
from pathlib import Path

from summarize_factorial_grid import CELLS, FACTOR_CELLS, FACTORS, averaged, bootstrap_p, correct, load


def per_question_effect(scores: dict[str, dict], code: str, qids: list) -> dict:
    with_f = [c for c, f in FACTOR_CELLS.items() if code in f]
    without = [c for c, f in FACTOR_CELLS.items() if code not in f]
    return {q: sum(scores[c][q] for c in with_f) / 4 - sum(scores[c][q] for c in without) / 4 for q in qids}


def summarize(diffs: list[float], iters: int = 10000, seed: int = 0) -> dict:
    rng, n = random.Random(seed), len(diffs)
    means = sorted(sum(diffs[rng.randrange(n)] for _ in range(n)) / n for _ in range(iters))
    mean = sum(diffs) / n
    se = (sum((m - mean) ** 2 for m in means) / (iters - 1)) ** 0.5
    return {"n": n, "pp": round(100 * mean, 1),
            "ci95_pp": [round(100 * means[int(0.025 * iters)], 1), round(100 * means[int(0.975 * iters)], 1)],
            "p_boot": round(bootstrap_p(diffs), 4), "mde_pp": round(100 * 2.8 * se, 1)}


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("run", type=Path)
    ap.add_argument("--layer-rep", type=Path, action="append", default=[])
    ap.add_argument("--ool", type=Path, help="out-of-language run with no_semantic / semantic_full (d cell)")
    ap.add_argument("--out", type=Path)
    args = ap.parse_args()

    raw = {k: correct(load(args.run, r)) for k, (r, _) in CELLS.items()}
    layer = {k: averaged([correct(load(args.run, s))] + [correct(load(rep, s)) for rep in args.layer_rep])
             for k, (_, s) in CELLS.items()}
    qids = sorted(set.intersection(*(set(d) for d in (*raw.values(), *layer.values()))))

    out: dict = {"main_effects": {}, "interaction": {}}
    for name, code in FACTORS.items():
        r, l = per_question_effect(raw, code, qids), per_question_effect(layer, code, qids)
        out["main_effects"][name] = {"raw": summarize(list(r.values())), "layer": summarize(list(l.values()))}
        out["interaction"][name] = summarize([l[q] - r[q] for q in qids])

    if args.ool:
        t2_raw, t2_layer = correct(load(args.ool, "no_semantic")), correct(load(args.ool, "semantic_full"))
        t2 = sorted(set(t2_raw) & set(t2_layer))
        diffs = [layer["notes"][q] - raw["notes"][q] for q in qids] + [t2_layer[q] - t2_raw[q] for q in t2]
        acc = lambda d, keys: 100 * sum(d[q] for q in keys) / len(keys)  # noqa: E731
        n1, n2 = len(qids), len(t2)
        out["all_tier_d_cell"] = {
            "n": n1 + n2,
            "raw_pct": round((acc(raw["notes"], qids) * n1 + acc(t2_raw, t2) * n2) / (n1 + n2), 1),
            "layer_pct": round((acc(layer["notes"], qids) * n1 + acc(t2_layer, t2) * n2) / (n1 + n2), 1),
            "gain": summarize(diffs)}

    text = json.dumps(out, indent=1)
    if args.out:
        args.out.write_text(text)
    print(text)


if __name__ == "__main__":
    main()
