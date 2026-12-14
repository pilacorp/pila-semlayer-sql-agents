# E4. Luna layer without the off-topic rule vs the original grid

| cell | arm | runs | relaxed % | strict % | answered % | off-topic refusals | % of unanswered turns with a guard hit |
|---|---|---|---|---|---|---|---|
| d | grid | 2 | 52.1 | 24.4 | 88.6 | 19 | 25.0 |
| d | no_offtopic | 2 | 47.4 | 24.6 | 90.4 | 2 | 45.9 |
| none | grid | 2 | 51.3 | 27.2 | 86.0 | 21 | 27.8 |
| none | no_offtopic | 2 | 46.9 | 25.4 | 87.3 | 2 | 34.7 |

| cell | metric | Δ (no-offtopic − grid) pp [CI] | McNemar run1 (only grid / only new, p) | run2 |
|---|---|---|---|---|
| d | relaxed | -4.7 [-9.6, 0.3] | 23 / 17, p=0.430 | 26 / 14, p=0.081 |
| d | strict | +0.3 [-3.9, 4.4] | 14 / 12, p=0.845 | 12 / 15, p=0.701 |
| none | relaxed | -4.4 [-9.3, 0.5] | 22 / 13, p=0.175 | 21 / 13, p=0.229 |
| none | strict | -1.8 [-6.0, 2.3] | 10 / 17, p=0.248 | 22 / 8, p=0.016 |
