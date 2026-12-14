# R0 reproduce Table 3: PASS

Relaxed scores from logged `correct`; CI seed 0 (paper's seed). Anchors from runbook.

| model | cell | what | paper | recomputed | match |
|---|---|---|---|---|---|
| ds41 | none | raw | 29.5 | 29.5 | Y |
| ds41 | none | layer | 43.8 | 43.8 | Y |
| ds41 | none | delta | 14.2 | 14.2 | Y |
| qwen | m+c+d | raw | 35.8 | 35.8 | Y |
| qwen | m+c+d | layer | 52.3 | 52.3 | Y |
| haiku | none | raw | 36.8 | 36.8 | Y |
| haiku | none | layer | 50.5 | 50.5 | Y |
| haiku | none | delta | 13.7 | 13.7 | Y |
| haiku | m+c+d | raw | 47.2 | 47.2 | Y |
| haiku | m+c+d | layer | 47.4 | 47.4 | Y |
| haiku | m+c+d | delta | 0.3 | 0.3 | Y |
| luna | none | raw | 56.0 | 56.0 | Y |
| luna | none | layer | 51.3 | 51.3 | Y |
| luna | none | delta | -4.7 | -4.7 | Y |
| ds41 | pooled | delta | 19.7 | 19.7 | Y |
| qwen | pooled | delta | 16.0 | 16.0 | Y |
| haiku | pooled | delta | 7.4 | 7.4 | Y |
| luna | pooled | delta | -8.4 | -8.4 | Y |
| ds41 | pooled | ci_lo | 14.9 | 14.9 | Y |
| ds41 | pooled | ci_hi | 24.5 | 24.5 | Y |
| luna | pooled | ci_lo | -13.7 | -13.7 | Y |
| luna | pooled | ci_hi | -3.4 | -3.4 | Y |
| ds41 | * | turns | 4632 | 4632 | Y |
| qwen | * | turns | 4632 | 4632 | Y |
| haiku | * | turns | 4632 | 4632 | Y |
| luna | * | turns | 4632 | 4632 | Y |

## Full table (seed 0)

| content | DeepSeek V4.1 Flash raw / layer / Δ | Qwen3.8-flash raw / layer / Δ | Claude Haiku 5.5 raw / layer / Δ | GPT-6 Luna raw / layer / Δ |
|---|---|---|---|---|
| none | 29.5 / 43.8 / +14.2* | 32.6 / 45.6 / +13.0* | 36.8 / 50.5 / +13.7* | 56.0 / 51.3 / -4.7 |
| m | 32.1 / 50.8 / +18.7* | 32.1 / 51.6 / +19.4* | 38.3 / 51.6 / +13.2* | 59.1 / 50.5 / -8.5* |
| c | 31.1 / 49.7 / +18.7* | 34.2 / 48.2 / +14.0* | 40.4 / 49.5 / +9.1* | 59.6 / 49.0 / -10.6* |
| d | 31.6 / 52.1 / +20.5* | 36.8 / 50.5 / +13.7* | 39.9 / 49.2 / +9.3* | 58.0 / 52.1 / -6.0 |
| m+c | 31.1 / 50.5 / +19.4* | 34.7 / 51.6 / +16.8* | 45.6 / 48.2 / +2.6 | 62.7 / 51.0 / -11.7* |
| m+d | 34.2 / 53.4 / +19.2* | 34.7 / 50.0 / +15.3* | 41.5 / 48.7 / +7.3 | 60.6 / 50.3 / -10.4* |
| c+d | 27.5 / 51.8 / +24.4* | 32.1 / 51.0 / +18.9* | 44.0 / 47.9 / +3.9 | 61.7 / 53.1 / -8.5* |
| m+c+d | 28.5 / 51.3 / +22.8* | 35.8 / 52.3 / +16.6* | 47.2 / 47.4 / +0.3 | 59.6 / 52.8 / -6.7* |
| pooled | +19.7 [14.9, 24.5] | +16.0 [11.3, 20.7] | +7.4 [1.9, 12.8] | -8.4 [-13.7, -3.4] |
| main m (raw / layer / inter) | +1.6 / +2.1* / +0.6 | +0.4 / +2.5* / +2.1 | +2.8 / -0.3 / -3.2 | +1.7 / -0.2 / -1.9 |
| main c (raw / layer / inter) | -2.3 / +0.8 / +3.2 | +0.1 / +1.4 / +1.2 | +5.2* / -1.7 / -6.9* | +2.5 / +0.5 / -2.0 |
| main d (raw / layer / inter) | -0.5 / +3.4* / +4.0 | +1.4 / +1.7 / +0.3 | +2.8* / -1.6 / -4.5* | +0.6 / +1.6 / +1.0 |

`*` = 95% CI excludes 0 (paper bolds these).
