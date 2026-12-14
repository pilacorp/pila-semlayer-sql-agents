# R2-M2. Strict robustness (BIRD EX, seed 0 unless stated)

## M2.1–M2.2 Pooled strict gain (layer − raw)

| model | rows | seed 0 | seed 1 | seed 2 | seed 3 | seed 20261201 | DB-cluster CI (seed 0) | LODO min..max |
|---|---|---|---|---|---|---|---|---|
| Claude Haiku 5.5 | 8 | +12.2 [7.9, 16.6] | +12.2 [7.8, 16.5] | +12.2 [7.8, 16.7] | +12.2 [7.8, 16.6] | +12.2 [7.8, 16.5] | [5.9, 18.6] | +9.3..+14.0 |
| GPT-6 Luna | 7 | +4.5 [0.2, 8.8] | +4.5 [0.1, 8.9] | +4.5 [0.1, 8.9] | +4.5 [0.1, 8.8] | +4.5 [0.1, 8.8] | [-3.4, 11.2] | +2.4..+7.2 |

## M2.3 Strict noise floor: layer run 2 − run 1 per cell

| model | run2 − run1 range (pp) | smallest McNemar p | disagree % range |
|---|---|---|---|
| DeepSeek V4.1 Flash | -5.2 to +8.8 | 0.002 | 7.3–14.0 |
| Qwen3.8-flash | -2.6 to +4.1 | 0.152 | 10.9–15.0 |
| Claude Haiku 5.5 | -3.6 to +2.6 | 0.189 | 7.8–12.4 |
| GPT-6 Luna | -2.1 to +4.7 | 0.108 | 10.4–14.5 |

## M2.4 Strict main effects and interactions (Holm at 0.05 within each family)

| family | test | effect pp [CI] | p_boot | Holm threshold | survives Holm |
|---|---|---|---|---|---|
| layer_main | ds41:m | +0.5 [-1.6, 2.5] | 0.6179 | 0.0125 | no |
| layer_main | ds41:c | +2.2 [-0.4, 4.9] | 0.1010 | 0.0083 | no |
| layer_main | ds41:d | +2.2 [0.2, 4.3] | 0.0365 | 0.0050 | no |
| layer_main | qwen:m | +0.5 [-1.6, 2.7] | 0.6316 | 0.0250 | no |
| layer_main | qwen:c | +2.5 [-0.1, 5.1] | 0.0583 | 0.0063 | no |
| layer_main | qwen:d | +6.0 [3.6, 8.5] | 0.0000 | 0.0042 | yes |
| layer_main | haiku:m | +2.3 [0.5, 4.3] | 0.0178 | 0.0045 | no |
| layer_main | haiku:c | +2.3 [0.0, 4.8] | 0.0541 | 0.0056 | no |
| layer_main | haiku:d | +0.5 [-1.6, 2.6] | 0.6250 | 0.0167 | no |
| layer_main | luna:m | +0.3 [-1.7, 2.3] | 0.7941 | 0.0500 | no |
| layer_main | luna:c | +2.6 [-0.2, 5.4] | 0.0685 | 0.0071 | no |
| layer_main | luna:d | +1.8 [-0.4, 4.2] | 0.1235 | 0.0100 | no |
| haiku_interaction | haiku:m | +0.9 [-1.6, 3.5] | 0.4874 | 0.0167 | no |
| haiku_interaction | haiku:c | +0.9 [-2.1, 4.0] | 0.5657 | 0.0250 | no |
| haiku_interaction | haiku:d | -0.1 [-3.2, 2.9] | 0.9341 | 0.0500 | no |
| raw_main (uncorrected) | haiku:m | +1.4 [-0.3, 3.2] | 0.1128 | – | – |
| raw_main (uncorrected) | haiku:c | +1.4 [-0.5, 3.5] | 0.1694 | – | – |
| raw_main (uncorrected) | haiku:d | +0.6 [-1.4, 2.7] | 0.5269 | – | – |

Luna raw main effects / interactions: n/a (raw d cell logged no SQL). DeepSeek/Qwen raw: no SQL logged.
