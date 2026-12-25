# Last-query versus answer scoring

Re-scores the logged grid turns by the agent's written answer. No model is called.

| File | What it does |
|---|---|
| `build_turn_table.py` | Reads the turn logs, re-runs logged final queries on the benchmark PostgreSQL, writes `turn_flags.jsonl.gz` (one row per turn, no answer text) |
| `turn_flags.jsonl.gz` | Its output. The scripts below need only this file and numpy |
| `text_rule.py` | The text rule: does an answer contain the gold value |
| `gap_table.py` | Main table: gap under both rules, bounds, intervals, splits by refused joins and wrong gold, strict EX |
| `mechanisms.py` | Why right answers fail relaxed EX; accuracy by number of queries; error of the tightening rule |
| `other_effects.py` | Cost of unanswered turns; content main effects under both rules |
| `judge/graded_answers.jsonl` | 1,410 answers with both judges' labels: C right, W wrong, U undecidable. `judge/prompt.txt` is the instruction |
| `score_judges.py` | Judge agreement, errors of the text rule and the corrected drop, gaps from judged answers |
| `second_reading.py` | Second blind reading of 200 of those answers by two Claude Opus 5.6 readers: agreement, corrected drop with their grades. Data in `judge/second_reading.jsonl`, instruction in `judge/second_reading_prompt.txt` |
| `chance_matches.py` | How often an answer contains another question's gold value; needs the turn logs and PostgreSQL |
| `question_flags.json` | Questions whose joins the layer refuses, whose gold query looks wrong, or which the Arcwise-Plat release corrects |

```sh
python3 gap_table.py; python3 mechanisms.py; python3 other_effects.py; python3 score_judges.py; python3 second_reading.py
```

Fields in `turn_flags.jsonl.gz`: `relaxed` and `strict` score the last successful query; `in_text` says whether the logged
answer (its last 600 characters) contains a one-value gold result; `cut` marks answers of 600 logged characters or more;
`in_last_result` says whether the final query's first 50 rows hold the gold value, only for turns relaxed EX rejects.
