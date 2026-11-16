# Model and effort cheat sheet for delegated coding sessions

Written and reviewed 2026-11-14, five days after Fable 5.2 launched (2026-11-09). Updated the same day after reading the Fable 5.2 system card and Anthropic's effort docs. Re-check in a few weeks. Models: Fable 5.2, Opus 5.5, Sonnet 5.5, Haiku 5.5. Effort: low, medium, high, xhigh, max.

**Evidence grades**
- **A**: Anthropic says or measured it, in the system card, docs, help center or the `claude-api` skill. Benchmarks run by third parties and reported in the system card (Cursor, Cognition, Scale AI, Proximal, Artificial Analysis) count here too.
- **M**: measured by an independent person with a known method.
- **P**: one practitioner's opinion or a single-run impression.
- **P+**: several independent practitioners who ran the models agree. Moderate evidence.
- **I**: my inference.

**Read the benchmarks with care.** Most system-card headline numbers use **max effort**, and the gaps often shrink at lower effort. The independent head-to-heads are single tasks with 1–3 runs.

## The one-page table

| Task | Model + effort | Why | Grade |
|---|---|---|---|
| Architecture or design decision, ambiguous problem | Fable, high | Anthropic names ambiguous problems, root-cause work and architecture decisions as Fable work. No measurement of the gap over Opus. | A, I |
| Long unattended multi-file build or refactor from a goal | Fable, high, or Opus xhigh if the spec is tight | FrontierSWE v2 (20-hour tasks, max effort): Fable 69.9, Opus 62.3, Sonnet 61.9. On ProgramBench Opus scored higher (91.2 vs 85.6), because Fable ran out of context on 68% of tasks. Told how much context remained, Fable scored 91.6. See the long-running section. | A |
| Debug with thin evidence, root-cause hunt | Fable, high, after Opus has failed | Anthropic names root-cause and outage debugging as Fable work. Caveat from the same system card: users report it states inferences as facts. Ask for the evidence behind its conclusion. | A |
| Bounded bug fix with a clear repro | Opus, medium | Two small tests: both models fixed everything, and Opus cost 0.2–0.6x as much. | M (tiny samples) |
| Hard performance optimization | Fable, high | On FrontierSWE v2, Fable's gains over Opus were largest in performance optimization, scientific computing and visual reasoning. | A |
| Routine performance or frame-rate tuning | Opus, high | No direct test. Frame-rate reports conflict: one Fable WebGL build ran at 1–4 FPS, but Stefan's Fable Shibuya crowd ran at about 155 FPS. | P, I |
| New game, scene, 3D, Blender or Three.js build from a brief | Fable, high. Use xhigh for a showpiece. Opus xhigh when budget or rubric correctness leads. | Fable produced the better-looking result in Stefan's 11 tests, Pat Simmons's blind ranking and AI Fire's builds, and leads the Remote Labor Index (41.3 vs 21.3). It costs about 2x. The one rubric-scored game test put Opus xhigh/max at or above Fable. See the games section. | A, M, P+ |
| Visual work against a reference: screenshots, mockups, CAD | Fable, high | Fable leads image-input coding (SWE-bench Multimodal 74.1 vs 61.4) and CAD (BenchCAD 83.5 vs 65.3). On BenchCAD it matched Opus at matched cost at low effort and pulled ahead only at higher effort. | A |
| Reading charts and data plots | Fable, low | On Chartography without tools, Fable's lowest effort matched Opus's highest at under a tenth of the cost. | A |
| Open-ended visual ideas, motion, "feel" without a reference | Opus, high | One blogger finds Opus better here and Fable's default design joyless. | P |
| Creative writing, dialogue | Opus, high | No writing benchmark found. Closest proxies, blind-judged work deliverables: GDPval-AA Opus 1866, Fable max 1831, Fable xhigh 1751; AA-Briefcase Opus 1800, Fable 1785. There are also complaints about Fable's "Claude-speak". | A, P |
| Mechanical edits, renames, scripted refactors | Sonnet, low or medium | Claude Code docs: "small rename" at low, Sonnet for daily coding. Effort docs: Sonnet 5.5 at medium for well-specified agentic coding. | A |
| Test writing | Sonnet or Opus, medium | No evidence found. | I |
| Research and summarising | Opus, medium, or Fable low | Mixed vendor data. HLE with tools: Fable low 68.4% for $0.19, Opus max 67.7% for $2.18. DRACO: Opus medium 83.9, Fable low 81.6. | A |
| Code review | A fresh session that didn't write the code: Opus, high. Fable for risky or architectural changes. | Anthropic: fresh-context verifier agents tend to beat self-critique. Which model reviews best is untested. | A, I |
| Data wrangling, one-off scripts | Sonnet, medium | No evidence found. | I |
| Running pipelines, waiting on tools, reading-heavy helpers | Sonnet low or medium. Haiku medium for narrow read-only lookups. | Anthropic suggests Haiku or Sonnet for reading-heavy sub-tasks. Haiku at low is more likely to skip a search, stop early or skip a check. | A |
| Plan or orchestrate other agents | Fable medium or high plans; Opus or Sonnet execute | Early testers had good results with Fable as planner and orchestrator. Claude Code's `opusplan` does the same split one tier down. | A, P |

