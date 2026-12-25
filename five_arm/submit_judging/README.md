# Blind judging of the submit-step grid

Two LLM judges, Claude Opus 5.6 and GPT-6.3 Astra, graded every submitted answer of `results-store/grid-261225` on the
177 questions whose reference has at most 20 rows: 1,721 answers. Judging was added after the results of the first
four arms were seen. `rubric.md` was fixed before the fifth arm was read.

The paper reports two outcomes:

- **value accuracy**: the submitted values match the reference. Fixed before the runs, except that a turn whose last
  submission was refused for giving both rows and a query number is scored by its rows. That rule was added after the
  pilot and applies to 2 turns. In `results.json` this outcome is called `machine`, in `added_results.json` `values`.
- **answer accuracy**: a reader of the text and the values gets the reference result, by both judges. Added later. It is
  called `both` in `results.json` and `answer` in `added_results.json`.

| Path | Content |
|---|---|
| `rubric.md` | The instruction, at the top of every packet |
| `packets/packet-NN.md` | What a judge saw: question, hint, reference SQL and result, then shuffled answers without arm or model |
| `packets/key.json` | question-letter to model and arm; not shown to the judges |
| `judged/<judge>/NN.jsonl` | The grades as returned, one line per question |
| `make_packets.py` | Rebuilds the packets; the seed makes the files identical |
| `analyse_judged.py` | Accuracy, contrasts, agreement, scoring error, sensitivity checks; writes `results.json` |
| `results.json` | Its output, used by the main tables and the figure |
| `analyse_added.py`, `added_results.json` | Analyses added after the results were seen: question subsets, interactions, wrong answers by answer accuracy, tokens. Two parts were planned for value accuracy before the pilot: the interaction with formulas shown (exploratory) and the wrong-answer rates |
| `human_sample/` | A blind sheet of 100 answers for two human graders; not graded yet |

Run from `five_arm/`. No model is called and no database is needed:

```sh
python3 submit_judging/make_packets.py --out /tmp/packets   # then: diff -r /tmp/packets submit_judging/packets
python3 submit_judging/analyse_judged.py --check            # without --check it rewrites results.json and prints a report
python3 submit_judging/analyse_added.py --check             # likewise, with added_results.json
```

An answer counts as right only if both judges say so. A turn without a submission is wrong. The 16 questions with a
longer reference keep the machine score.

## Questions that a definition applies to

`../definition_questions.py` states the rule and writes `../definition_questions.json`. It reads the reference SQL and the
definitions' formulas, never an answer or a score, and was committed before any contrast on these questions was computed.
One coding error was then fixed, also before any contrast: letter case in long text values was not ignored, as the rule
says it is, which added question 765. Nothing has changed since. A definition applies to 143 of the 193 questions.

Checked by hand on 20 random questions (`definition_questions.py --check --sample 20`):

- All 20 questions are on the right side: 18 with a definition, 2 without.
- Two errors in the list of definitions: `drivers.full_name` is listed for question 928, which asks for the reference
  name, and is missing for 933, which filters on a first name and a surname.
- "Applies" is weaker than "is needed". In 4 of the 18 (92, 340, 862, 1251) the definition gives a code, condition, or
  threshold that the question does not state. In the other 14 it mostly restates a name or a superlative of the question.

Reading the 50 questions without a definition shows a second kind of error. For 12 of them (36, 347, 422, 563, 573, 685,
694, 846, 902, 950, 1029, 1350) a definition was written for the question's hint, but the reference does not use its
formula: it filters another table, writes another value, or takes more than one row.

## Human sample

`human_sample/sheet.csv` has 100 of the 1,721 judged answers. In each of the ten model and arm cells, a fixed seed picks 5
of the answers whose two outcomes differ (values wrong, answer judged right) and 5 of the others. So 50 answers have
differing outcomes and 50 do not, and all arms and both models are represented equally. The strata are sampled at different
rates; `key.csv` will hold their sizes, so weight by `stratum_size / 5` before estimating a rate for all answers.
The sheet names no arm, model, score, or label, but an answer's wording can hint at its arm, as it could for the judges.
`huong-dan.md` holds the instructions for the graders, in Vietnamese.

`key.csv`, which gives the arm, model and grades of each row, is not here yet. It is added when the grading is finished.
Until then a grader should open only `sheet.csv` and `huong-dan.md`: the packets' `key.json` and `make_sample.py` without
`--check` also reveal the arms. `make_sample.py --check` rebuilds the sheet and compares it.
