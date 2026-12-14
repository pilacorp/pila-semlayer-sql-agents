# E3. Database dependence

| DB | n | DeepSeek V4.1 Flash | Qwen3.8-flash | Claude Haiku 5.5 | GPT-6 Luna |
|---|---|---|---|---|---|
| california_schools | 9 | +31.2 | +19.4 | +25.0 | +9.7 |
| card_games | 22 | +31.2 | +22.4 | +10.5 | +8.5 |
| codebase_community | 26 | +22.4 | +23.3 | -7.2 | -31.5 |
| debit_card_specializing | 6 | -31.2 | -20.8 | -29.2 | -51.0 |
| european_football_2 | 9 | +5.6 | +6.2 | -2.1 | +1.4 |
| financial | 10 | +29.4 | +18.8 | +9.4 | -19.4 |
| formula_1 | 30 | +22.5 | +14.2 | +23.1 | +9.8 |
| student_club | 32 | +26.0 | +23.6 | +19.3 | -4.3 |
| superhero | 32 | +18.6 | +16.6 | +6.6 | -17.0 |
| thrombosis_prediction | 12 | +10.4 | +4.2 | -2.1 | +4.7 |
| toxicology | 5 | -25.0 | -15.0 | -47.5 | -51.2 |

| series | point | CI per question | CI per DB cluster | paper CI | LODO min–max |
|---|---|---|---|---|---|
| ds41 | +19.7 | [14.9, 24.5] | [12.0, 24.5] | [14.9, 24.5] | +18.2 – +21.4 |
| qwen | +16.0 | [11.3, 20.7] | [9.7, 20.0] | [11.3, 20.7] | +14.4 – +17.1 |
| haiku | +7.4 | [2.0, 13.0] | [-2.6, 14.8] | [1.9, 12.8] | +4.5 – +9.7 |
| luna | -8.4 | [-13.5, -3.3] | [-19.8, 1.6] | [-13.7, -3.4] | -11.7 – -4.8 |
| haiku-ds41 | -12.3 | [-17.6, -7.0] | [-19.4, -6.0] | [-17.6, -7.1] | -14.7 – -9.6 |
| luna-ds41 | -28.1 | [-34.3, -22.0] | [-37.9, -18.1] | [-34.4, -22.0] | -30.9 – -24.1 |
| ds41-qwen | +3.8 | [-0.7, 8.4] | [0.8, 6.6] | [-0.7, 8.3] | +2.9 – +4.5 |
| ds41 layer main d | +3.4 | [0.9, 6.0] | [1.3, 5.3] | - | +3.0 – +3.9 |

Order by pooled gain: ds41 > qwen > haiku > luna. Changes under LODO: none.