## Rules of thumb

1. **Fable at low or medium already beats or nearly matches Opus on many coding measures.**
   - **CursorBench 4.0** (measured by Cursor in its own harness). Fable scored 53.2 at low, 54.8 at medium, 56.9 at high, 56.3 at xhigh and 60.0 at max, against Opus max at 57.8.
   - **FrontierCode 2.0.** Fable high scored 45.3, against Opus max at 45.5, for about half the cost.
   - **Artificial Analysis index.** Fable low (54) beat Opus high (52), but not Opus max (59) (M).
   - **The one scored game test** went the other way.
   - In Claude Code, start Fable at medium and raise it on the step-up signals. (A, M, P+)
2. **Anthropic recommends Opus 5.5 for everyday work.** It labels Opus 5.5 for long-running agentic coding and knowledge work, and Fable for demanding reasoning and long-horizon work. (A)
3. **Most of Fable's gain arrives by high.** Above high, the gains are uneven. (A)
4. **Max is rarely worth it.**
   - FrontierCode: Fable max 45.7 at $44.70, below xhigh's 49.1 at $14.19. Counting the 22 max attempts that timed out as zero, max scores 44.4, below Opus.
   - CursorBench: max did beat xhigh (60.0 vs 56.3), but used about 3.5x the output tokens of high.
   - Claude Code's docs warn that max "can overthink".
   - (A)
5. **Use xhigh for long runs.** The effort docs define xhigh as "long-running agentic and coding tasks (over 30 minutes) with token budgets in the millions". (A)
6. **Effort drives cost as much as the model does.**
   - One task scored 59/59 at every setting: Fable medium $1.87 in 4.2 min, Fable high $7.70 in 26.6 min, Opus medium $0.97, Opus high $1.70 (M).
   - Lower effort also makes fewer, terser tool calls with less preamble (A).
   - On Fable, effort barely changes reply length. Use the brief for length (A).
7. **Judge cost per finished task, not per request or per token.** (A)
8. **More agents buy speed, not a better result, and they cost more tokens.**
   - On ProgramBench, a five-agent team reached the single agent's score in about half the time, at higher token cost.
   - On DRACO, teams outscored single agents only because they spent more tokens in the same time.
   - For a weekly-limited budget, parallel sessions finish sooner but don't save usage. (A)
9. **Fable at xhigh and max spawns subagents to review its own work.** These can be a large share of a session's cost. (A)
10. **Set model and effort explicitly on every sub-session.**
    - Claude Code subagents inherit the parent's model.
    - A subagent on a different model does not inherit effort.
    - Claude Code defaults all four models to medium. The API defaults Fable 5.2 and Sonnet 5.5 to high, and Opus 5.5 and Haiku 5.5 to medium.
    - (A)
