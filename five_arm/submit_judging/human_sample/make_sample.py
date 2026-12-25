"""A blind sheet of 100 answers for two human graders, and its key. No model is called.

  python3 submit_judging/human_sample/make_sample.py [--check]

Population: the submitted answers that the LLM judges graded. In each of the ten model and arm cells the seed picks
5 answers whose two outcomes differ (values wrong, answer judged right) and 5 whose outcomes agree: 50 and 50 answers.
The cells are sampled at different rates, so key.csv holds the size of each stratum for weighting.

sheet.csv has no arm, model, machine score or judge label. The graders must not open key.csv.
key.csv is left out of the repository until the grading is finished. Without --check this script writes it.
"""
import argparse
import csv
import io
import json
import random
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parent), str(HERE.parents[1])]

import analyse_judged as judged  # noqa: E402
from analyse_submit_outcomes import rows_of_rejected_submission  # noqa: E402
from make_packets import shown  # noqa: E402

SEED, PER_STRATUM = 20261226, 5
SHEET = ("id", "question", "hint", "reference_sql", "reference_result", "answer_text", "submitted_values", "grade")
KEY = ("id", "question_id", "model", "arm", "values_right", "answer_right", "opus", "astra", "outcomes_differ", "stratum_size")


def text_of(rows: list[dict], columns: tuple[str, ...]) -> str:
    out = io.StringIO()
    writer = csv.DictWriter(out, columns, lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)
    return "\ufeff" + out.getvalue()  # the mark lets spreadsheet programs read the file as UTF-8


def build() -> dict[str, str]:
    from grounded_bench.results_store import ResultsStore
    data, rng, picked = judged.read_scores(), random.Random(SEED), []
    store = ResultsStore(judged.grid.STORE)
    for model in data["models"]:
        for arm in judged.ARMS:
            cell = sorted(q for q, m, a in data["letters"] if (m, a) == (model, arm))
            for differ in (True, False):
                stratum = [q for q in cell if (s := data["score"][(model, arm, q)]) and (s["machine"] != s["both"]) == differ]
                picked += [(q, model, arm, differ, len(stratum)) for q in rng.sample(stratum, PER_STRATUM)]
    rng.shuffle(picked)
    turns = {(t["question_id"], t["model"], t["arm"]): t for t in store.turns(judged.RUN)}
    questions = {q["question_id"]: q for q in json.loads((judged.EXPERIMENTS / "data/eligible_questions.json").read_text())}
    sheet, key = [], []
    for i, (q, model, arm, differ, size) in enumerate(picked, 1):
        t, s = turns[(q, model, arm)], data["score"][(model, arm, q)]
        submission = t["submission"] or rows_of_rejected_submission(t)
        if submission["cannot_answer"]:
            values = "none (the assistant says it cannot answer)"
        elif submission["use_query"] is not None:
            values = shown(store.load_rows(next(x for x in t["queries"] if x["n"] == submission["use_query"])["rows"]))
        else:
            values = shown(store.load_rows(submission["rows"]))
        sheet.append({"id": i, "question": questions[q]["question"], "hint": questions[q]["evidence"],
                      "reference_sql": questions[q]["SQL"], "reference_result": shown(store.load_rows(t["gold"]["rows"])),
                      "answer_text": submission["answer"].strip(), "submitted_values": values, "grade": ""})
        key.append({"id": i, "question_id": q, "model": model, "arm": arm, "values_right": s["machine"], "answer_right": s["both"],
                    "opus": s["opus"], "astra": s["astra"], "outcomes_differ": differ, "stratum_size": size})
    return {"sheet.csv": text_of(sheet, SHEET), "key.csv": text_of(key, KEY)}


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--check", action="store_true", help="compare with the committed files instead of writing them")
    args = ap.parse_args()
    for name, text in build().items():
        if args.check:
            if name == "key.csv" and not (HERE / name).exists():
                print("key.csv is not here: it is added when the grading is finished")
                continue
            if (HERE / name).read_text() != text:
                sys.exit(f"{name} differs from a fresh sample")
            print(f"{name} is up to date")
        elif name == "sheet.csv" and (HERE / name).exists() and any(
                r["grade"] for r in csv.DictReader(io.StringIO((HERE / name).read_text().lstrip("\ufeff")))):
            sys.exit("sheet.csv holds grades; not overwritten")
        else:
            (HERE / name).write_text(text)


if __name__ == "__main__":
    main()
