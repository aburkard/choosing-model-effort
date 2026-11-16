---
name: choosing-model-effort
description: Pick the Claude model (Fable 5.2, Opus 5.5, Sonnet 5.5, Haiku 5.5) and effort level (low, medium, high, xhigh, max) for a task. Use before opening a sub-session, spawning a subagent, delegating work, or writing a subagent's model/effort frontmatter; when a session is failing and might need re-running higher; or when the user asks which model or effort to use, or how to save usage against a weekly limit.
---

# Choosing a model and effort level

Last reviewed 2026-11-14, five days after Fable 5.2 launched. If a newer model has come out since, these picks may be stale. Say so, and re-check `evidence.md` against current sources before relying on them.

The evidence behind every line (benchmarks, costs, sources, open questions) is in `evidence.md` next to this file. Read it when a choice is close, when the user asks why, or when updating this skill.

## Pick

| Task | Model + effort |
|---|---|
| Architecture or design decision, ambiguous problem | Fable, high |
| Long unattended multi-file build or refactor from a goal | Fable high; Opus xhigh if the spec is tight |
| Root-cause debugging from thin evidence | Fable, high (after Opus fails, or straight away if it's clearly hard) |
| Bounded bug fix with a clear repro | Opus, medium |
| Hard performance optimization | Fable, high |
| Routine performance or frame-rate tuning | Opus, high |
| New visual or 3D work: game scene, vehicle, creature, effect, Blender, Three.js | Fable high, xhigh for a showpiece. Opus xhigh if the budget is tight or the job is mostly logic and rules. |
| Visual work against a reference: screenshots, mockups, CAD | Fable, high |
| Reading charts and data plots | Fable, low |
| Open-ended visual ideas, motion or feel with no reference | Opus, high |
| Creative writing, dialogue | Opus, high |
| Mechanical edits, renames, scripted refactors | Sonnet, low or medium |
| Tests, data wrangling, one-off scripts | Sonnet, medium |
| Research and summarising | Opus medium, or Fable low |
| Code review | A fresh session that didn't write the code: Opus high; Fable for risky or architectural changes |
| Running pipelines, waiting on tools, reading-heavy helpers | Sonnet low or medium; Haiku medium for narrow read-only lookups |
| Planning or orchestrating other agents | Fable medium or high plans; Opus or Sonnet execute |

**When unsure:** Opus at medium. If it stalls, Opus high. If that fails, Fable high.

## Rules

1. **Always set both model and effort explicitly** on a sub-session or subagent. Subagents inherit the parent's model. A subagent on a different model doesn't inherit effort. Claude Code defaults all four models to medium.
2. **On Fable, lower the effort before you lower the model.** Fable at low or medium comes close to Opus at max on several coding benchmarks. Most of its gain arrives by high.
3. **Avoid max.** It often loses to xhigh, times out, and costs about 3x as much. Use xhigh for long runs (over 30 minutes) where high visibly fell short.
4. **More agents buy speed, not quality.** Parallel sessions finish sooner but spend more total tokens. Don't fan out to save usage.
5. **Fable is the expensive one.** It costs 2x Opus per token, uses the weekly limit faster than other models, and can take at most 50% of the weekly limit on Max plans. Keep routine work off Fable.
6. **Judge cost per finished task.** A cheap session that has to be re-run isn't cheap.
7. **Switching models mid-conversation loses the prompt cache.** Pick the model when opening the session.

## Briefing Fable (and any session at low or medium effort)

- **State the goal, constraints and definition of done, not the steps.** Step-by-step briefs lower Fable's quality.
- **Ask for evidence.** Fable sometimes makes confident claims the code doesn't support, and runs tests less at low effort. Ask it to run the work and show the output before reporting done.
- **Add a finish line when needed.** Fable stops early with doable work left more often than its predecessor, especially at low and medium. Add a line like: "Finish the whole task. Work through ordinary obstacles; stop only for real blockers, and say what they are."
- **Watch for piled-up caution.** If it asks for approvals it doesn't need, check for cautious instructions piled up in memory, notes or messages between agents, and prune them.
- **Keep long sessions lean on context.** Without a view of its remaining context, Fable runs out of its 1M window more often than Opus.

## When to step up (re-run higher)

- **It stops early or asks needless permission.** Add the finish line first, then raise effort one level.
- **It reports success without evidence.** Ask for the evidence before escalating.
- **Two attempts fail,** or a fix breaks something nearby. Move up a model, not just an effort level.
- **A "bounded" task touches many files** or an unfamiliar subsystem.
- **A visual result misses twice.** Give a reference image first, then step up.
- **Opus produces placeholder geometry** (capsule people, box-built objects) on visual work. Switch to Fable.

## When to step down

- **The scope is clear:** a feature, rename, test, script or summary. Use Sonnet or Opus at medium.
- **A Fable high session keeps finishing fast and clean** on a kind of task. Try medium next time.
- **The work is pure reading, grep or log fetching.** Use Haiku or Sonnet, never Fable.
- **The session is chatty coordination.** Keep it at medium or below, because Fable at high thinks before almost every reply.
