"""Further analyses of the stored turns and grades. No model is called. All were added after the results were seen, except
the interaction with formulas shown and the wrong-answer rates, which were planned for the values outcome before the pilot.

  python3 submit_judging/analyse_added.py [--check]

Writes added_results.json; check_paper_numbers.py compares the paper with it. Two outcomes are used throughout:

  values   the submitted values match the reference (fixed before the runs; "machine" in results.json)
  answer   a reader gets the right answer, by both blind judges (added later; "both" in results.json)

1. All contrasts on subsets of the questions: reference join accepted or refused by the layer, a definition applies or
   none does (definition_questions.py), reference doubted by no judge, and the older sensitivity subsets.
2. Interactions: what the definitions add inside the layer minus what they add to the SQL agent. Also the mean of the
   two models, and the first model's contrast minus the second's.
3. Accuracy per arm on each subset.
4. Wrong answers per arm: submitted, not declined, and not right.
5. Steps and tokens per arm, failed queries, and turns that used a definition by its name.
"""
import argparse
import json
import sys
from pathlib import Path
from typing import Any

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent)]

import analyse_judged as judged  # noqa: E402
from analyse_submit_grid import holm, mcnemar_exact  # noqa: E402
from definition_questions import definition_questions  # noqa: E402

TARGET = HERE / "added_results.json"
OUTCOMES = {"values": "machine", "answer": "both"}
# (a - b) - (c - d)
INTERACTIONS = (("sem_full_shown", "sem", "raw_full", "raw"), ("sem_full", "sem", "raw_full", "raw"))
USE = ("steps", "prompt_tokens", "completion_tokens")


def analyse() -> dict[str, Any]:
    data = judged.read_scores()
    score, cells, models, questions, db = (data[k] for k in ("score", "cells", "models", "questions", "db"))
    refused = set(json.loads((HERE.parent / "answer_scoring/question_flags.json").read_text())["joins_refused"])
    defined = definition_questions()
    subsets = {
        "all": questions,
        "join accepted": [q for q in questions if q not in refused],
        "join refused": [q for q in questions if q in refused],
        "definition applies": [q for q in questions if q in defined],
        "no definition applies": [q for q in questions if q not in defined],
        "reference not doubted": [q for q in questions if q in data["judged"] and not any(data["doubt"][q].values())],
        "judged only": [q for q in questions if q in data["judged"]],
        "without the wrong definitions": [q for q in questions if q not in judged.WRONG_DEFINITION],
        "every turn submitted": [q for q in questions if all(score[(m, a, q)]["submitted"] for m in models for a in judged.ARMS)]}

    def right(model: str, arm: str, outcome: str, keep: list[int]) -> np.ndarray:
        return np.array([float(score[(model, arm, q)][OUTCOMES[outcome]]) for q in keep])

    def wrong(model: str, arm: str, outcome: str, keep: list[int]) -> np.ndarray:
        answered = np.array([cells[(model, arm)][q]["outcome"] in ("correct", "wrong") for q in keep], dtype=float)
        return answered * (1 - right(model, arm, outcome, keep))

    def contrast(measure: Any, a: str, b: str, outcome: str, keep: list[int]) -> list[dict[str, Any]]:
        rows = []
        for m in models:
            d = measure(m, a, outcome, keep) - measure(m, b, outcome, keep)
            more, fewer = int((d > 0).sum()), int((d < 0).sum())
            rows.append({"a": a, "b": b, "outcome": outcome, "model": m, **judged.points(d, [db[q] for q in keep]),
                         "more": more, "fewer": fewer, "p": mcnemar_exact(more, fewer)})
        for r, p in zip(rows, holm([r["p"] for r in rows])):
            r["p_holm"] = p
        return rows

    def interaction(arms: tuple[str, ...], outcome: str, keep: list[int]) -> list[dict[str, Any]]:
        dbs = [db[q] for q in keep]
        return [{"arms": list(arms), "outcome": outcome, "model": m, **judged.points(
            sum(s * right(m, a, outcome, keep) for s, a in zip((1, -1, -1, 1), arms)), dbs)} for m in models]

    def models_combined(signs: tuple[float, float]) -> list[dict[str, Any]]:
        dbs = [db[q] for q in questions]
        return [{"a": a, "b": b, "outcome": o, **judged.points(sum(
            s * (right(m, a, o, questions) - right(m, b, o, questions)) for s, m in zip(signs, models)), dbs)}
            for a, b in pairs for o in OUTCOMES]

    pairs = (*judged.MAIN, *judged.SECONDARY)
    return {
        "questions": {name: len(keep) for name, keep in subsets.items()},
        "databases": {name: len({db[q] for q in keep}) for name, keep in subsets.items()},
        "contrasts": {name: [r for a, b in pairs for o in OUTCOMES for r in contrast(right, a, b, o, keep)]
                      for name, keep in subsets.items()},
        "interactions": {name: [r for arms in INTERACTIONS for o in OUTCOMES for r in interaction(arms, o, keep)]
                         for name, keep in subsets.items()},
        "mean_of_models": models_combined((0.5, 0.5)),
        "first_minus_second_model": models_combined((1, -1)),
        "accuracy": {name: {m: {a: {o: 100 * float(right(m, a, o, keep).mean()) for o in OUTCOMES} for a in judged.ARMS}
                            for m in models} for name, keep in subsets.items()},
        "wrong": {m: {a: {o: {"count": int(wrong(m, a, o, questions).sum()), "percent": 100 * float(wrong(m, a, o, questions).mean())}
                          for o in OUTCOMES} for a in judged.ARMS} for m in models},
        "wrong_contrasts": [r for a, b in pairs for o in OUTCOMES for r in contrast(wrong, a, b, o, questions)],
        "use": {m: {a: {k: {"median": float(np.median(x)), "mean": float(np.mean(x))} for k in USE
                        if (x := [t[k] for t in cells[(m, a)].values()])} for a in judged.ARMS} for m in models},
        "queries": {m: {a: {"sent": sum(t["queries"] for t in cells[(m, a)].values()),
                            "failed": sum(sum(t["errors"].values()) for t in cells[(m, a)].values()),
                            "turns_using_a_definition": sum(t["queries_with_definition"] > 0 for t in cells[(m, a)].values())}
                        for a in judged.ARMS} for m in models}}


