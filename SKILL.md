---
name: choosing-model-effort
description: Pick the model and effort level across Claude (Fable 5.2, Opus 5.5, Sonnet 5.5, Haiku 5.5), Gemini (4 Neon, 4 Hydrogen, 4 Carbon, 3.6 Flash, 3.5 Flash-Lite), and OpenAI (GPT-6.2 Astra, GPT-6.2 Sol, GPT-6.1 Terra, GPT-6 Luna). Use before opening a sub-session, spawning a subagent, delegating work, or writing a subagent's model/effort frontmatter; when a session stalls and needs escalation; or when balancing quality, latency, API cost, and subscription limits.
---

# Choosing a model and effort level

Last reviewed 2026-12-01 (covering Fable 5.2, Opus/Sonnet/Haiku 5.5, Gemini 4 Neon/Hydrogen/Carbon/Argon, and GPT-6.2 Astra/Sol, GPT-6.1 Terra, GPT-6 Luna). If a newer flagship model has shipped since, say so and re-check `evidence.md` against current sources before relying on these picks.

Benchmarks, costs, sources, and open questions live in `evidence.md` next to this file. Read it when a choice is close, when the user asks why, or when updating this skill.

## Cross-provider pick table

Pick inside the provider the user is currently paying for or prefers; switch providers only when the user asks or a model family has a clear edge (e.g. long context, visual polish, science, or saving subscription limits).