11. **Brief Fable with the goal and constraints, not the steps.**
    - Step-by-step prompts written for older models lower its quality (A).
    - Don't drop verification: the system card says that at low effort it ran tests less often than Fable 5.1. Internal users reported it "made confident claims the code did not support". Keep "run it and show me" in briefs, especially at low and medium (A).
12. **Prompt lines that change Fable's behaviour.** (A)
    - **Stopping early.** It leaves doable work undone in 6–13% of sessions at medium to xhigh, against 4% for Fable 5.1, and is often overcautious. Anthropic's "finish the whole task" text roughly halved such endings, at about 30% more output tokens.
    - **Ownership.** "You are the owner and long-term maintainer of this codebase" makes it restructure and fix nearby problems. It also uses 1.7–1.8x the output tokens and makes changes you didn't ask for, so review the diff.
    - **Accumulated caution.** Cautious lines piled up in memory, notes and agent-to-agent messages make it ask for approvals it doesn't need. Prune them if that shows up.
13. **Switching models mid-conversation loses the prompt cache.** On the API, changing the top-level effort can also reset it. A per-message effort change keeps it. I didn't check how Claude Code's `/effort` does it. (A, I)

## What practitioners consistently report (P+)

These are the claims where several people who ran the models agree. All of it is under a week old.

- **Fable at low or medium is enough for most work.** Sources: Shumer, Scale My Vibe, Lueker. Now backed by CursorBench.
- **Opus is the everyday default; Fable is for big hand-offs from a short brief.** Sources: Scale My Vibe, Lueker, ContextBolt.
  - Dissent: Shumer felt Fable on low was more reliable than Opus on xhigh.
- **Downsides**, which Anthropic's own system card confirms:
  - over-cautious ("hall monitor")
  - stops early
  - overuses subagents and burns usage
  - joyless default design
  - Claude-style prose
  - confident unsupported claims
- **Fable is very slow at high and above.** It failed to finish 6 of 123 finance tasks within three hours; Opus finished them all (A).
- **Fable designs best from reference examples.** Sources: Shumer, Lueker.

## Games, 3D, Blender, animation

**On look and finish, Fable wins consistently, at about twice the cost.** That holds across 11 Blender and Three.js tests, a blind ranking, a screenshot comparison and Anthropic's freelance-project benchmark. The one rubric-scored game test is the counterpoint. Opus at xhigh or max matched or beat Fable on requirements met, for less money. Opus is also faster, and it tends toward placeholder geometry: capsule people, boxes, darker and barer scenes.

- **Stefan 3D AI, "Fable 5.2 tests", 2026-11-10 (M for time and cost, P for the verdicts).**
  - **Setup.** 11 Blender and Three.js tasks:
    - a procedural Countach assembled part by part
    - a rigged Roadster, then a physics kickflip shot matched to Tesla's clip
    - a sea creature over a ship
    - the Colosseum across 2,000 years
    - a spell VFX shot
    - the Great Wave as a fluid simulation
    - a Shibuya crowd simulation from map data
    - an interactive tourbillon watch
    - a castle intro
    - a Kerr black-hole ray tracer
  - **Runs.** Fable and Opus both ran headless in Claude Code at **max effort**, one run each, with the same prompt and input files. GPT-6 Astra and Gemini 4 Argon ran some of the tests.
  - **Rule verdicts.** Fable: 9 "clean", 2 "finished", 0 misses. Opus: 3 clean, 6 finished, 2 misses.
  - **Totals.**

    | Model | API cost | Time |
    |---|---|---|
    | Fable | $475.73 | 16 h 43 min |
    | Opus | $238.14 | 12 h 51 min |
    | GPT-6 Astra (6 tests) | $142.01 | — |
    | Gemini 4 Argon (7 tests) | $41.72 | — |

    Per test, Fable cost 1.6–2.6x Opus and took about 1.3x as long.
  - **Pattern in his notes.**
    - Fable's pictures are consistently richer: lighting, materials, detail, closer cameras, crowds that read as people.
    - Opus's are "every system there and measured" but darker, barer and more simplified, and it often says so in its own report.
    - On the correctness-heavy tests (black hole, watch, Colosseum), Opus matched Fable on the numbers.
    - Frame rate: Fable's Shibuya crowd ran at about 155 FPS on a desktop GPU, Opus's at 59 FPS.
  - **Source.** The user's download of Stefan's results zip (`index.html` and per-test `compare.html`). The X thread is behind a paywall.

