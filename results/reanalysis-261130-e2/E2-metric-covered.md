# E2. Metric (m) effect on metric-covered questions

Covered questions: 25 (old list: 25; only new [], only old []).

| model | arm | covered (n) m effect pp [CI] | uncovered (n) m effect pp [CI] |
|---|---|---|---|
| DeepSeek V4.1 Flash | raw | (25) +12.0 [1.0, 23.0] | (168) +0.0 [-3.6, 3.7] |
| DeepSeek V4.1 Flash | layer | (25) +4.0 [-2.0, 10.0] | (168) +1.9 [-0.1, 3.9] |
| DeepSeek V4.1 Flash | interaction (layer − raw), covered | -8.0 [-20.5, 4.0] | |
| Qwen3.8-flash | raw | (25) +3.0 [-4.0, 11.0] | (168) +0.0 [-3.6, 3.7] |
| Qwen3.8-flash | layer | (25) +8.0 [-2.0, 19.5] | (168) +1.7 [-0.4, 3.9] |
| Qwen3.8-flash | interaction (layer − raw), covered | +5.0 [-8.5, 20.5] | |
| Claude Haiku 5.5 | raw | (25) -3.0 [-10.0, 4.0] | (168) +3.7 [0.3, 7.3] |
| Claude Haiku 5.5 | layer | (25) -3.5 [-12.5, 5.0] | (168) +0.1 [-2.1, 2.5] |
| Claude Haiku 5.5 | interaction (layer − raw), covered | -0.5 [-11.5, 12.5] | |
| GPT-6 Luna | raw | (25) +1.0 [-7.0, 9.0] | (168) +1.8 [-0.6, 4.3] |
| GPT-6 Luna | layer | (25) -5.5 [-11.0, -0.5] | (168) +0.6 [-1.2, 2.5] |
| GPT-6 Luna | interaction (layer − raw), covered | -6.5 [-14.5, 2.0] | |

## Metric use in layer cells with m (both runs)

| model | covered: % using any kept metric | covered: % using its covering metric | uncovered: % any kept |
|---|---|---|---|
| DeepSeek V4.1 Flash | 54.0 (108/200) | 49.5 | 4.1 |
| Qwen3.8-flash | 52.5 (105/200) | 48.0 | 2.7 |
| Claude Haiku 5.5 | 59.5 (119/200) | 50.5 | 4.3 |
| GPT-6 Luna | 61.5 (123/200) | 54.5 | 4.2 |

n = 25: CIs are wide; reported as measured.