| Task | Best overall | Best value / everyday | Avoid |
|---|---|---|---|
| Architecture, ambiguous design, hard multi-file refactor | Fable 5.2 `high`, Neon `high`–`xhigh`, or Astra `high`–`xhigh` | Opus 5.5 `high` or Neon `high` | Luna, Haiku, 3.8 Flash, Carbon (slow/costly) |
| Long unattended repo build / finishing picky edge cases | Opus 5.5 `high`–`xhigh` or Fable 5.2 `high` | Neon `high` (with explicit verify brief) or Sol `high` | Astra `max` (slow TTFT), Sol `low` |
| Root-cause debugging from thin evidence | Fable 5.2 `high`, Opus 5.5 `high`, or Astra `high`–`xhigh` | Neon `high` (escalate to `xhigh` or Carbon `high` if stuck) | Flash-Lite, Luna |
| Bounded bug fix or feature with clear spec/repro | Opus 5.5 `medium` or Neon `medium`–`high` | Sol `medium` or Hydrogen `high` | Fable `high`+, Astra `high`+ |
| Science, math, kernel/perf optimization, novel puzzles | Astra `xhigh`, Fable 5.2 `high`, or Neon `xhigh` | Neon `high` | Terra, Sonnet |
| Huge context (250K–1M tokens), cross-doc / repo synthesis | Neon `high` (95% GraphWalks) or Carbon `high` | Hydrogen `high` | Astra / Terra (2× price cliff >272K) |
| Visual / 3D / Blender / UI polish with reference | Fable 5.2 `high` (or `xhigh` showpiece) | Opus 5.5 `high`–`xhigh` (or Neon `high` for non-3D docs/slides) | Astra for UI taste |
| Code review (always use a **fresh** session that didn't write it) | Opus 5.5 `high` or Fable 5.2 `high` (risky/arch) | Neon `high` or Sol `low`–`medium` (low noise) | Astra (very nitpicky) |
| Mechanical edits, tests, scripts, worker subagents | Sonnet 5.5 `medium` or Hydrogen `medium`–`high` | Sol `low`–`medium` or Terra `medium` | Fable, Astra, Carbon, Argon |
| Reading-heavy scans, log lookups, high-volume extraction | Haiku 5.5 `medium`, Luna `low`–`medium`, or Hydrogen `low` | 3.6 Flash `minimal` (guardrails/classifiers) or 3.5 Flash-Lite `low` | 3.8 Flash (no `minimal`, slow at `low`) |
| Creative writing, natural prose | Opus 5.5 `high` or Neon `medium`–`high` | Terra `medium` (well-scoped prose) | Fable ("Claude-speak"), Astra (terse) |
| Planning / orchestrating worker subagents | Fable 5.2 `medium`–`high` or Neon `high` plans | Opus 5.5 / Hydrogen / Sol execute | Running workers on Fable / Astra |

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
* **Daily default:** `GPT-6.2 Sol` at **`medium`** (routine coding/PR edits) or **`high`/`xhigh`** (multi-step changes) ($2/$10, $0.10 cached; lowest cost per finished task across all labs). Use `low` only for narrow reviews or simple edits — coding quality drops noticeably at `low`.
* **Heavy hitter:** `GPT-6.2 Astra` at **`medium`** (interactive, ~3–4s TTFT) or **`xhigh`** (hard reasoning/science; matches `max` on AA Index for 37% less cost and 36s vs 135–207s TTFT) ($8/$40; **2× input / 1.5× output cliff >272K tokens**). **Avoid `max` interactively.**
* **Budget / specialized:** `GPT-6.1 Terra` at `low`–`medium` ($1/$5, supports `none`, strong vision/UI, weak deep knowledge; **never run Terra at `max`** — costs more and scores lower than Sol `high`). `GPT-6 Luna` ($0.10/$0.50) strictly for fast scans, extraction, and classification.
* **Subscription note:** OpenAI tightened GPT-6.2 ChatGPT/Codex usage limits in late Nov 2026 (Astra hits limits ~40% faster, Sol ~25% faster). Keep Astra off routine subagents.

## Cross-cutting rules

1. **Always set both model and effort explicitly on subagents.** Subagents inherit the parent model by default; changing model does not carry effort across providers, and defaults differ (`Claude Code` defaults to `medium`; Gemini 4 Neon/Hydrogen API defaults to `high`; GPT-6.2 defaults to `medium`).
2. **Avoid `max` everywhere by default.** Across Fable 5.2, Opus 5.5, GPT-6.2 Astra, and GPT-6.2 Sol, `max` multiplies wall-clock time and cost (2.5–4×) for negligible or negative real-world gain.
3. **Judge cost per finished task, not token price.** Neon ($3/$15) is 1.5× Sol ($2/$10) per token, but emits ~1.7× more output tokens, making small tasks cost more on Neon; meanwhile Hydrogen ($1.50/$7.50) costs *less* per coding task than 3.8 Flash ($0.75/$3.75) because it finishes cleanly without loops.
4. **Switching models mid-session busts the prompt cache.** Pick the right model at session start (or hand off to a fresh subagent/session).
5. **More parallel agents buy speed, not quality per token.** Fan out for wall-clock speed, not to stretch subscription quotas.

## Provider-specific briefing habits

* **Fable 5.2:** State goal, constraints, and definition of done (not step-by-step recipes). Ask for runnable evidence ("run it and show output"). Add a finish-line cue if it stops early or acts over-cautious, and keep long sessions lean so it doesn't silently hit context limits.
* **Gemini 4 Neon:** Cut bloated legacy rules/ban-lists (contradictory prose wastes thinking tokens). For coding edits where thoroughness matters, explicitly ask it to **grep all callers, read full files under 400 lines, and run tests + `git diff` before finishing** — Neon defaults to peeking at slices and taking fewer verification loops than Opus. Check external API versions (March 2026 cutoff).
* **GPT-6.2 Sol / Astra:** Explicitly require listing **blockers, missing files, and unverified assumptions** (OpenAI's own launch evals and AA flagged GPT-6.2 omitting obstacles/key facts more often than 6.1). Keep prompts tight and contract-driven.

## When to step up or step down

* **Step up** when: two attempts fail or break adjacent code (move up a *model*, not just effort); a "bounded" fix spreads across services; Neon misses downstream callers or failure handling (switch to Opus `high` or add an explicit verification brief); or Sol misses subtle requirements at `low`/`medium` (bump to `high`/`xhigh` or Astra `xhigh`).
* **Step down** when: a task is well-scoped with clear tests (Opus `medium`, Sol `medium`, Hydrogen `high`, or Neon `medium`–`high` instead of `xhigh`); work is pure grep/reading/log fetching (Haiku `medium`, Luna `low`, or Hydrogen `low`); or a session is chatty coordination (keep Fable/Neon/Astra at `medium` or below so they don't overthink every reply).
