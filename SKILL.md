---
name: choosing-model-effort
description: Choose a model and reasoning effort across Claude, Gemini, and OpenAI including GPT-6.3 Astra. Use when selecting models, before opening a sub-session or delegating work, when configuring subagent frontmatter, escalating stalled sessions, or balancing quality, speed, API cost, and subscription limits.
---

# Choosing a model and effort level

GPT-6.3 Astra reviewed 2026-12-11. Other recommendations carry forward the 2026-12-01 review. Recheck current sources when models or prices change.

Benchmarks, costs, sources, and open questions live in [evidence.md](evidence.md) next to this file. Read it when a choice is close, when the user asks why, or when updating this skill.

## Cross-provider pick table

Prefer the user's provider and respect explicit model choices. Switch when asked or when a specific advantage justifies it. **Astra means GPT-6.3 Astra** (`gpt-6.3-astra`). Sol means GPT-6.2 Sol. Use Sol for routine, cost-sensitive work and Astra for harder problems or tasks that need audio and video. If a model, effort or tool is unavailable, name the fallback.

| Task | Quality pick | Value / everyday | Watch for |
|---|---|---|---|
| Architecture, ambiguous multi-file refactor | Astra `high`, Fable 5.2 `high` or Neon `high`–`xhigh` | Astra `medium` or Opus 5.5 `high` | Work through competing designs before raising effort |
| Migration with behavior checks, multi-stage repo build | Astra `high`, Persistent for repeated build/test cycles | Astra `medium` for a bounded port, Sol `high` for routine steps | Prefer Opus `high`–`xhigh` for finishing edge cases when verification is weak |
| Root cause from thin evidence | Astra `high` or Fable / Opus `high` | Neon `high` or Astra `medium` with a repro | Get missing traces before escalating |
| Bounded bug fix or feature with clear spec/repro | Astra or Opus `medium`, Neon `medium`–`high` | Sol `medium` or Hydrogen `high` | Avoid paying for flagship reasoning on mechanical changes |
| Science, math, kernels, performance | Astra `xhigh` or `max`, Fable `high` or Neon `xhigh` | Astra `high` | Persistent if repeated experiments can measure improvement |
| Data analysis across files and tools | Astra `high` for conflicting sources and calculations | Hydrogen `high` or Astra `medium` for a defined analysis | Verify totals against the source data |
| Huge context (250K–1M), cross-document synthesis | Neon `high` or Carbon `high` | Hydrogen `high` | Astra API pricing changes above 272K input tokens |
| Frontend design and working prototypes | Astra `high` for design plus implementation, Opus / Fable `high` for art direction | Astra `medium` with a reference | Compare rendered states on target screen sizes |
| Games, 3D, Blender, animation | Fable `high`–`xhigh` for visual polish, Astra `high` for shaders, motion and playtesting | Opus `high` or Astra `medium` for one scoped change | Use Persistent when Codex can render or simulate, inspect and revise |
| Release videos, audio sync, walkthroughs | Astra `high` for shot planning, compositing and edit review | Astra `medium` for a clip or timing check, Neon `high` for huge source sets | Verify media access. Use a renderer or generator for footage |
| Code review in a fresh session | Opus `high` or Fable `high` for risky designs | Neon `high` or Sol `low`–`medium` for low noise | Astra 6.3 review precision is unverified |
| Mechanical edits, tests, scripts, worker subagents | Sonnet 5.5 `medium` or Hydrogen `medium`–`high` | Sol `low`–`medium` or Terra `medium` | Avoid flagship rates for routine workers |
| Reading-heavy scans, log lookups, high-volume extraction | Haiku 5.5 `medium`, Luna `low`–`medium`, or Hydrogen `low` | 3.6 Flash `minimal` (guardrails/classifiers) or 3.5 Flash-Lite `low` | 3.8 Flash (no `minimal`, slow at `low`) |
| Creative writing, natural prose | Opus 5.5 `high` or Neon `medium`–`high` | Terra `medium` (well-scoped prose) | Verify voice against a sample |
| Planning / orchestrating worker subagents | Fable 5.2 `medium`–`high` or Neon `high`, Astra `high` for technical plans | Opus 5.5 / Hydrogen / Sol execute | Reserve expensive models for judgment calls |

## Per-provider quick ladders

### Claude (Anthropic)
* **Daily default:** `Opus 5.5` at `medium` (bump to `high` for real multi-file coding/review).
* **Heavy hitter:** `Fable 5.2` at `medium`–`high` (2× Opus token price, drains weekly limits faster, capped at 50% of Max weekly limit). Most gain arrives by `high`; reserve `xhigh` for >30-min runs; **avoid `max`** (often loses to `xhigh`, times out, ~3× cost).
* **Workers:** `Sonnet 5.5` at `low`–`medium`; `Haiku 5.5` at `medium` (not `low`) for narrow read-only helpers.

