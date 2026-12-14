# R2-M3. Uncertainty of the X1 gap decomposition (seed 0)

## M3.1 Conditional rates (relaxed, 8 cells)

| model | rate | % | CI by question | CI by DB cluster |
|---|---|---|---|---|
| DeepSeek V4.1 Flash | rescue | 38.9 | [32.9, 45.1] | [29.7, 47.4] |
| DeepSeek V4.1 Flash | harm_wrong | 18.0 | [13.1, 23.8] | [10.3, 36.6] |
| DeepSeek V4.1 Flash | harm_unans | 5.5 | [2.6, 9.1] | [1.4, 10.1] |
| Qwen3.8-flash | rescue | 35.1 | [29.2, 41.4] | [25.6, 44.4] |
| Qwen3.8-flash | harm_wrong | 20.1 | [14.7, 26.3] | [13.2, 35.5] |
| Qwen3.8-flash | harm_unans | 0.9 | [0.3, 1.5] | [0.3, 1.9] |
| Claude Haiku 5.5 | rescue | 32.0 | [25.8, 38.6] | [23.4, 40.3] |
| Claude Haiku 5.5 | harm_wrong | 17.4 | [12.2, 23.1] | [9.9, 29.3] |
| Claude Haiku 5.5 | harm_unans | 9.5 | [4.8, 15.1] | [4.1, 19.6] |
| GPT-6 Luna | rescue | 20.3 | [15.1, 26.1] | [14.7, 24.0] |
| GPT-6 Luna | harm_wrong | 18.2 | [13.2, 23.9] | [9.6, 31.8] |
| GPT-6 Luna | harm_unans | 9.6 | [5.3, 14.4] | [2.5, 19.1] |

Luna's rate minus each other model's (paired resampling of the same questions / DBs):

| rate | vs | Luna − other (pp) | CI by question | CI by DB cluster |
|---|---|---|---|---|
| rescue | DeepSeek V4.1 Flash | -18.6 | [-25.3, -12.1] | [-29.8, -8.0] |
| rescue | Qwen3.8-flash | -14.8 | [-21.4, -8.2] | [-26.8, -3.5] |
| rescue | Claude Haiku 5.5 | -11.7 | [-18.2, -5.4] | [-21.2, -2.8] |
| harm_wrong | DeepSeek V4.1 Flash | +0.2 | [-6.1, 6.4] | [-16.3, 13.6] |
| harm_wrong | Qwen3.8-flash | -1.9 | [-9.4, 5.3] | [-18.1, 14.4] |
| harm_wrong | Claude Haiku 5.5 | +0.8 | [-3.8, 5.4] | [-7.1, 7.6] |
| harm_unans | DeepSeek V4.1 Flash | +4.1 | [1.0, 7.5] | [0.7, 9.8] |
| harm_unans | Qwen3.8-flash | +8.7 | [4.5, 13.5] | [1.6, 18.3] |
| harm_unans | Claude Haiku 5.5 | +0.0 | [-4.7, 4.6] | [-7.7, 6.2] |

## M3.2 Noise floor: flows between layer run 1 and run 2 vs flows raw → layer (pp of layer turns)

| model | raw→layer: rescue / harm wrong / harm unanswered | run1→run2: rescue / harm wrong / harm unanswered |
|---|---|---|
| DeepSeek V4.1 Flash | +26.9 / −5.5 / −1.7 | +8.2 / −6.3 / −0.8 |
| Qwen3.8-flash | +23.1 / −6.9 / −0.3 | +6.3 / −7.2 / −0.4 |
| Claude Haiku 5.5 | +18.7 / −7.3 / −4.0 | +5.8 / −5.1 / −0.7 |
| GPT-6 Luna | +8.2 / −10.9 / −5.7 | +5.2 / −4.3 / −0.8 |

## M3.3 Decomposition under strict (pp of layer turns; rates in %)

| model | cells | rescue pp | harm wrong pp | harm unanswered pp | net pp | rescue % | harm wrong % |
|---|---|---|---|---|---|---|---|
| Claude Haiku 5.5 | 8 | +16.0 | −2.1 | −1.8 | +12.2 | 17.4 | 26.4 |
| GPT-6 Luna | 7 | +12.1 | −3.8 | −3.8 | +4.5 | 15.8 | 16.5 |
