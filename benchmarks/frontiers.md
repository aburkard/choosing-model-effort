# Model and effort comparisons

Collected 2026-12-21 · [Sources, units and caveats](guide.md)

Shortlist models for the task first. Each frontier keeps the highest scores for a given time or cost within a suite. USD per task reflects API usage. Check subscription allowance separately.

Settings without estimated times are excluded from the time comparison. Missing times affect Claude Opus 5.6, Claude Sonnet 5.6.

## AA Intelligence Index 5.1 by estimated minutes

| Model | Effort | Score | USD/task | Estimated min/task |
|---|---|---:|---:|---:|
| Gemini Helium | minimal | 21 | 0.15 | 0.8 |
| Gemini Helium | low | 25 | 0.21 | 1.1 |
| GPT-6.3 Astra | low | 39 | 0.41 | 1.2 |
| GPT-6.3 Astra | medium | 54 | 1.2 | 2.9 |
| GPT-6.3 Astra | high | 58 | 2.39 | 5 |
| GPT-6.3 Astra | xhigh | 59 | 3.37 | 7.4 |
| GPT-6.3 Astra | max | 61 | 8.06 | 16 |
| Claude Fable 5.2 | max | 62 | 32.63 | 50.6 |

## AA Intelligence Index 5.1 by USD

| Model | Effort | Score | USD/task | Estimated min/task |
|---|---|---:|---:|---:|
| Gemini Helium | minimal | 21 | 0.15 | 0.8 |
| Gemini Helium | low | 25 | 0.21 | 1.1 |
| GPT-6.2 Sol | low | 36 | 0.22 | 2.1 |
| GPT-6.3 Astra | low | 39 | 0.41 | 1.2 |
| GPT-6.2 Sol | medium | 48 | 0.47 | 4.1 |
| GPT-6.2 Sol | high | 51 | 0.65 | 5.8 |
| GPT-6.2 Sol | xhigh | 52 | 0.73 | 6.7 |
| GPT-6.2 Sol | max | 54 | 1.14 | 11.1 |
| Claude Opus 5.6 | low | 59 | 1.42 | — |
| Claude Opus 5.6 | high | 61 | 2.12 | — |
| Claude Opus 5.6 | xhigh | 62 | 3.35 | — |
| Claude Opus 5.6 | max | 65 | 11.37 | — |

## FrontierCode 2.0 weighted % by effort

| Model | low | medium | high | xhigh | max |
|---|---:|---:|---:|---:|---:|
| Claude Fable 5.2 | 35.26 | 38.78 | 46.24 | 50.18 | 48.23 |
| Claude Haiku 5.5 | 10.59 | 14.05 | 19.27 | 22.92 | 28.93 |
| Claude Opus 5.5 | 14.85 | 31.43 | 36.27 | 44.72 | 47.34 |
| Claude Opus 5.6 | 56.21 | 55.99 | 55.74 | 57.6 | 56.04 |
| Claude Sonnet 5.5 | 9.66 | 14.96 | 22.95 | 36.5 | 42.24 |
| Claude Sonnet 5.6 | 42.12 | 46.6 | 49.49 | 52.06 | 52.01 |
| GPT-6.2 Sol | 33.14 | 38.29 | 39.72 | 39.78 | 43.76 |
| GPT-6.3 Astra | 18.29 | 35.3 | 39.34 | 43.9 | 44.12 |
| Gemini 4 Carbon | 31.53 | 40.9 | 42.62 | — | — |
| Gemini 4 Hydrogen | 10.52 | 28.21 | 38.23 | 38.87 | — |
| Gemini 4 Neon | 27.41 | 38.16 | 46.24 | 44.83 | — |
| Gemini Helium | 7.91 | 22.27 | 32.89 | 36.96 | — |

## FrontierCode 2.0 weighted % by USD

| Model | Effort | Score | USD/task |
|---|---|---:|---:|
| Claude Haiku 5.5 | low | 10.59 | 0.065 |
| Claude Haiku 5.5 | medium | 14.05 | 0.097 |
| Claude Haiku 5.5 | high | 19.27 | 0.139 |
| Claude Haiku 5.5 | xhigh | 22.92 | 0.226 |
| Claude Haiku 5.5 | max | 28.93 | 0.366 |
| GPT-6.2 Sol | low | 33.14 | 0.402 |
| Claude Sonnet 5.6 | low | 42.12 | 0.477 |
| Claude Sonnet 5.6 | medium | 46.6 | 0.59 |
| Claude Sonnet 5.6 | high | 49.49 | 0.96 |
| Claude Opus 5.6 | low | 56.21 | 1.277 |
| Claude Opus 5.6 | xhigh | 57.6 | 3.116 |

## CursorBench 4.1 % by effort

| Model | minimal | low | medium | high | xhigh | max |
|---|---:|---:|---:|---:|---:|---:|
| Claude Fable 5.2 | — | 53.4 | 54.2 | 56.5 | 58.8 | 61.3 |
| Claude Haiku 5.5 | — | 27.8 | 34.2 | 37.5 | 45.2 | 48.4 |
| Claude Opus 5.5 | — | 42.7 | 50 | 54.5 | 56.7 | 58.1 |
| Claude Opus 5.6 | — | 58.9 | 58.6 | 61 | 60.9 | 63.9 |
| Claude Sonnet 5.5 | — | 31.8 | 34.3 | 43.8 | 49.9 | 54.4 |
| Claude Sonnet 5.6 | — | 48.5 | 51.1 | 53.7 | 57 | 58.9 |
| GPT-6.2 Sol | — | 38.4 | 50.5 | 53 | 53.8 | 57.3 |
| GPT-6.3 Astra | — | 44.5 | 56.5 | 62.1 | 64.4 | 67.7 |
| Gemini 4 Carbon | — | 55 | 60.4 | 61.5 | — | — |
| Gemini 4 Hydrogen | — | 23.9 | 46.4 | 57.3 | 61.4 | — |
| Gemini 4 Neon | — | 45.5 | 57.7 | 63.7 | 65.4 | — |
| Gemini Helium | 25.4 | 29 | 45.3 | 54.7 | 57.4 | — |

## CursorBench 4.1 % by USD

| Model | Effort | Score | USD/task |
|---|---|---:|---:|
| Claude Haiku 5.5 | low | 27.8 | 0.08 |
| Claude Haiku 5.5 | medium | 34.2 | 0.17 |
| Claude Haiku 5.5 | high | 37.5 | 0.31 |
| GPT-6.2 Sol | low | 38.4 | 0.36 |
| Claude Haiku 5.5 | xhigh | 45.2 | 0.56 |
| Claude Sonnet 5.6 | low | 48.5 | 0.72 |
| GPT-6.2 Sol | medium | 50.5 | 0.79 |
| Claude Sonnet 5.6 | medium | 51.1 | 0.92 |
| GPT-6.2 Sol | high | 53 | 1.06 |
| GPT-6.2 Sol | xhigh | 53.8 | 1.23 |
| GPT-6.2 Sol | max | 57.3 | 1.67 |
| Gemini Helium | xhigh | 57.4 | 2.01 |
| Claude Opus 5.6 | low | 58.9 | 2.27 |
| Claude Opus 5.6 | high | 61 | 3.25 |
| GPT-6.3 Astra | high | 62.1 | 4.27 |
| GPT-6.3 Astra | xhigh | 64.4 | 6.49 |
| Gemini 4 Neon | xhigh | 65.4 | 10.67 |
| GPT-6.3 Astra | max | 67.7 | 11.36 |
