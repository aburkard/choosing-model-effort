---
name: choosing-model-effort
description: Choose a model and reasoning effort across Codex, Claude and Gemini for a task, worker configuration, retry or quality and quota tradeoff.
---

# Model and effort

Honor explicit choices. If unavailable, say so and wait for a new choice. Keep a capable current model with useful context. For authorized workers, check live options and tools, then specify model and effort where supported.

## Subscription limits in T3

For close calls, substantial new work or a batch of workers, run `python3 scripts/quota.py` once from this skill’s directory. Ignore stale or missing data.

Check session, weekly and model caps together. Avoid exhausted pools. Conserve quota when its remaining fraction is well below the fraction of time left. Among comparably capable choices, favor ample quota resetting soon. With Codex at 10% for five days and Gemini at 90% until tomorrow, try Neon high for a well-tested migration. Raise effort only for a task-specific benefit. Never enable overage or substitute API credits.

## Quick picks

Match the main goal first. With no clear match, start at **GPT-6.3 Astra medium**. Astra below means 6.3, Opus and Haiku mean 5.5, Fable means 5.2 and Neon means Gemini 4 Neon.

| Task | Start with | What changes the choice |
|---|---|---|
| Extract facts, classify, scan logs | Haiku medium | For a huge source set or scattered evidence, Neon high. Ask for locations. |
| Bounded fix, tests or small feature | Opus medium | GPT-6.2 Sol medium for repeated, easily checked patches. |
| Routine worker with a written spec and checks | Sonnet 5.5 medium | Within Gemini, use Hydrogen medium for extraction or high for tool use. |
| Diagnose an intermittent failure | Astra high | Get missing logs or a reproducer before spending more effort. |
| Cross-service bug, migration, implementation across files | Astra high | First get a repro or a behavior check. |
| Open-ended architecture or exploring competing designs | Fable high | Opus high if Fable is quota-limited. Astra high once implementation dominates. |
| Profile, simplify or tune against a repeatable benchmark | Neon high | Give a baseline, invariants and stop condition. Verify speed and correctness separately. |
| Math, algorithms, scientific analysis | Astra high | Try xhigh for a hard, bounded reasoning problem. |
| Synthesize many documents or trace dependencies | Neon high | Astra high for reconciling calculations. Verify citations and totals. |
| UI, SVG, 3D, game ports, audio or video work | Astra high | Medium for one targeted change. Check media access and inspect the result. |
| Draft or edit for voice | Opus medium | Astra high for constraint-heavy writing or iterative revision. Supply a sample. |
| Plan and split a multi-agent task | Fable high | Astra high for a technical plan with known constraints. Give each worker a distinct question and a completion check. |
| Independent code review | Opus high | If Claude wrote it, use Astra medium. For broad architectural risk consider Fable high. |

## Effort and verification

- Step down to medium for a scoped change with fast tests. Step up to high if the change crosses services or a test exposes a missed constraint. Change approach if the same failure repeats.
- Compare usage per verified result, including retries and tool charges. Parallel workers have separate context windows and consume their providers’ quotas. Keep returned findings concise. API prices alone do not predict plan usage.
- Reserve xhigh or max for a specific unresolved question. Check the provider supports it. Persistent is a separate mode for measurable iterations with an explicit budget.
- For reviews, ask for a location, impact and failing example. Verify findings before editing. Stop when the relevant checks pass and no substantiated issue remains.

See [evidence.md](evidence.md) for provider-specific briefs, effort limits, model IDs and sources when needed. Reviewed 2026-12-12.
