# Results store: every model turn of the five-arm experiment

| Path | Content |
|---|---|
| `<run>/turns.jsonl.gz` | one line per finished turn |
| `<run>/manifest.json` | per session: commit, configuration, hashes, versions, start and end, counts; checksum of the unpacked turns file |
| `<run>/SHA256SUMS` | checksums of the two files above |
| `blobs/<sha256>.json[.gz]` | system prompts, tool schemas, schema and catalog replies (the layer as the agent saw it), long results, long reference results |
| `turn-ledger.jsonl` | one line per started attempt, all runs |

| Run | Turns | What |
|---|---|---|
| `smoke-261224` | 8 | one question, first try of the harness; not analysed |
| `pilot-261225` | 88 | 11 questions, four arms, two models; copied into the grid |
| `grid-261225` | 1,930 | 193 questions, five arms, two models; the paper's data. 88 of them are the pilot's turns, marked `reused_from` |

No attempt failed for infrastructure reasons. A blob's name is the sha256 of its unpacked content. The commits in the
manifests belong to a repository that is not public.

## A turn

`key`, `model`, `arm`, `question_id`, `replicate`, `hashes`, then:

- `transcript`: every message, tool call and tool result. The system prompt and the schema or catalog reply are `{"blob": <sha256>}`.
- `queries`: number, arguments, SQL, status, error code, row count, columns, rows. In the layer arms the SQL is what the compiler
  produced. More than 50 rows go to a blob. The submitted query and the last successful query keep all rows, others the first 1,000.
- `submission`: `answer`, `rows`, `use_query`, `cannot_answer`; null if the agent never submitted. `end` says how the turn
  ended: `submitted`, `step_cap` or `no_tool_call`.
- `calls`: seconds, model string, finish reason and the gateway's usage block for each model call.
- `gold`: row count, column names and rows of the reference. `scores`: `submitted` (value accuracy), `submitted_by`,
  `last_query_relaxed` (the rule of the earlier grid).

## Load

From `five_arm/`:

```python
import run_submit_grid as grid
from grounded_bench.results_store import ResultsStore
store = ResultsStore(grid.STORE)
for turn in store.turns("grid-261225"):
    prompt = store.get_blob(turn["hashes"]["system_prompt"])
    catalog = store.get_blob(turn["hashes"]["catalog"])
    rows = [store.load_rows(q["rows"]) for q in turn["queries"] if q["status"] == "success"]
```