- **Remote Labor Index (A, run by Scale AI).** 240 real freelance projects, including game development, product design and data analysis. Human evaluators compared the agent's deliverable with a professional's. Fable automated 41.3% against 21.3% for Opus, both at high effort. This is the largest Fable lead in the system card, and it isn't split out for games.
- **eval-forge/opus-v-fable (M, one run per entry).** One prompt for a full Three.js first-person game. Each build was graded on 42 requirements plus quality, after build, tests, a boot probe and pixel checks.

  | Entry | Score | Cost |
  |---|---|---|
  | Opus max | 89.9 | ~$87 |
  | Fable xhigh | 86.8 | $111 |
  | Opus xhigh | 84.0 | $39 |
  | Fable high | 73.3 | $56 |
  | Opus high | 67.7 | $21 |
  | Opus medium | 64.2 | $19 |

  - Opus high was the only entry caught falsely claiming a requirement was done.
  - Source: https://github.com/eval-forge/opus-v-fable
- **Pat Simmons's blind ranking (P; secondhand via João Queirós).** Three builds: a Central Park film plus 3D park, a Shopify clone, and a Blender-modelled Roadster viewer.
  - Fable 5.2 ranked first on all three and Opus 5.5 second.
  - GPT-6 Astra ranked below both every time.
  - API-equivalent cost was Fable $998 and Opus $251, but the Fable runs stopped at a different point.
- **AI Fire, 2026-11-11 (P).** Fable won the racing game and the landing page on visuals. Opus won the black-hole WebGL simulator, and its screenshots showed 31–41 FPS against Fable's 1–4. No gameplay testing.
- **Related Anthropic numbers (A).**
  - FrontierSWE v2 includes an OpenGL scene renderer that runs a flight simulator; Fable's gains there were largest in visual reasoning and performance optimization.
  - BenchCAD: Fable's lead appears only at higher effort.
**What this means for game work**
- Use Fable for new visual or 3D work: a scene, vehicle, creature, effect or environment.
  - Start at high and go to xhigh for a showpiece.
  - Stefan's runs were at max effort, so how much look survives at high is untested.
- Use Opus at xhigh when the budget is tight or when the job is mainly logic and rules: gameplay systems, simulation correctness, tuning.
- Check the frame rate of anything either model builds.

## When to step up (re-run higher)

- **It stops early.** The session stops with doable work left, or asks permission for things already approved. Add the "finish the whole task" line first, then raise effort one level. (A)
- **It makes confident claims without evidence** (didn't run it, didn't show output). Ask for the evidence before stepping up; the system card names this weakness. (A)
- **Two attempts fail.** Two tries at the same bug or design fail, or a fix passes tests but breaks something nearby. Move up a model, not just an effort level. (I)
- **The scope grows.** A "bounded" task turns out to touch many files or an unfamiliar subsystem. (I)
- **A visual result misses twice.** Give it a reference image first, then step up. Fable's visual lead needs high effort. (A, P+)
- **Stop at xhigh** unless it measurably beat high. (A)

## Step down