### Gemini (Google)
* **Daily default:** `Gemini 4 Neon` at **`high`** (best speed/cost balance) or **`xhigh`** if you have ample credits and want peak quality ($3/$15, $0.15 cached — 95% cache discount). `xhigh` beats `high` on every coding benchmark (+1.7 on CursorBench 4.1 to #1 at 65.4%, +1.6–2.0 on Terminal-Bench, +1.1 on FrontierCode) at ~45% more time and ~72% more cost; drop to `medium` for quick back-and-forth.
* **Fast / budget worker:** `Gemini 4 Hydrogen` at `medium`–`high` ($1.50/$7.50). Strongly beats `3.8 Flash` on coding *and* costs less per finished task.
* **Fast classifiers / non-coding guardrails:** `Gemini 3.6 Flash` at `minimal` (~1.1s, strong edge-case judgment) or `Gemini 3.5 Flash-Lite` at `low` (~650ms, narrow tasks). **Avoid `3.8 Flash` for latency-sensitive routing** (no `minimal` level; thinks 5–16s even at `low`).
* **Skip for routine coding:** `Gemini 4 Carbon` and `Gemini 4 Argon` doubled to **$4/$20** on Dec 1, 2026 (more expensive than Neon), lack `xhigh`, and run 2–4× slower than Neon/Hydrogen. Only reach for Carbon `high` on stubborn low-level bugs or audits where Neon `xhigh` stalls.

### OpenAI (GPT-6 / Codex)
* **Routine work** — GPT-6.2 Sol `medium` for everyday code and PR edits, `high` for multi-step changes, `low` for narrow reviews. Good for parallel workers at a quarter of Astra's standard API token rates.
* **GPT-6.3 Astra** — start at `medium` for interactive work or `high` for a difficult task. Prefer 6.3 over 6.2 Astra at equal standard rates unless an existing evaluation or tool constraint favors 6.2.

| Astra setting | When to choose it |
|---|---|
| `low` | A simple follow-up in an existing Astra session. Prefer Sol `medium` for a new budget coding task. |
| `medium` | Best starting value for coding, a scoped migration, a UI pass or inspecting a recording. Large gain over `low`. |
| `high` | Default for consequential multi-file work, debugging across services, design plus implementation, and scientific analysis. |
| `xhigh` | Escalate for difficult terminal tasks, algorithms or conflicting constraints. Small average gain over `high`, flat on one repo benchmark. |
| `max` | A particularly hard bounded research, science or repo problem where an extra correct result justifies over twice the average `xhigh` cost. |
| Persistent | Multiple attempts can produce new evidence. Specify the check, stopping condition and budget. Use for render reviews, test-driven migrations or tuning against a benchmark. |

Persistent is a separate mode. In Codex use ∞ or `/persistent` on supported clients. In the Responses API omit fixed effort and use [persistent reasoning](https://developers.openai.com/api/docs/guides/persistent-reasoning). Ultra uses parallel agents for divisible work where authorized. Neither is a portable fixed effort for workers.

* **Budget or specialized** — GPT-6.1 Terra `low`–`medium` for scoped prose and vision. Prefer Sol `high` over Terra `max`. GPT-6 Luna for scans, extraction and classification.
* **Budget check** — included Astra usage rose with 6.3 on Plus, Pro and Business. Metered tokens still cost more than Sol. Check plan limits separately from API costs.

## Cross-cutting rules

1. Choose both model and effort explicitly for authorized workers where supported. Respect client restrictions and verify the actual choices available. Defaults vary by provider.
2. Use `max` selectively. GPT-6.3 Astra improves on some hard tasks at `max`. Older effort curves don't transfer across releases.
3. **Compare cost per finished task.** Include retries, output length and tool charges. For example, Hydrogen cost less per completed coding task than 3.8 Flash in Bito's tests despite twice the token rate.
4. **Switching models mid-session busts the prompt cache.** Pick the right model at session start (or hand off to a fresh subagent/session).
5. **More parallel agents buy speed, not quality per token.** Fan out for wall-clock speed, not to stretch subscription quotas.

## Provider-specific briefing habits

* **Fable 5.2:** State goal, constraints, and definition of done (not step-by-step recipes). Ask for runnable evidence ("run it and show output"). Add a finish-line cue if it stops early or acts over-cautious, and keep long sessions lean so it doesn't silently hit context limits.
* **Gemini 4 Neon:** Cut bloated legacy rules/ban-lists (contradictory prose wastes thinking tokens). For coding edits where thoroughness matters, explicitly ask it to **grep all callers, read full files under 400 lines, and run tests + `git diff` before finishing** — Neon defaults to peeking at slices and taking fewer verification loops than Opus. Check external API versions (March 2026 cutoff).
* **GPT-6.3 Astra** — state the outcome, allowed actions and evidence of completion. For release videos, supply the locked song and storyboard, require a rendered preview at phone size, then check lyric timing and readable UI against the audio. Set limits on paid generations and keep publishing separate. For games, test playability as well as screenshots.
* **GPT-6.2 Sol and GPT-6.2 Astra** — ask for blockers, missing files and unverified assumptions. Both sometimes omitted obstacles in 6.2 evaluations.

## When to step up or step down

* **Step up** if a bounded fix spreads across services or Sol misses subtle requirements. Try Sol `high` or Astra `high`. If Neon misses callers, give it explicit verification criteria or switch to Opus `high`. After repeated failures, check whether the task needs missing evidence, a different model, or a way to test the result before increasing effort.
* **Step down** for well-scoped changes with clear tests (Sol or Opus `medium`, Hydrogen `high`), log retrieval (Haiku `medium`, Luna or Hydrogen `low`) and chatty coordination (`medium` or below).
