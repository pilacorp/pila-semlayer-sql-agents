"""E2: does the m (metrics) content help on the questions a kept metric can answer?

Covered = analyze_metric_coverage.metric_cover (exact or argmax) of a metric kept in the grid layer: metrics in
cache/mdl_<db>_sem_metrics.yaml that are not in mdl_<db>_sem.yaml (DeepSeek V4.1 grid cache, shared by all
models). Compared with the 25-question list of the earlier run (X-metric-coverage). Metric use =
analyze_metric_coverage.used_metrics (SQL alias or term_mapping), since grid turns do not log the QuerySpec.
Usage: python reanalysis/e2_metric_effect_on_covered_questions.py results/reanalysis-261130-e2
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

import yaml

from grid_data import CELLS, EXP, LABEL, MODELS, RES, effect, fmt, load_model, main_effect_diffs, write

sys.path.insert(0, str(EXP))
from analyze_metric_coverage import metric_cover, norm_sql, used_metrics  # noqa: E402

CACHE = RES / MODELS["ds41"][0] / "cache"
OLD = RES / "ablation-261023-deepseek" / "analysis" / "metric_coverage.json"


def kept_metrics(db: str) -> dict:
    mdl = lambda job: yaml.safe_load((CACHE / f"mdl_{db}_{job}.yaml").read_text()).get("metrics") or {}  # noqa: E731
    base, with_m = mdl("sem"), mdl("sem_metrics")
    return {k: with_m[k] for k in set(with_m) - set(base)}


def main() -> None:
    out_dir = Path(sys.argv[1])
    questions = {q["question_id"]: q for q in json.loads((EXP / "data/eligible_questions.json").read_text())}
    kept = {db: kept_metrics(db) for db in {q["db_id"] for q in questions.values()}}
    cover = {qid: sorted(k for k, m in kept[q["db_id"]].items() if metric_cover(k, m, norm_sql(q["SQL"])))
             for qid, q in questions.items()}
    covered = sorted(q for q, ms in cover.items() if ms)
    old = sorted(int(r["qid"]) for r in json.loads(OLD.read_text())["covered_questions"]) if OLD.exists() else None
    groups = {"covered": covered, "uncovered": sorted(set(questions) - set(covered))}

    res: dict = {"rule": __doc__.split("\n\n")[0], "n_covered": len(covered), "covered_ids": covered,
                 "old_25_ids": old, "only_new": sorted(set(covered) - set(old)) if old else None,
                 "only_old": sorted(set(old) - set(covered)) if old else None,
                 "covering_metrics": {q: cover[q] for q in covered}, "models": {}}
    md = ["# E2. Metric (m) effect on metric-covered questions", "",
          f"Covered questions: {len(covered)}" + (f" (old list: {len(old)}; only new {res['only_new']}, only old {res['only_old']})."
                                              if old else " (old list not available here)."),
          "", "| model | arm | covered (n) m effect pp [CI] | uncovered (n) m effect pp [CI] |", "|---|---|---|---|"]
    m_cells = [c for c in CELLS if "m" in c.split("+")]
    names_by_db = {db: set(ms) for db, ms in kept.items()}
    for m in MODELS:
        g = load_model(m)
        r = {arm: {name: effect(main_effect_diffs(g, arm, "m", qs)) for name, qs in groups.items()}
             for arm in ("raw", "layer")}
        cov = groups["covered"]
        inter = [lay - raw for raw, lay in zip(main_effect_diffs(g, "raw", "m", cov), main_effect_diffs(g, "layer", "m", cov))]
        r["interaction_covered"] = effect(inter)
        use = {}
        for name, qs in groups.items():
            turns = [g[c]["layer_rows"][i][q] for c in m_cells for i in (0, 1) for q in qs]
            hits = sum(bool(used_metrics(t, names_by_db[t["db_id"]])) for t in turns)
            own = sum(bool(set(used_metrics(t, names_by_db[t["db_id"]])) & set(cover[t["question_id"]])) for t in turns)
            use[name] = {"turns": len(turns), "used_kept_metric": hits, "pct": 100 * hits / len(turns),
                         "used_covering_metric": own, "pct_covering": 100 * own / len(turns)}
        r["metric_use_layer_m_cells"] = use
        res["models"][m] = r
        for arm in ("raw", "layer"):
            md.append(f"| {LABEL[m]} | {arm} | ({len(cov)}) {fmt(r[arm]['covered'])} | "
                      f"({len(groups['uncovered'])}) {fmt(r[arm]['uncovered'])} |")
        md.append(f"| {LABEL[m]} | interaction (layer − raw), covered | {fmt(r['interaction_covered'])} | |")
    md += ["", "## Metric use in layer cells with m (both runs)", "",
           "| model | covered: % using any kept metric | covered: % using its covering metric | uncovered: % any kept |",
           "|---|---|---|---|"]
    md += [f"| {LABEL[m]} | {r['metric_use_layer_m_cells']['covered']['pct']:.1f} "
           f"({r['metric_use_layer_m_cells']['covered']['used_kept_metric']}/{r['metric_use_layer_m_cells']['covered']['turns']}) | "
           f"{r['metric_use_layer_m_cells']['covered']['pct_covering']:.1f} | "
           f"{r['metric_use_layer_m_cells']['uncovered']['pct']:.1f} |" for m, r in res["models"].items()]
    md += ["", f"n = {len(covered)}: CIs are wide; reported as measured."]
    write(out_dir, "E2-metric-covered.md", "\n".join(md) + "\n")
    write(out_dir, "E2-covered-question-ids.txt", "\n".join(map(str, covered)) + "\n")
    write(out_dir, "E2.json", json.dumps(res, indent=1))
    print("\n".join(md))


if __name__ == "__main__":
    main()