def report(res: dict[str, Any]) -> str:
    def ci(r: dict[str, Any]) -> str:
        q, d = r["ci_questions"], r["ci_databases"]
        return f"{r['points']:+5.1f}  questions [{q[0]:+.1f}, {q[1]:+.1f}]  databases [{d[0]:+.1f}, {d[1]:+.1f}]"

    def test(r: dict[str, Any]) -> str:
        return (f"  {r['a'] + ' - ' + r['b']:26} {r['outcome']:7} {r['model']:20} {ci(r)}  +{r['more']} -{r['fewer']}"
                f"  p={r['p']:.4f} Holm {r['p_holm']:.4f}")

    out = []
    for name, n in res["questions"].items():
        out += ["", f"{name.upper()}: {n} questions, {res['databases'][name]} databases", *map(test, res["contrasts"][name])]
        out += [f"  ({r['arms'][0]} - {r['arms'][1]}) - ({r['arms'][2]} - {r['arms'][3]}) {r['outcome']:7} {r['model']:20} {ci(r)}"
                for r in res["interactions"][name]]
        out += [f"  accuracy {m:20} {a:15} values {v['values']:.1f}  answer {v['answer']:.1f}"
                for m, arms in res["accuracy"][name].items() for a, v in arms.items()]
    for title, key in (("MEAN OF THE TWO MODELS", "mean_of_models"), ("FIRST MODEL MINUS SECOND", "first_minus_second_model")):
        out += ["", title, *(f"  {r['a'] + ' - ' + r['b']:26} {r['outcome']:7} {ci(r)}" for r in res[key])]
    out += ["", "WRONG ANSWERS (not declined, not missing)"]
    out += [f"  {m:20} {a:15}" + "  ".join(f"{o} {x['count']} ({x['percent']:.1f}%)" for o, x in v.items())
            for m, arms in res["wrong"].items() for a, v in arms.items()]
    out += [*map(test, res["wrong_contrasts"]), "", "USE, median / mean"]
    out += [f"  {m:20} {a:15}" + "  ".join(f"{k} {x['median']:,.0f} / {x['mean']:,.1f}" for k, x in v.items())
            for m, arms in res["use"].items() for a, v in arms.items()]
    out += ["", "QUERIES", *(f"  {m:20} {a:15} {v['failed']} of {v['sent']} failed, a definition used in {v['turns_using_a_definition']} turns"
                             for m, arms in res["queries"].items() for a, v in arms.items())]
    return "\n".join(out)


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--check", action="store_true", help="compare with added_results.json instead of writing it")
    args = ap.parse_args()
    res = judged.rounded(analyse())
    if args.check:
        if json.loads(TARGET.read_text()) != json.loads(json.dumps(res)):
            sys.exit(f"{TARGET.name} differs from a fresh computation")
        print(f"{TARGET.name} is up to date")
        return
    TARGET.write_text(json.dumps(res, indent=1) + "\n")
    print(report(res))


if __name__ == "__main__":
    main()
