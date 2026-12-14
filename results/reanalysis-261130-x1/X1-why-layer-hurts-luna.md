# X1. Why the layer loses to raw SQL for Luna (relaxed, 8 cells, layer = 2 runs)

| model | raw % | layer % | layer % when answered | layer unanswered % | raw right on those % | cost pp | answered after guard hit % |
|---|---|---|---|---|---|---|---|
| DeepSeek V4.1 Flash | 30.7 | 50.4 | 52.9 | 4.6 (143) | 36.4 | 1.7 | 90.7 (281) |
| Qwen3.8-flash | 34.1 | 50.1 | 51.0 | 1.7 (52) | 17.3 | 0.3 | 98.4 (320) |
| Claude Haiku 5.5 | 41.7 | 49.1 | 55.1 | 10.8 (334) | 36.8 | 4.0 | 77.6 (304) |
| GPT-6 Luna | 59.7 | 51.3 | 58.9 | 12.9 (399) | 44.1 | 5.7 | 69.1 (363) |

Where the gap comes from (pp of layer turns; layer − raw = saves − losses):

| model | raw wrong, layer right | raw right, layer unanswered | raw right, layer answered wrong | net |
|---|---|---|---|---|
| DeepSeek V4.1 Flash | +26.9 | −1.7 | −5.5 | +19.7 |
| Qwen3.8-flash | +23.1 | −0.3 | −6.9 | +16.0 |
| Claude Haiku 5.5 | +18.7 | −4.0 | −7.3 | +7.4 |
| GPT-6 Luna | +8.2 | −5.7 | −10.9 | -8.4 |

Unanswered layer turns by reason (keyword triage of the final answer, first match wins):

| model | catalog lacks a field/metric/relationship | join refused / ambiguous path | off-topic refusal | no query, other text | queried, no usable result |
|---|---|---|---|---|---|
| DeepSeek V4.1 Flash | 7 | 6 | 74 | 37 | 19 |
| Qwen3.8-flash | 0 | 7 | 25 | 16 | 4 |
| Claude Haiku 5.5 | 84 | 45 | 72 | 115 | 18 |
| GPT-6 Luna | 74 | 99 | 146 | 69 | 11 |
