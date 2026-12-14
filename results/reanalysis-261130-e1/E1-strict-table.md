# E1. Strict scoring (BIRD EX) of the grid

## Cross-check: relaxed on re-run vs logged relaxed

| model | arm | turns with SQL | agree % | no SQL | rerun error | rerun timeout |
|---|---|---|---|---|---|---|
| ds41 | layer | 2945 | 100.00 | 143 | 0 | 0 |
| ds41 | raw | 0 | n/a (no SQL logged) | 1544 | - | - |
| haiku | layer | 2754 | 100.00 | 334 | 0 | 0 |
| haiku | raw | 1544 | 100.00 | 0 | 0 | 0 |
| luna | layer | 2689 | 99.96 | 399 | 0 | 0 |
| luna | raw | 1353 | 100.00 | 191 | 0 | 0 |
| qwen | layer | 3036 | 100.00 | 52 | 0 | 0 |
| qwen | raw | 0 | n/a (no SQL logged) | 1544 | - | - |

## Claude Haiku 5.5: strict accuracy (relaxed Δ for reference)

| content | raw | layer | Δ strict [CI] | Δ relaxed [CI] |
|---|---|---|---|---|
| none | 5.7 | 17.9 | +12.2 [6.5, 17.9]* | +13.7 [6.5, 21.0] |
| m | 7.3 | 20.5 | +13.2 [7.8, 18.9]* | +13.2 [6.2, 19.9] |
| c | 7.8 | 18.7 | +10.9 [5.4, 16.6]* | +9.1 [2.1, 16.1] |
| d | 6.7 | 17.9 | +11.1 [5.7, 16.6]* | +9.3 [1.8, 16.6] |
| m+c | 9.3 | 22.0 | +12.7 [6.2, 18.9]* | +2.6 [-4.9, 10.1] |
| m+d | 8.8 | 19.2 | +10.4 [5.2, 15.5]* | +7.3 [0.0, 14.2] |
| c+d | 8.3 | 21.0 | +12.7 [7.3, 18.4]* | +3.9 [-3.1, 11.1] |
| m+c+d | 8.8 | 23.1 | +14.2 [8.5, 19.9]* | +0.3 [-7.0, 7.8] |
| pooled (8 rows) | | | +12.2 [7.8, 16.5]* | +7.4 [2.0, 13.0] |
| main m raw / layer / interaction | | | +1.4 [-0.3, 3.2] / +2.3 [0.5, 4.3]* / +0.9 [-1.7, 3.6] | |
| main c raw / layer / interaction | | | +1.4 [-0.6, 3.5] / +2.3 [0.0, 4.7] / +0.9 [-2.2, 4.0] | |
| main d raw / layer / interaction | | | +0.6 [-1.4, 2.7] / +0.5 [-1.6, 2.6] / -0.1 [-3.2, 3.0] | |

## GPT-6 Luna: strict accuracy (relaxed Δ for reference)

| content | raw | layer | Δ strict [CI] | Δ relaxed [CI] |
|---|---|---|---|---|
| none | 18.7 | 27.2 | +8.5 [2.8, 14.2]* | -4.7 [-11.7, 2.3] |
| m | 22.3 | 24.9 | +2.6 [-2.8, 8.0] | -8.5 [-14.5, -2.3] |
| c | 24.9 | 26.4 | +1.6 [-4.4, 7.3] | -10.6 [-16.8, -4.4] |
| d | 0.5 (SQL not logged) | 24.4 | n/a | -6.0 [-12.7, 0.8] |
| m+c | 26.4 | 26.9 | +0.5 [-5.7, 6.7] | -11.7 [-17.9, -5.2] |
| m+d | 20.7 | 27.5 | +6.7 [0.8, 12.4]* | -10.4 [-17.1, -3.6] |
| c+d | 25.4 | 30.6 | +5.2 [-0.5, 10.6] | -8.5 [-14.8, -2.1] |
| m+c+d | 23.8 | 30.3 | +6.5 [1.3, 11.7]* | -6.7 [-13.2, -0.5] |
| pooled (7 rows) | | | +4.5 [0.1, 8.8]* | -8.7 [-13.8, -3.6] |
| main m raw / layer / interaction | | | n/a / +0.3 [-1.6, 2.2] / n/a | |
| main c raw / layer / interaction | | | n/a / +2.6 [-0.1, 5.4] / n/a | |
| main d raw / layer / interaction | | | n/a / +1.8 [-0.5, 4.2] / n/a | |

## DeepSeek V4.1 Flash: layer arm only (raw SQL not logged)

| none | m | c | d | m+c | m+d | c+d | m+c+d |
|---|---|---|---|---|---|---|---|
| 16.8 | 21.5 | 22.8 | 22.3 | 21.8 | 22.3 | 24.4 | 22.8 |

Layer main effects strict: m +0.5 [-1.5, 2.6], c +2.2 [-0.4, 4.9], d +2.2 [0.2, 4.3]

## Qwen3.8-flash: layer arm only (raw SQL not logged)

| none | m | c | d | m+c | m+d | c+d | m+c+d |
|---|---|---|---|---|---|---|---|
| 11.1 | 14.5 | 15.8 | 21.5 | 18.1 | 19.4 | 22.0 | 20.5 |

Layer main effects strict: m +0.5 [-1.5, 2.6], c +2.5 [-0.1, 5.0], d +6.0 [3.5, 8.5]

## Relaxed right, strict wrong

| model | arm | turns | % of relaxed-right | a | b | c |
|---|---|---|---|---|---|---|
| haiku | raw | 523 | 81.2 | 500 | 21 | 2 |
| haiku | layer | 899 | 59.3 | 838 | 57 | 4 |
| luna | raw | 496 | 61.2 | 478 | 14 | 4 |
| luna | layer | 742 | 46.8 | 676 | 41 | 25 |
| ds41 | layer | 883 | 56.7 | 830 | 51 | 2 |
| qwen | layer | 995 | 64.3 | 948 | 47 | 0 |
