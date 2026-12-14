# E-grid-ool: tier-2 grid (283 questions, relaxed unless stated, seed 0)

Distilled objects in the full layer (DeepSeek cache): {'metrics': 82, 'concepts': 256, 'metrics_divide': 47, 'concepts_divide': 0}

| cell | DeepSeek V4.1 Flash raw / layer / Δ | Qwen3.8-flash raw / layer / Δ | Claude Haiku 5.5 raw / layer / Δ | GPT-6 Luna raw / layer / Δ |
|---|---|---|---|---|
| none | 17.7 / 18.0 / +0.4 [-4.6, 5.3] | 20.5 / 19.8 / -0.7 [-6.4, 4.9] | 23.0 / 18.0 / -4.9 [-10.2, 0.4] | 32.2 / 14.1 / -18.0 [-23.3, -12.7] |
| m | 19.4 / 21.2 / +1.8 [-3.5, 7.1] | 24.0 / 22.6 / -1.4 [-7.1, 4.2] | 30.4 / 19.4 / -11.0 [-17.0, -4.9] | 41.7 / 16.3 / -25.4 [-31.4, -19.4] |
| c | 21.2 / 21.6 / +0.4 [-5.3, 6.0] | 26.1 / 23.3 / -2.8 [-7.8, 2.1] | 30.4 / 16.6 / -13.8 [-19.8, -8.1] | 35.0 / 14.8 / -20.1 [-26.1, -14.5] |
| d | 19.1 / 20.8 / +1.8 [-3.5, 7.1] | 23.0 / 19.4 / -3.5 [-9.2, 2.1] | 30.7 / 19.1 / -11.7 [-17.3, -6.0] | 35.7 / 16.6 / -19.1 [-24.7, -13.4] |
| m+c | 21.9 / 26.5 / +4.6 [-1.4, 10.6] | 27.9 / 28.3 / +0.4 [-5.3, 6.0] | 34.3 / 21.9 / -12.4 [-18.4, -6.7] | 41.0 / 20.8 / -20.1 [-26.5, -13.8] |
| m+d | 22.6 / 27.2 / +4.6 [-1.4, 10.6] | 25.1 / 25.8 / +0.7 [-4.9, 6.4] | 33.2 / 24.7 / -8.5 [-14.1, -2.8] | 44.5 / 19.8 / -24.7 [-30.7, -18.4] |
| c+d | 18.7 / 19.8 / +1.1 [-3.9, 6.4] | 24.7 / 23.7 / -1.1 [-6.7, 4.6] | 36.0 / 18.7 / -17.3 [-23.0, -11.7] | 34.3 / 16.6 / -17.7 [-23.7, -11.7] |
| m+c+d | 21.9 / 27.9 / +6.0 [0.4, 11.7] | 28.3 / 29.3 / +1.1 [-4.6, 6.7] | 37.1 / 24.0 / -13.1 [-19.1, -7.1] | 39.9 / 22.6 / -17.3 [-23.7, -11.3] |
| pooled | +2.6 [-0.9, 6.1] | -0.9 [-4.5, 2.7] | -11.6 [-15.7, -7.5] | -20.3 [-24.8, -15.9] |
| pooled, strict | +6.3 [4.2, 8.6] | +2.0 [0.0, 4.1] | +1.6 [-0.4, 3.8] | -3.1 [-6.1, -0.3] |
| pooled, DB-cluster CI | [-2.7, 7.5] | [-5.9, 3.6] | [-17.4, -5.3] | [-27.7, -12.8] |

## Answer rates, no-query rates (% of turns)

- DeepSeek V4.1 Flash: answered raw 100.0 / layer 95.0; no query raw 0.0 / layer 3.1
- Qwen3.8-flash: answered raw 100.0 / layer 98.0; no query raw 0.0 / layer 1.1
- Claude Haiku 5.5: answered raw 100.0 / layer 80.1; no query raw 0.0 / layer 12.9
- GPT-6 Luna: answered raw 100.0 / layer 79.5; no query raw 0.0 / layer 10.8
- Haiku layer noise floor (3 replicate cells: m, c+d, m+c+d): replicate−run1 -3.5 to +2.1 pp, disagree 7–9%

## Content effects (Holm at 0.05 within each family)

