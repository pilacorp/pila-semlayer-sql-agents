# Semantic Layer or Written Definitions? A Five-Arm Comparison for Data Agents with Two Non-Frontier Models

Data and analysis code of the paper. The paper's experiment is in `five_arm/`. The rest of the repository is
[earlier work](#earlier-work-the-factorial-grid-scored-by-last-query): a factorial grid whose main score has a known flaw.

## The experiment

Two models, DeepSeek V4.1 Flash and Qwen3.8-flash, answer the same 193 BIRD mini-dev questions in five arms, once per arm: 1,930
turns. All arms share one agent loop, one base prompt and an explicit submission step.

| Paper | Code | Agent writes | Definitions | Formulas |
|---|---|---|---|---|
| SQL | `raw` | SQL | none | – |
| SQL+Text | `raw_full` | SQL | to read | shown |
| Layer | `sem` | typed query | none | – |
| Layer+Hidden | `sem_full` | typed query | run by name | hidden |
| Layer+Shown | `sem_full_shown` | typed query | run by name | shown |

There are two outcomes, and neither is the correct version of the other:

- **Value accuracy**: a program compares the submitted values with the reference. Fixed before the runs, except for one rule that was
  added after the pilot and affects 2 turns.
- **Answer accuracy**: two blind LLM judges, Claude Opus 5.6 and GPT-6.3 Astra, decide whether a person who reads the words and the
  values gets the right answer. **We added this outcome after seeing the results.**

The subsets of questions, the interaction with hidden formulas and most sensitivity checks were also added after the results were seen.

## Files

| Path in `five_arm/` | What |
|---|---|
| `results-store/` | every turn of the smoke, pilot and grid runs with full transcripts, manifests, checksums and the ledger. `blobs/` holds the system prompts, tool schemas, and the schema or layer catalog that each arm saw. See its `README.md` |
| `submit_judging/` | the judges' packets, grades and rubric, the analysis scripts, `results.json` and `added_results.json`. See its `README.md` |
| `submit_judging/human_sample/` | a blind sheet of 100 answers for human graders, not graded yet. Its key is added when the grading is finished |
| `definition_questions.py`, `.json` | the rule for the questions that a supplied definition applies to (143 of 193), and its result |
| `check_definition_literals.py` | finds definitions that test for a value the data does not hold |
| `compare_with_last_query_grid.py` | compares this grid with the earlier one under the earlier scoring rule |
| `analyse_submit_outcomes.py`, `analyse_submit_grid.py` | contrasts, errors, tokens and accuracy per database by value accuracy |
| `check_paper_numbers.py` | prints the rows of the paper's Tables 2 to 7 and its key figures |
| `rescore_store.py`, `grounded_bench/` | the scoring rules and the reader of the store; `rescore_store.py` recomputes every stored score |
| `run_submit_grid.py` | paths and arm names only; the runner itself is not released |
| `data`, `answer_scoring` | symbolic links to the directories of the same name at the top level |

## Recompute

You need macOS or Linux, Python 3.10 or later (checked with 3.13), `numpy` and `sqlglot`. No model, database or compiler is needed.

```sh
python3 -m venv .venv && . .venv/bin/activate && pip install numpy sqlglot
cd five_arm
(cd results-store && for r in *-26*; do (cd "$r" && shasum -a 256 -c SHA256SUMS); done)
python3 rescore_store.py
python3 submit_judging/make_packets.py --out /tmp/packets && diff -r /tmp/packets submit_judging/packets
python3 submit_judging/analyse_judged.py --check
python3 submit_judging/analyse_added.py --check
python3 submit_judging/human_sample/make_sample.py --check
python3 definition_questions.py --check
python3 compare_with_last_query_grid.py
python3 analyse_submit_outcomes.py grid-261225
python3 analyse_submit_grid.py grid-261225
python3 check_paper_numbers.py --print
```

Expected: six `OK` lines from `shasum`, no output from `diff`, and from the others

```text
0 scores differ from the stored ones
177 questions, 1721 answers, 12 packets in /tmp/packets
results.json is up to date
added_results.json is up to date
sheet.csv is up to date
key.csv is not here: it is added when the grading is finished
143 of 193 questions have a definition that applies
```

The last four commands print reports. `check_paper_numbers.py --print` gives table rows in LaTeX, under the labels `tab:main` (Table 2),
`tab:subsets` (3), `tab:perarm` (4), `tab:errors` (5), `tab:databases` (6) and `tab:use` (7).
`analyse_judged.py` and `analyse_added.py` without `--check` print their full reports and rewrite their JSON files.

One check needs BIRD mini-dev in PostgreSQL, with one database per BIRD database, and `pip install 'psycopg[binary]'`:

```sh
PGHOST=... PGUSER=... PGPASSWORD=... python3 check_definition_literals.py
# 194 definitions: 10 hold a value absent from the data, 1 could not be checked
```

## Limits

- Both judges are LLMs. No human has graded the answers yet.
- There is one run per model, arm and question, so run-to-run variation is part of the noise. "No difference detected" does not mean that
  two arms are equally accurate; we made no test of equivalence.
- The layer's compiler, the agent loop and the runner are not released. The stored turns can be reanalysed, but the layer arms cannot be rerun from here.
- The layer is generated from metadata, not curated, and refuses the reference join on 39 of the 193 questions.
- The definitions were distilled by an LLM from the evidence sentences of the same questions.

# Earlier work: the factorial grid, scored by last query

Everything below is about the earlier grid: four models, no submission step, eight combinations of definitions. The paper uses
it only for the comparison in its section on our earlier last-query evaluation. No model calls are needed to recompute its tables. Its
agent code, system prompts and model credentials are not included.

## Known flaw in the relaxed and strict scores

Both execution scores of the earlier grid look at the **last successful query** of a run, not at what the agent
answered. Raw-SQL agents often give the right answer although their last query returned something else, or returned
the right row among others, and are scored wrong. This happens less often in the layer arm, so these scores overstate the layer
on the filter-passing questions.
Do not cite `correct`, "relaxed" or "strict" accuracy of the earlier grid as evidence that the layer helps.

`answer_scoring/` re-scores the same runs by the written answer. On the 113 one-value questions among the 193
filter-passing ones, the layer-minus-raw gap falls by an estimated 16.1 (DeepSeek), 10.7 (Qwen), 10.8 (Haiku) and 4.6 points (Luna), even if
every cut answer without a visible right value counts for the layer. The layer then trails raw SQL for Luna, and for Haiku once
cut answers whose run never retrieved the right value count as wrong. For DeepSeek and Qwen the logs, which
keep only the last 600 characters of an answer, do not determine the sign.

Also note: in the grid the layer agent's first catalog call showed two tables with descriptions cut at 90 characters,
not the full catalog, and the two arms' prompts differ.

## Contents (earlier grid)

| Path | What |
|---|---|
| `data/expressible_193_question_ids.txt` | the 193 layer-expressible BIRD mini-dev questions (main grid) |
| `data/out_of_language_283_question_ids.txt` | the 283 out-of-language questions (tier 2) |
| `data/eligible_questions.json`, `data/coverage_questions.json` | the same questions with BIRD's text, evidence, gold SQL (PostgreSQL) and gold result (row count in `eligible_questions.json`, the rows themselves in `coverage_questions.json`) |
| `grounded_bench/expressible_question_filter.py` | the rule that splits BIRD questions into the two tiers (sqlglot) |
| `results/ablation-261103-grid-ds41/cache/` | the semantic layers used by every model: `mdl_<db>_<cell>.yaml` (8 content cells) and the distilled metrics/concepts `evidence_objects_<db>.json` |
| `results/ablation-*/<cell>/turns.jsonl` | one JSON line per question and run (see "Log format") |
| `results/reanalysis-261130-*/` | outputs of the reanalysis scripts (R0, V, E1, E2, E3, E4, X1) |
| `results/reanalysis-261201-r2/` | round 2, seed 0: strict robustness (M2), strict raw arm of DeepSeek/Qwen from pre-grid runs (M2.5), X1 gap uncertainty (M3), off-topic counts and E4 transitions (M4.1, M3.4), E4 with a same-day control (O2) |
| `results/ablation-261204-grid-ool-ds41/cache/` | tier-2 layers (objects distilled from the tier-2 questions' evidence), same layout; identical for all four models |
| `results/reanalysis-261204-tier2/` | round 3, seed 0: tier-2 grid (`tier2_grid.{json,md}`), tier-2 strict re-execution per turn (`E1-turns.jsonl`), last-query bound, answer-text check (R1; see note below) |
| `results/rederive-261201/` | separate re-derivation (M1, an internal check): `strict-turns.jsonl` = every grid turn's SQL re-executed and scored by a separate scorer; `values-*.json` = numbers recomputed from it and from the logs |
| `answer_scoring/` | re-analysis by written answer: per-turn table, scripts, 1,410 answers graded by two LLM judges (see its `README.md`) |
| `*.py`, `reanalysis/*.py`, `rederive/*.py` | scripts of the earlier last-query analysis, kept for the record |

Grid runs (raw + layer run 1 / layer run 2):

| Model | Run 1 (16 cells) | Layer run 2 (8 cells) |
|---|---|---|
| DeepSeek V4.1 Flash | `ablation-261103-grid-ds41` | `ablation-261108-ds41-layer-rep` |
| Qwen3.8-flash | `ablation-261103-grid-qwen` | `ablation-261108-qwen-layer-rep` |
| Claude Haiku 5.5 | `ablation-261110-grid-haiku` | `ablation-261110-grid-haiku-layer-rep` |
| GPT-6 Luna | `ablation-261109-grid-luna` | `ablation-261109-grid-luna-layer-rep` |

Tier 2 (283 out-of-language questions), 16-cell grid, one run per arm: `ablation-261204-grid-ool-{ds41,qwen,haiku,luna}`;
partial Haiku layer replicate (noise floor only): `ablation-261204-grid-ool-haiku-layer-rep`. Superseded earlier tier-2 pair
(raw `no_semantic` vs layer `semantic_full`): `ablation-261028-coverage-{ds,qwen}`.
Cell directories: raw arm `raw`, `raw_metrics`, `raw_concepts`, `raw_note`, `raw_metric_concept`, `raw_metric_note`,
`raw_concept_note`, `raw_full`; layer arm the same with `sem` (`sem`, `sem_metrics`, `sem_concept`, `sem_note`, ...).
m = metrics, c = concepts, d = BIRD column descriptions ("note").

## Log format (`turns.jsonl`)

`question_id`, `db_id`, `difficulty`, `condition` (cell), `answered` (a successful query backed the answer),
`correct` (relaxed execution match, see below), `n_queries`, `n_errors`, `step_cap`, `seconds`, `llm_calls`
(token counts), `final_sql` (missing for the DeepSeek/Qwen raw arm and Luna raw `raw_note`, which ran before it was
logged), `answer`, layer arm also `error_codes`, `term_mapping`, `catalog_calls`, `self_confidence`.
Removed before release: the product grader's `confidence_items`/`confidence_reasons`; `error` reduced to
`provider_error` / `harness_error`.

## Scoring

- Relaxed (last successful query; see the flaw above): the gold row set equals the row set of some projection of the predicted columns; a prediction
  with more than 8 columns counts as wrong; numbers rounded to 4 decimals, strings stripped
  (`reanalysis/scoring_functions.py`, `rows_match`).
- Strict (BIRD EX, also the last successful query): predicted row set == gold row set (`strict_bird`).
- Per question, layer = mean of its two runs (0, 0.5, 1), raw = one run. Accuracy over all 193 questions; a turn
  without a successful query counts as wrong. Bootstrap: 10,000 resamples, paired by question, 95% percentile;
  the tables use seed 0, the round-1 reanalysis (`reanalysis-261130-*`) seed 20261201, round 2
  (`reanalysis-261201-r2`) and `rederive/` seed 0.

## Recompute the earlier grid

Re-scoring by written answer, from the shipped per-turn table (needs numpy):

```sh
cd answer_scoring && python3 gap_table.py && python3 mechanisms.py && python3 other_effects.py && python3 score_judges.py && python3 second_reading.py
```

The rest of this section recomputes the earlier last-query tables. Python >= 3.9, standard library only (PyYAML for E2 and tier 2, sqlglot for the tier-2 divides split). Bootstrap p-values (Holm) match the shipped
outputs exactly with Python >= 3.12, whose float `sum()` changed; with 3.9-3.11 they differ in the third or fourth
decimal, and effects, CIs and Holm decisions are unchanged. From the artifact root:

```sh
python3 reanalysis/r0_reproduce_table3.py results/check-r0           # Table 3 of an earlier version of the paper (relaxed)
python3 reanalysis/v124_check_paper_numbers.py results/check-v       # per-row CIs, pairwise content cells, answer rates
python3 reanalysis/e1_strict_tables.py results/reanalysis-261130-e1  # strict Table 3 from the shipped re-execution results
python3 reanalysis/e2_metric_effect_on_covered_questions.py results/check-e2   # needs PyYAML
python3 reanalysis/e3_database_dependence.py results/check-e3        # per-DB, leave-one-DB-out, DB-cluster bootstrap
python3 summarize_factorial_grid.py results/ablation-261110-grid-haiku --layer-rep results/ablation-261110-grid-haiku-layer-rep
python3 reanalysis/r2_strict_robustness.py results/check-r2      # M2: strict by seed, DB cluster, LODO, noise, Holm
python3 reanalysis/r2_x1_gap_uncertainty.py results/check-r2     # M3: rescue / harm rates with CIs
python3 rederive/rederive_strict_lodo_cluster.py                 # M1: rewrites results/rederive-261201/values-strict-lodo-cluster.json
mkdir -p results/check-t2 && cp results/reanalysis-261204-tier2/E1-turns.jsonl results/check-t2/
python3 reanalysis/r3_tier2_grid.py report results/check-t2      # tier-2 table, divides split, strict, Holm, both tiers (PyYAML, sqlglot)
python3 reanalysis/r3_last_query_bound.py results/check-t2       # last-query bound
```

Re-executing the logged SQL (the input of E1, M2.5, O2 and of `rederive/`) needs the BIRD mini-dev databases loaded
into PostgreSQL and is not part of this artifact; its per-turn output ships as `results/reanalysis-261130-e1/E1-turns.jsonl`
and `results/rederive-261201/strict-turns.jsonl`. `r2_offtopic_counts_and_e4_transitions.py` and
`rederive/rederive_abstention_x1_e2_e4.py` also read the E4 turn logs (the latter also a pre-grid coverage file), which
this artifact does not ship; their outputs do ship.

## BIRD

Questions and databases come from BIRD mini-dev (Li et al., 2023, arXiv:2305.03111). Download the databases from the
official source, https://bird-bench.github.io/ ; they are not redistributed here as databases. The stored turns of both grids hold
rows that the agents' queries returned, including names, e-mail addresses and posts that are part of BIRD's data. The questions are the 2025-07-04
PostgreSQL release of BIRD mini-dev (huggingface.co/datasets/birdsql/bird_mini_dev, `archive/bird_mini_dev_2025-07-04/`),
released under CC BY-SA 4.0 (dataset card, the license badge of https://github.com/bird-bench/mini_dev and the BIRD
site's note of Apr. 27, 2024). The files in `data/`, and the BIRD question text, SQL, schema text and rows inside the
logs, stored turns, judge packets and human sample, are derived from it and are shared under the same license (CC BY-SA 4.0, https://creativecommons.org/licenses/by-sa/4.0/).

## Notes on tier 2

- `answer` keeps only the last 600 characters of each answer (the run harness truncates it). The answer-text check
  (`answer_text_check.json`, R1) is therefore a measurement only where few answers are cut (`cut_pct_*`): GPT-6 Luna.
  The values for the other models' layer arms are not measurements.
- `r3_answer_text_check.py` and the tier-2 strict re-execution need the BIRD databases and are not shipped; their
  per-turn outputs are. `answer_scoring/build_turn_table.py` and `answer_scoring/chance_matches.py` need the benchmark
  loader and database, so they do not run from this artifact alone; the text rule itself is in `answer_scoring/text_rule.py`. The other
  scripts there need only the files in that directory.

## License

- Code (every `*.py` file, in `five_arm/` and elsewhere): Apache License 2.0, see `LICENSE`.
- Data derived from BIRD mini-dev: CC BY-SA 4.0, as stated in the BIRD section above. In `five_arm/` this covers `results-store/`,
  `submit_judging/packets/`, `submit_judging/human_sample/sheet.csv` and `definition_questions.json`; elsewhere `data/`,
  `answer_scoring/judge/*.jsonl`, and the question text, gold SQL and gold rows inside the logs.
