"""Accuracy and contrasts of the submit-step grid by machine score and by blind judges. No model is called.

  python3 submit_judging/analyse_judged.py [--check]

Writes results.json, which the paper's tables and figure are checked against. With --check it writes nothing and
fails if the committed file differs from a fresh computation.

Views: machine = the registered score of the submitted rows; opus, astra = one judge; both = both judges say right.
A turn without a submission is wrong in every view. Questions with a long reference keep the machine score.
"""
import argparse
import json
import sys
from pathlib import Path
from typing import Any

import numpy as np

HERE = Path(__file__).resolve().parent
EXPERIMENTS = HERE.parent
sys.path[:0] = [str(EXPERIMENTS), str(EXPERIMENTS / "answer_scoring")]

import run_submit_grid as grid  # noqa: E402
from analyse_submit_grid import holm, interval, mcnemar_exact  # noqa: E402
from analyse_submit_outcomes import MAIN, load  # noqa: E402

RUN = "grid-261225"
ARMS = (*grid.ARMS, *grid.EXTRA_ARMS)
JUDGES = ("opus", "astra")
VIEWS = ("machine", "both", *JUDGES)
SECONDARY = (("sem_full", "sem"), ("sem_full_shown", "sem_full"), ("sem_full_shown", "raw_full"), ("sem_full_shown", "raw"))
# the reference SQL of these questions uses a value that a supplied definition gets wrong; listed before the pilot
WRONG_DEFINITION = {405, 422, 563, 765, 1267, 1275, 1350, 1409}


def read_grades() -> tuple[dict, dict]:
    """(judge, question, letter) -> said right, and question -> judge -> doubts the reference."""
    right: dict[tuple, bool] = {}
    doubt: dict[int, dict[str, bool]] = {}
    for judge in JUDGES:
        for file in sorted((HERE / "judged" / judge).glob("*.jsonl")):
            for line in file.read_text().splitlines():
                line = line.strip().strip("`")
                if line.startswith("{"):
                    r = json.loads(line)
                    doubt.setdefault(r["q"], {})[judge] = bool(r["gold_doubt"])
                    right.update({(judge, r["q"], x): v.strip().lower() == "right" for x, v in r["grades"].items()})
    return right, doubt


def points(diff: np.ndarray, dbs: list[str]) -> dict[str, Any]:
    q, d = interval(diff), interval(diff, dbs)
    return {"n": len(diff), "points": 100 * float(diff.mean()), "ci_questions": [100 * x for x in q],
            "ci_databases": [100 * x for x in d]}


def read_scores() -> dict[str, Any]:
    """Every turn under every view, with the turns, letters, doubts and databases that the analyses need."""
    grid.load_settings()
    from grounded_bench.results_store import ResultsStore
    cells = load(ResultsStore(grid.STORE), RUN, set())
    right, doubt = read_grades()
    letters = {(int(k.split("-")[0]), m, arm): k.split("-")[1]
               for k, (m, arm) in json.loads((HERE / "packets/key.json").read_text()).items()}
    judged = {q for q, _, _ in letters}
    missing = [(j, *k) for k, x in letters.items() for j in JUDGES if (j, k[0], x) not in right]
    if missing:
        sys.exit(f"{len(missing)} answers have no grade, e.g. {missing[:3]}")

    score: dict[tuple, dict[str, Any]] = {}
    for (model, arm), turns in cells.items():
        for q, t in turns.items():
            x = letters.get((q, model, arm))
            by = {j: (x is not None and right[(j, q, x)]) if q in judged else t["correct"] for j in JUDGES}
            score[(model, arm, q)] = {**by, "both": all(by.values()), "machine": t["correct"],
                                      "submitted": t["outcome"] != "not_submitted"}
    models, questions = sorted({m for m, _ in cells}), sorted({q for _, _, q in score})
    return {"cells": cells, "score": score, "models": models, "questions": questions, "judged": judged,
            "letters": letters, "right": right, "doubt": doubt,
            "db": {q: cells[(models[0], ARMS[0])][q]["db"] for q in questions}}