| family | test | pp [CI] | p | Holm |
|---|---|---|---|---|
| layer_main | ds41:m | +5.7 [2.8, 8.6] | 0.0002 | yes |
| layer_main | ds41:c | +2.1 [-0.7, 5.1] | 0.1513 | no |
| layer_main | ds41:d | +2.1 [0.4, 4.0] | 0.0207 | no |
| layer_main | qwen:m | +4.9 [2.2, 7.8] | 0.0006 | yes |
| layer_main | qwen:c | +4.2 [1.2, 7.4] | 0.0087 | no |
| layer_main | qwen:d | +1.1 [-0.5, 2.7] | 0.1992 | no |
| layer_main | haiku:m | +4.4 [1.8, 7.3] | 0.0026 | yes |
| layer_main | haiku:c | +0.0 [-3.0, 2.8] | 1.0000 | no |
| layer_main | haiku:d | +2.7 [0.5, 4.8] | 0.0155 | no |
| layer_main | luna:m | +4.3 [1.8, 7.2] | 0.0026 | yes |
| layer_main | luna:c | +2.0 [-1.1, 5.1] | 0.2013 | no |
| layer_main | luna:d | +2.4 [0.5, 4.3] | 0.0152 | no |
| raw_main | ds41:m | +2.3 [-0.4, 4.9] | 0.0926 | no |
| raw_main | ds41:c | +1.2 [-1.6, 4.1] | 0.3829 | no |
| raw_main | ds41:d | +0.5 [-2.1, 3.2] | 0.7068 | no |
| raw_main | qwen:m | +2.7 [0.2, 5.4] | 0.0397 | no |
| raw_main | qwen:c | +3.6 [0.6, 6.7] | 0.0230 | no |
| raw_main | qwen:d | +0.6 [-1.9, 3.3] | 0.6409 | no |
| raw_main | haiku:m | +3.7 [1.2, 6.3] | 0.0054 | yes |
| raw_main | haiku:c | +5.1 [2.7, 7.6] | 0.0001 | yes |
| raw_main | haiku:d | +4.8 [2.3, 7.2] | 0.0002 | yes |
| raw_main | luna:m | +7.5 [4.6, 10.5] | 0.0000 | yes |
| raw_main | luna:c | -1.0 [-3.6, 1.8] | 0.4910 | no |
| raw_main | luna:d | +1.1 [-1.3, 3.6] | 0.3675 | no |
| interaction | ds41:m | +3.4 [-0.4, 7.3] | 0.0889 | no |
| interaction | ds41:c | +0.9 [-2.7, 4.4] | 0.6189 | no |
| interaction | ds41:d | +1.6 [-1.6, 4.9] | 0.3571 | no |
| interaction | qwen:m | +2.2 [-1.5, 5.9] | 0.2524 | no |
| interaction | qwen:c | +0.6 [-3.3, 4.5] | 0.7547 | no |
| interaction | qwen:d | +0.4 [-2.6, 3.4] | 0.7775 | no |
| interaction | haiku:m | +0.7 [-2.7, 4.2] | 0.6840 | no |
| interaction | haiku:c | -5.1 [-8.9, -1.6] | 0.0062 | no |
| interaction | haiku:d | -2.1 [-5.3, 1.0] | 0.1805 | no |
| interaction | luna:m | -3.2 [-7.0, 0.6] | 0.1071 | no |
| interaction | luna:c | +3.0 [-0.7, 6.5] | 0.1085 | no |
| interaction | luna:d | +1.2 [-1.8, 4.2] | 0.4133 | no |

## Division split (gold SQL divides vs not)

- DeepSeek V4.1 Flash division (n=96): pooled Δ -5.6 [-10.4, -0.7]; none 11.5→5.2, m+c+d 16.7→12.5; layer m +9.1 [3.9, 15.4], raw m +6.8 [2.3, 11.5], layer c -1.8 [-4.2, 0.0], layer defs−nodefs +5.4 [1.7, 9.5]
- DeepSeek V4.1 Flash no_division (n=187): pooled Δ +6.8 [2.1, 11.3]; none 20.9→24.6, m+c+d 24.6→35.8; layer m +3.9 [0.7, 7.2], raw m +0.0 [-3.2, 3.2], layer c +4.1 [-0.1, 8.4], layer defs−nodefs +4.2 [0.7, 7.6]
- Qwen3.8-flash division (n=96): pooled Δ -9.1 [-14.7, -3.8]; none 14.6→7.3, m+c+d 28.1→13.5; layer m +7.6 [2.3, 13.3], raw m +5.5 [1.0, 9.9], layer c -0.3 [-3.4, 2.9], layer defs−nodefs +5.0 [1.2, 9.2]
- Qwen3.8-flash no_division (n=187): pooled Δ +3.3 [-1.4, 7.8]; none 23.5→26.2, m+c+d 28.3→37.4; layer m +3.6 [0.5, 6.8], raw m +1.3 [-1.9, 4.5], layer c +6.6 [2.1, 11.1], layer defs−nodefs +6.3 [2.4, 10.2]
- Claude Haiku 5.5 division (n=96): pooled Δ -17.2 [-23.4, -11.2]; none 11.5→3.1, m+c+d 32.3→13.5; layer m +9.9 [4.2, 16.1], raw m +8.9 [3.1, 14.8], layer c -1.0 [-3.9, 1.0], layer defs−nodefs +5.9 [1.6, 10.4]
- Claude Haiku 5.5 no_division (n=187): pooled Δ -8.7 [-14.0, -3.5]; none 28.9→25.7, m+c+d 39.6→29.4; layer m +1.6 [-1.1, 4.5], raw m +1.1 [-1.2, 3.3], layer c +0.5 [-3.6, 4.7], layer defs−nodefs +0.5 [-3.4, 4.4]
- GPT-6 Luna division (n=96): pooled Δ -23.7 [-30.7, -16.9]; none 22.9→1.0, m+c+d 33.3→10.4; layer m +9.4 [3.9, 15.4], raw m +16.7 [10.2, 23.7], layer c +0.0 [-1.8, 1.6], layer defs−nodefs +5.6 [1.7, 9.7]
- GPT-6 Luna no_division (n=187): pooled Δ -18.6 [-24.3, -12.9]; none 36.9→20.9, m+c+d 43.3→28.9; layer m +1.7 [-1.2, 4.8], raw m +2.8 [0.1, 5.6], layer c +3.1 [-1.5, 7.8], layer defs−nodefs +1.9 [-2.0, 5.7]

## Both tiers pooled (476 questions)

- DeepSeek V4.1 Flash: pooled Δ +9.5 [6.6, 12.5]; none 22.5→28.5; d 24.2→33.5 (+9.3 [5.0, 13.6])
- Qwen3.8-flash: pooled Δ +5.9 [2.9, 8.9]; none 25.4→30.3; d 28.6→32.0 (+3.5 [-0.9, 7.9])
- Claude Haiku 5.5: pooled Δ -3.9 [-7.3, -0.5]; none 28.6→31.2; d 34.5→31.3 (-3.2 [-7.8, 1.5])
- GPT-6 Luna: pooled Δ -15.5 [-19.0, -12.0]; none 41.8→29.2; d 44.7→31.0 (-13.8 [-18.1, -9.3])
