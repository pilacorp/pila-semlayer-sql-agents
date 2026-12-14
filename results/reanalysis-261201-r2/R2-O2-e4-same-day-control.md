# O2. E4 with a same-day control (Luna, layer cells d and none)

| arm | cell | runs | relaxed % | strict % | answered % | off-topic refusals | acc. on grid-refused q % | model strings |
|---|---|---|---|---|---|---|---|---|
| grid 11-09/10 | d | 2 | 52.1 | 24.4 | 88.6 | 19 | 4.5 | not logged |
| grid 11-09/10 | none | 2 | 51.3 | 27.2 | 86.0 | 21 | 0.0 | not logged |
| E4 11-30 | d | 2 | 47.4 | 24.6 | 90.4 | 2 | 50.0 | not logged |
| E4 11-30 | none | 2 | 46.9 | 25.4 | 87.3 | 2 | 37.5 | not logged |
| control 12-01 | d | 2 | 49.7 | 28.2 | 86.5 | 11 | 40.9 | gpt-6-luna |
| control 12-01 | none | 2 | 48.4 | 27.7 | 87.3 | 10 | 37.5 | gpt-6-luna |
| E4 12-01 | d | 1 | 46.6 | 24.4 | 90.2 | 0 | 54.5 | gpt-6-luna |
| E4 12-01 | none | 1 | 45.1 | 24.4 | 87.6 | 2 | 33.3 | gpt-6-luna |

Grid-refused questions: d 11, none 12.

| contrast | cell | metric | Δ pp [CI] |
|---|---|---|---|
| rule effect, same day | d | relaxed | -3.1 [-7.3, 1.0] |
| rule effect, same day | none | relaxed | -3.4 [-8.3, 1.6] |
| rule effect, same day | both | relaxed | -3.2 [-6.7, 0.3] |
| rule effect, same day | d | strict | -3.9 [-8.0, 0.3] |
| rule effect, same day | none | strict | -3.4 [-7.8, 0.8] |
| rule effect, same day | both | strict | -3.6 [-6.7, -0.6] |
| drift | d | relaxed | -2.3 [-6.7, 2.3] |
| drift | none | relaxed | -2.8 [-8.0, 2.3] |
| drift | both | relaxed | -2.6 [-6.6, 1.4] |
| drift | d | strict | +3.9 [-0.5, 8.3] |
| drift | none | strict | +0.5 [-3.9, 4.7] |
| drift | both | strict | +2.2 [-0.9, 5.4] |
| E4 repeat | d | relaxed | -0.8 [-5.2, 3.4] |
| E4 repeat | none | relaxed | -1.8 [-6.7, 3.4] |
| E4 repeat | both | relaxed | -1.3 [-4.1, 1.7] |
| E4 repeat | d | strict | -0.3 [-4.4, 3.6] |
| E4 repeat | none | strict | -1.0 [-6.0, 3.6] |
| E4 repeat | both | strict | -0.6 [-3.8, 2.5] |

Simultaneous runs (control run 1 vs E4 12-01, launched together), exact McNemar:

| cell | metric | only control / only E4 | p |
|---|---|---|---|
| d | relaxed | 15 / 12 | 0.701 |
| d | strict | 11 / 9 | 0.824 |
| none | relaxed | 20 / 9 | 0.061 |
| none | strict | 16 / 7 | 0.093 |