def analyse() -> dict[str, Any]:
    data = read_scores()
    cells, score, models, questions, judged, letters, right, doubt, db = (
        data[k] for k in ("cells", "score", "models", "questions", "judged", "letters", "right", "doubt", "db"))

    def column(model: str, arm: str, view: str, keep: list[int]) -> np.ndarray:
        return np.array([float(score[(model, arm, q)][view]) for q in keep])

    def contrast(a: str, b: str, view: str, keep: list[int]) -> list[dict[str, Any]]:
        rows = []
        for m in models:
            d = column(m, a, view, keep) - column(m, b, view, keep)
            more, fewer = int((d > 0).sum()), int((d < 0).sum())
            rows.append({"a": a, "b": b, "view": view, "model": m, **points(d, [db[q] for q in keep]),
                         "more": more, "fewer": fewer, "p": mcnemar_exact(more, fewer)})
        for r, p in zip(rows, holm([r["p"] for r in rows])):
            r["p_holm"] = p
        return rows

    pairs = (*MAIN, *SECONDARY)
    refused = set(json.loads((EXPERIMENTS / "answer_scoring/question_flags.json").read_text())["joins_refused"])
    subsets = {
        "without the wrong definitions": [q for q in questions if q not in WRONG_DEFINITION],
        "reference doubted by neither judge": [q for q in questions if q in judged and not any(doubt[q].values())],
        "judged questions only": [q for q in questions if q in judged],
        "every arm and model submitted": [q for q in questions if all(score[(m, a, q)]["submitted"] for m in models for a in ARMS)],
        "reference needs a join the layer refuses": [q for q in questions if q in refused],
        "other joins": [q for q in questions if q not in refused]}
    said = np.array([[right[(j, k[0], x)] for k, x in letters.items()] for j in JUDGES])
    observed = float((said[0] == said[1]).mean())
    p0, p1 = said[0].mean(), said[1].mean()
    chance = float(p0 * p1 + (1 - p0) * (1 - p1))
    dbs = [db[q] for q in questions]

    def pooled(a: str, b: str) -> np.ndarray:
        return np.mean([column(m, a, "both", questions) - column(m, b, "both", questions) for m in models], axis=0)

    def per_model(a: str, b: str, view: str) -> list[np.ndarray]:
        return [column(m, a, view, questions) - column(m, b, view, questions) for m in models]

    return {
        "run": RUN, "questions": len(questions), "judged_questions": len(judged), "judged_answers": len(letters),
        "agreement": {"percent": 100 * observed, "kappa": (observed - chance) / (1 - chance)},
        "reference_doubted": {"both": sum(all(v.values()) for v in doubt.values()),
                              "any": sum(any(v.values()) for v in doubt.values())},
        "accuracy": {m: {a: {v: 100 * float(column(m, a, v, questions).mean()) for v in VIEWS} for a in ARMS} for m in models},
        "outcomes": {m: {a: {o: sum(t["outcome"] == o for t in cells[(m, a)].values())
                             for o in ("correct", "wrong", "declined", "not_submitted")} for a in ARMS} for m in models},
        "scoring_error": {m: {a: (lambda s: {
            "machine_wrong": sum(x["submitted"] and not x["machine"] for x in s),
            "of_these_judged_right": sum(x["both"] and not x["machine"] for x in s),
            "machine_right": sum(x["machine"] for x in s),
            "of_these_judged_wrong": sum(x["machine"] and not x["both"] for x in s)})(
                [score[(m, a, q)] for q in questions if q in judged]) for a in ARMS} for m in models},
        "contrasts": [r for a, b in pairs for v in VIEWS for r in contrast(a, b, v, questions)],
        "sensitivity": {name: [r for a, b in pairs for r in contrast(a, b, "both", keep)] for name, keep in subsets.items()},
        "mean_of_models": [{"a": a, "b": b, **points(pooled(a, b), dbs)} for a, b in pairs],
        "interaction": [{"a": a, "b": b, "first": models[0], "second": models[1],
                         **points(np.subtract(*per_model(a, b, "both")), dbs)} for a, b in pairs],
        # how far judging moves a contrast: the difference between the arms in answers only the judges accept
        "judged_minus_machine": [{"a": a, "b": b, "model": m, **points(j - k, dbs)} for a, b in pairs
                                 for m, j, k in zip(models, per_model(a, b, "both"), per_model(a, b, "machine"))]}


def report(res: dict[str, Any]) -> str:
    def ci(r: dict[str, Any]) -> str:
        q, d = r["ci_questions"], r["ci_databases"]
        return f"{r['points']:+5.1f}  questions [{q[0]:+.1f}, {q[1]:+.1f}]  databases [{d[0]:+.1f}, {d[1]:+.1f}]"

    def test(r: dict[str, Any]) -> str:
        return f"  {r['a']} - {r['b']}, {r['model']:20} n={r['n']} {ci(r)}  +{r['more']} -{r['fewer']}  p={r['p']:.4f} Holm {r['p_holm']:.4f}"

    out = [f"run {res['run']}: {res['questions']} questions, {res['judged_questions']} judged, {res['judged_answers']} answers",
           f"judges agree on {res['agreement']['percent']:.1f}%, kappa {res['agreement']['kappa']:.3f}",
           f"reference doubted by both judges: {res['reference_doubted']['both']}, by at least one: {res['reference_doubted']['any']}",
           "", "ACCURACY, %"]
    for m, arms in res["accuracy"].items():
        out += [f"  {m:20} {a:15}" + "  ".join(f"{v} {x:.1f}" for v, x in views.items()) for a, views in arms.items()]
    out += ["", "SCORING ERROR, judged questions: judged right among machine-wrong, judged wrong among machine-right"]
    for m, arms in res["scoring_error"].items():
        out += [f"  {m:20} {a:15}{e['of_these_judged_right']}/{e['machine_wrong']}   {e['of_these_judged_wrong']}/{e['machine_right']}"
                for a, e in arms.items()]
    for v in VIEWS:
        out += ["", f"CONTRASTS, {v}", *(test(r) for r in res["contrasts"] if r["view"] == v)]
    for name, rows in res["sensitivity"].items():
        out += ["", f"BOTH JUDGES, {name}", *map(test, rows)]
    for title, key in (("MEAN OF THE TWO MODELS, both judges (exploratory)", "mean_of_models"),
                       ("FIRST MODEL MINUS SECOND, both judges", "interaction"),
                       ("JUDGED MINUS MACHINE CONTRAST", "judged_minus_machine")):
        out += ["", title, *(f"  {r['a']} - {r['b']}, {r.get('model', '')} {ci(r)}" for r in res[key])]
    return "\n".join(out)


def rounded(value: Any) -> Any:
    if isinstance(value, dict):
        return {k: rounded(v) for k, v in value.items()}
    if isinstance(value, list):
        return [rounded(v) for v in value]
    return round(value, 6) if isinstance(value, float) else value


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--check", action="store_true", help="compare with results.json instead of writing it")
    args = ap.parse_args()
    res, target = rounded(analyse()), HERE / "results.json"
    if args.check:
        if json.loads(target.read_text()) != json.loads(json.dumps(res)):
            sys.exit("results.json differs from a fresh computation")
        print("results.json is up to date")
        return
    target.write_text(json.dumps(res, indent=1) + "\n")
    print(report(res))


if __name__ == "__main__":
    main()