- **Clear-scoped work** (a feature, rename, test, script or summary): Sonnet or Opus at medium. Sonnet 5.5 nearly matched Opus on FrontierSWE v2 (61.9 vs 62.3 at max effort). (A)
- **A Fable high session that finishes quickly and cleanly every time:** try medium for that kind of task. (I)
- **Pure reading, grep or log fetching:** Haiku or Sonnet, not Fable. (A)
- **Chatty coordinator sessions:** at high and above, Fable thinks before almost every reply, even a greeting, so keep these at a lower effort. (A)

## When unsure

Start on **Opus 5.5 at medium**. If it stalls, go to **Opus high**. If that fails too, go to **Fable high**. Use xhigh only where high visibly fell short, and use max for nothing routine. (I, built on A and M)

Exceptions:
- For clearly mechanical work, start on Sonnet medium.
- For a big visual or 3D build, start on Fable high.

## Cost and limits

**API prices per million tokens, input / output** (`claude-api` skill, cached 2026-11-03; A):

| Model | Input | Output |
|---|---|---|
| Fable 5.2 | $8 | $40 |
| Opus 5.5 | $4 | $20 |
| Sonnet 5.5 | $2 | $10 |
| Haiku 5.5 | $0.10 | $0.50 |

- Haiku's price applies up to 100K-token prompts; above that it is $0.50 / $2.50.
- Fast mode costs 2x.

**Cost per task by effort.** Artificial Analysis Intelligence Index, nine unnamed evals, reported by Atomic Agent 2026-11-10 (M):

| Setting | Index | Cost per task | Time per task |
|---|---|---|---|
| Fable low | 54 | $3.10 | 6.5 min |
| Fable medium | 56 | $3.80 | 8.3 min |
| Fable high | 62 | $9.08 | 17.7 min |
| Fable xhigh | 62 | $14.83 | 26.3 min |
| Fable max | 65 | $26.54 | 45.0 min |
| Opus medium | 48 | $2.45 | 7.1 min |
| Opus high | 52 | $3.46 | 9.5 min |
| Opus max | 59 | $10.04 | 25.1 min |

On FrontierCode, Fable cost per task rose from $2.10 at low and $2.48 at medium to $6.72 at high, $14.19 at xhigh and $44.70 at max (A).

**Subscriber limits**

Anthropic help center, "Claude Fable models on your plan", covers 5.2 and was "updated this week" (A):
- **Max, Ultra, premium Team seats and seat-based premium Enterprise seats:** up to 50% of the weekly limit can go to Fable. It is drawn from the same weekly limit and uses it "faster than other Claude models".
- **Past the 50%:** use usage credits, or switch models.
- **Pro and standard seats:** Fable runs on usage credits at API rates.
- The article mentions a promotion only for Fable 5. A Fable 5.2 promotion for Pro claimed by two blogs is unconfirmed.

From other sources:
- Opus and Sonnet share the all-models weekly limit. The separate Opus meter was retired, per tokn.watch on 2026-09-19 (P).
- Anthropic publishes no per-model burn rates.
- Subagents count against the same limits (A).

**Rough savings** (I):
- **Fable to Opus at the same effort:** half the per-token price, and 2–4.5x cheaper per task in small tests.
- **Fable high to medium:** about 2.4–4x cheaper.
- **Weekly limit:** because Fable drains the weekly limit faster, moving routine sessions off Fable stretches the week by more than the price ratio. By how much is unknown.

## Long-running sessions

- **Long-run claims (A).** Anthropic claims days-long asynchronous tasks and teams of hundreds of agents. In its own runs:
  - A 100-agent Fable team scored 0.35 against Opus's 0.21 on an 18-hour Lean proof task.
  - A 1,000-agent team running an earlier Fable snapshot completed the proof in 30 hours.
