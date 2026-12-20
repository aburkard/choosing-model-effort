# Model and effort comparisons

Collected 2026-12-20 · [Sources, units and caveats](guide.md)

Shortlist models for the task first. Each frontier keeps the highest scores for a given time or cost within a suite. USD per task reflects API usage. Check subscription allowance separately.

## AA Intelligence Index 5.1 by estimated minutes

| Model | Effort | Score | USD/task | Estimated min/task |
|---|---|---:|---:|---:|
| Gemini Helium | minimal | 21 | 0.15 | 0.8 |
| Gemini Helium | low | 25 | 0.21 | 1.1 |
| GPT-6.3 Astra | low | 39 | 0.41 | 1.2 |
| GPT-6.3 Astra | medium | 54 | 1.2 | 3 |
| GPT-6.3 Astra | high | 58 | 2.39 | 5.1 |
| GPT-6.3 Astra | xhigh | 59 | 3.37 | 7.5 |
| GPT-6.3 Astra | max | 61 | 8.06 | 16.4 |
| Claude Fable 5.2 | max | 62 | 32.63 | 50.8 |

## AA Intelligence Index 5.1 by USD

| Model | Effort | Score | USD/task | Estimated min/task |
|---|---|---:|---:|---:|
| Gemini Helium | minimal | 21 | 0.15 | 0.8 |
| Gemini Helium | low | 25 | 0.21 | 1.1 |
| GPT-6.2 Sol | low | 36 | 0.22 | 2.2 |
| GPT-6.3 Astra | low | 39 | 0.41 | 1.2 |
| GPT-6.2 Sol | medium | 48 | 0.47 | 4.3 |
| GPT-6.2 Sol | high | 51 | 0.65 | 6 |
| GPT-6.2 Sol | xhigh | 52 | 0.73 | 7.1 |
| GPT-6.2 Sol | max | 54 | 1.14 | 11.4 |
| GPT-6.3 Astra | high | 58 | 2.39 | 5.1 |
| GPT-6.3 Astra | xhigh | 59 | 3.37 | 7.5 |
| GPT-6.3 Astra | max | 61 | 8.06 | 16.4 |
| Claude Fable 5.2 | max | 62 | 32.63 | 50.8 |

## FrontierCode 2.0 weighted % by effort

| Model | low | medium | high | xhigh | max |
|---|---:|---:|---:|---:|---:|
| Claude Fable 5.2 | 35.26 | 38.78 | 46.24 | 50.18 | 48.23 |
| Claude Haiku 5.5 | 10.59 | 14.05 | 19.27 | 22.92 | 28.93 |
| Claude Opus 5.5 | 14.85 | 31.43 | 36.27 | 44.72 | 47.34 |
| Claude Sonnet 5.5 | 9.66 | 14.96 | 22.95 | 36.5 | 42.24 |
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
| GPT-6.2 Sol | medium | 38.29 | 0.685 |
| GPT-6.2 Sol | high | 39.72 | 0.876 |
| GPT-6.2 Sol | xhigh | 39.78 | 0.98 |
| GPT-6.2 Sol | max | 43.76 | 1.287 |
| GPT-6.3 Astra | xhigh | 43.9 | 2.89 |
| Gemini 4 Neon | high | 46.24 | 4.382 |
| Claude Opus 5.5 | max | 47.34 | 12.821 |
| Claude Fable 5.2 | xhigh | 50.18 | 17.734 |

## CursorBench 4.1 % by effort

| Model | minimal | low | medium | high | xhigh | max |
|---|---:|---:|---:|---:|---:|---:|
| Claude Fable 5.2 | — | 53.4 | 54.2 | 56.5 | 58.8 | 61.3 |
| Claude Haiku 5.5 | — | 27.8 | 34.2 | 37.5 | 45.2 | 48.4 |
| Claude Opus 5.5 | — | 42.7 | 50 | 54.5 | 56.7 | 58.1 |
| Claude Sonnet 5.5 | — | 31.8 | 34.3 | 43.8 | 49.9 | 54.4 |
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
| Gemini Helium | medium | 45.3 | 0.78 |
| GPT-6.2 Sol | medium | 50.5 | 0.79 |
| GPT-6.2 Sol | high | 53 | 1.06 |
| GPT-6.2 Sol | xhigh | 53.8 | 1.23 |
| GPT-6.2 Sol | max | 57.3 | 1.67 |
| Gemini Helium | xhigh | 57.4 | 2.01 |
| Gemini 4 Neon | medium | 57.7 | 3.07 |
| GPT-6.3 Astra | high | 62.1 | 4.27 |
| GPT-6.3 Astra | xhigh | 64.4 | 6.49 |
| Gemini 4 Neon | xhigh | 65.4 | 10.67 |
| GPT-6.3 Astra | max | 67.7 | 11.36 |
