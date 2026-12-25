"""Blind judging packets from the results store. No model is called.

  python3 submit_judging/make_packets.py [--out DIR] [--packets 12]

Each packet holds the rubric and then questions with up to ten shuffled, unlabelled answers. key.json maps a
question and letter back to its model and arm; the judges never see it. The order is fixed by a seed, so a rerun
writes the same files.
"""
import argparse
import json
import random
import string
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
EXPERIMENTS = HERE.parent
sys.path[:0] = [str(EXPERIMENTS)]

RUN, SEED = "grid-261225", 20261225
LONGEST_REFERENCE = 20  # questions with more reference rows keep their machine score
ROWS_SHOWN = 25


def shown(rows: list[tuple]) -> str:
    text = [["" if v is None else str(v[1]) if isinstance(v, tuple) else str(v) for v in r] for r in rows]
    cut = " ... (list cut here for you; the assistant submitted all rows)" if len(text) > ROWS_SHOWN else ""
    return f"{len(text)} row(s): " + json.dumps(text[:ROWS_SHOWN], ensure_ascii=False) + cut


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--out", type=Path, default=HERE / "packets")
    ap.add_argument("--packets", type=int, default=12)
    args = ap.parse_args()
    import run_submit_grid as grid
    grid.load_settings()
    from analyse_submit_outcomes import rows_of_rejected_submission
    from grounded_bench.results_store import ResultsStore
    store = ResultsStore(grid.STORE)
    questions = {q["question_id"]: q for q in json.loads((EXPERIMENTS / "data/eligible_questions.json").read_text())}
    turns: dict[int, list[dict]] = {}
    for t in store.turns(RUN):
        turns.setdefault(t["question_id"], []).append(t)
    rng, key, items = random.Random(SEED), {}, []
    for q in sorted(turns):
        if turns[q][0]["gold"]["row_count"] > LONGEST_REFERENCE:
            continue
        shuffled, body = sorted(turns[q], key=lambda t: (t["model"], t["arm"])), []
        rng.shuffle(shuffled)
        for t in shuffled:
            submission = t["submission"] or rows_of_rejected_submission(t)
            if submission is None:
                continue
            letter = string.ascii_uppercase[len(body)]
            key[f"{q}-{letter}"] = [t["model"], t["arm"]]
            if submission["cannot_answer"]:
                values = "none (the assistant says it cannot answer)"
            elif submission["use_query"] is not None:
                values = shown(store.load_rows(next(x for x in t["queries"] if x["n"] == submission["use_query"])["rows"]))
            else:
                values = shown(store.load_rows(submission["rows"]))
            body.append(f"[{letter}] text: {submission['answer'].strip()}\n    submitted values: {values}")
        reference = shown(store.load_rows(shuffled[0]["gold"]["rows"]))
        items.append(f"## Question {q}\nQuestion: {questions[q]['question']}\nHint: {questions[q]['evidence']}\n"
                     f"Reference SQL: {questions[q]['SQL']}\nReference result: {reference}\n\n" + "\n".join(body) + "\n")
    rng.shuffle(items)
    rubric = (HERE / "rubric.md").read_text()
    args.out.mkdir(parents=True, exist_ok=True)
    for i in range(args.packets):
        (args.out / f"packet-{i:02}.md").write_text(rubric + "\n---\n\n" + "\n".join(items[i::args.packets]))
    (args.out / "key.json").write_text(json.dumps(key, indent=0))
    print(f"{len(items)} questions, {len(key)} answers, {args.packets} packets in {args.out}")


if __name__ == "__main__":
    main()