- **Context.** All four models have a 1M window. The system card (ProgramBench) shows a specific risk:
  - Fable ran out of context before finishing on 68% of tasks, against 39% for Opus and 28% for Fable 5.1, scoring 85.6 vs Opus 91.2.
  - When the harness showed remaining context after each step, Fable scored 91.6.
  - In practice: keep long sessions' context lean, and watch for a Fable session that dies at the context limit mid-task. Whether Claude Code shows the model its remaining context is unknown (I).
- **Many turns.** No published comparison of Sonnet, Opus and Fable reliability over many turns.
- **Orchestrator-worker.** Early testers report good results with Fable orchestrating. Fable delegates readily, so check which model its subagents run on. Teams buy speed, not quality per token (rule 8). (A)

## Sources (all read 2026-11-14)

**Anthropic**
- [Claude Fable 5.2 & Claude Mythos 5.2 System Card](https://assets.claude.com/27d60918d218125e7504bc7354c4b4626ec56b11.pdf) (264 pp.). I read the capability chapter (pp. 207–243) and the research-weakness passage (pp. 34–35). The alignment, welfare and cyber chapters were skimmed by search only.
- [Effort documentation](https://platform.claude.com/docs/en/build-with-claude/effort)
- [Fable page](https://www.anthropic.com/claude/fable), 2026-11-09
- [Help center: Claude Fable models on your plan](https://support.claude.com/en/articles/15424964-claude-fable-models-on-your-plan)
- [Claude Code model config](https://code.claude.com/docs/en/model-config)
- [Claude Code subagents](https://code.claude.com/docs/en/sub-agents) (first 100k characters)
- `claude-api` skill bundled with Claude Code

**Independent**
- [Moe Lueker](https://moelueker.com/blog/claude-fable-5-2-vs-opus-5-5), 2026-11-09
- [ContextBolt](https://contextbolt.com/blog/fable-vs-opus/), 2026-11-09. Three small jobs at medium. The author sells a product.
- [Atomic Agent on Fable 5.2](https://atomicagent.io/blog/claude-fable-5-2/), 2026-11-10
- [Atomic Agent on Sonnet 5.5](https://atomicagent.io/blog/claude-sonnet-5-5/), 2026-09-29
- [Matt Shumer](https://somethingbig.ai/fable-5-2-review), 2026-11-09
- [Scale My Vibe](https://scalemyvibe.dev/blog/fable-5-2-initial-thoughts-and-prompting-advice/), 2026-11-10
- [Max Quimby](https://dev.to/max_quimby/fable-52-vs-opus-55-when-to-use-which-4nn5), 2026-11-12
- [eval-forge](https://github.com/eval-forge/opus-v-fable), undated
- [João Queirós on Pat Simmons](https://www.ai.joaoqueiros.com/blog/pat-simmons-fable-5-2-three-builds-prompts-cost-review), 2026-11-10
- [AI Fire](https://www.aifire.co/p/fable-5-2-vs-opus-5-5-tested-in-3-surprisingly-close-builds), 2026-11-11
- [tokn.watch](https://tokn.watch/blog/claude-weekly-limit/), 2026-09-19
- Stefan 3D AI, "Fable 5.2 tests", 2026-11-10: the results zip the user downloaded (16 GB; I read its `index.html` and the 11 `compare.html` pages, not the films). Thread: https://x.com/Stefan_3D_AI/status/2120531902826525019
- Search snippets only, not read: goremy.ai, Memeburn, DataCamp, callmissed.com, useaxentix.com

**"Some guy's blog":** no single definitive post found. The closest matches are Matt Shumer's review and Moe Lueker's post on effort levels.

## Open questions

- No head-to-head on design decisions, test writing, data wrangling, code review or creative writing.
- No run of Haiku 5.5 against Sonnet on long coding tasks.
- Per-model weekly burn rates are not published.
- Only one rubric-scored game test, with one run per entry.
- All visual and 3D head-to-heads ran at max effort or didn't report effort. Whether Fable keeps its visual edge at medium or high is unknown.
- Whether Claude Code shows the model its remaining context, which matters for Fable's ProgramBench failure mode.
