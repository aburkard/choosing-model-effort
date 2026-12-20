# How to weigh the evidence

Baseline reviewed 13 December 2026. Later updates are dated below.

Use the [short guide](SKILL.md) for a pick. Open [model notes](models.md) for effort and harness differences or [benchmark lookup](benchmarks/guide.md) for scores, cost, time and Pareto comparisons. Recommendations are for subscription-backed work.

## Which result should change a decision?

1. **Closest evidence** — repeated work on the same task, harness and effort with a meaningful verifier. Prefer a track record on your actual work over a generic ranking.
2. **Comparable measurement** — a matched task benchmark helps shortlist candidates. Check what counts as success, tool access, reasoning setting, version and run variance. Different effort settings and harnesses can reverse rankings.
3. **Field judgment** — a skilled practitioner's example can be more relevant to taste, persistence and collaboration than a composite. Record who saw what, where it failed and what would reverse the recommendation. A † in the short guide marks a judgment where direct comparative evidence is thin.

### What to look up

| Question | Signal | Main caveat |
|---|---|---|
| How far does more effort go? | [Artificial Analysis](https://artificialanalysis.ai/leaderboards/models) score versus cost or estimated time at each setting | Composite, rounded and sensitive to task mix. A cheap API run can draw heavily on a plan. |
| Who can change a difficult repo? | [FrontierCode](https://cognition.com/frontiercode) with native agents, [CursorBench](https://cursor.com/evals) within Cursor, AA Terminal-Bench for shell work | Harness, scoring and retry rules differ. Keep the three rankings separate. |
| Can it complete this specific workflow? | Vals, Plotly, Autosheet, FrontierCutBench and Blender tests below | Check the exact tools and model version. A different interface can matter more than the model. |
| Will people like the result? | Blind preference boards, practitioner demos and a small local sample | Looks, functional quality and maintainability need separate verdicts. |
| Can it work unattended? | [METR time horizons](https://metr.org/time-horizons/) and local milestone completion | METR reports task length in human-expert time at a given reliability, not how long a particular agent runs. |

[Practitioners comparing coding effort](https://www.reddit.com/r/codex/comments/1w9s9ob/which_coding_benchmark_can_still_be_trusted_where/) use AA's cost view but also recommend replaying closed tickets to catch regressions. [OpenAI's SWE-bench Verified audit](https://openai.com/index/why-we-no-longer-evaluate-swe-bench-verified/) describes contamination and flawed tests. Avoid relying on mature public pass rates alone. There is no universal ordering.

## What changes with effort

- **Cost and speed.** [AA's Astra and Sol table](https://artificialanalysis.ai/models/comparisons/gpt-6-3-astra-vs-gpt-6-2-sol) puts Astra medium and Sol max at 54 points each on v5.1 (20 December 2026). Astra takes an estimated 3.0 minutes per task at $1.20 versus 11.4 minutes at $1.14 for Sol. On native FrontierCode, Sol max instead scores 43.76% versus Astra medium's 35.30%. Optimize for the job.
- **Extra reasoning.** [Neon high to xhigh](https://cursor.com/evals) rises from 63.7 to 65.4% in Cursor, but drops from 46.24 to 44.83% on [native FrontierCode](https://cognition.com/frontiercode). Fable xhigh to max similarly rises in Cursor and declines on FrontierCode. Both cost more in each suite. For Astra 6.3, Cursor now reports 56.5/62.1/64.4/67.7% from medium through max. Do not mix in 6.2 scores.
- **Measurement.** The [Astra launch](https://openai.com/index/introducing-gpt-6-3-astra/) and AA have different settings and snapshots. A [single-user subscription comparison](https://www.reddit.com/r/codex/comments/1yj0nph/i_tested_astra_63_vs_sol_62_at_medium_thinking/) illustrates why token count alone cannot estimate allowance. Small percentage changes are noisy.

[Anthropic's Fable system card](https://assets.claude.com/27d60918d218125e7504bc7354c4b4626ec56b11.pdf), November, §§8.4, 8.8, 8.10.1, reports earlier numbers. On FrontierCode 22 of 660 max attempts timed out. On ProgramBench, adding a remaining-context count after each step moved Fable from 85.6 to 91.6%, while Opus went from 91.2 to 91.1%. T3's visible context gauge helps the user monitor this. It does not establish that the model receives the same feedback.

## Where the task matters more than the leaderboard

**Fixes with tests.** On [Anthropic's 463-problem offline subset](https://platform.claude.com/docs/en/about-claude/models/optimizing-for-cost-and-intelligence), Opus medium, high and xhigh solved 93.1, 95.5 and 96.5% at $0.22, $0.30 and $0.75 per solve. Fable high reached 96.3% at $1.39. On a related SWE-bench Pro subset, a simulated Opus low attempt followed by high only on failures cost about $0.17 per task versus $0.29 for all-high. The verifier was the benchmark's own test suite. This strategy is useful when failures are observable and reruns are safe. Open-ended planning, subjective writing and irreversible changes do not have that property. [Braintrust's three real PRs](https://www.braintrust.dev/evals/fable-52-vs-gpt-62-coding-agents) also show how a smaller model can clear bounded tasks at lower cost. Three tasks are insufficient for a general ranking.

**Long inputs and tools.** [Google's Neon evaluation](https://storage.googleapis.com/deepmind-media/gemini/gemini_4_neon_model_evaluation.pdf#page=6) reports 95.2 versus Opus's 66.8 F1 on GraphWalks breadth-first search at 256K–1M tokens. Google used its highest thinking setting unless noted and listed no exception for GraphWalks. This measures structured retrieval. Test a real synthesis against original documents. On SWE-sweep, Neon scored 39.0% using its native harness with subagent capability and 12.8% in mini-SWE. Other models’ settings and harnesses varied.

**Reliable workflows.** [Zapier AutomationBench 1.5.3](https://zapier.com/benchmarks), checked 20 December 2026, counts a task only if it passes all five trials. Of 100 tasks, Neon xhigh passed 71 ($2.15 per task), Neon high 55 ($1.25), Helium xhigh 52 ($0.83) and Helium high 48 ($0.52). Costs use API list prices with caching. [Helium’s estimate](https://zapier.com/benchmarks/gemini-helium-report) used Hydrogen rates. Prefer Neon xhigh when inconsistent execution would be costly. Try Helium high when a supervisor can detect errors and retries are cheap. Even Neon xhigh missed the five-run bar on 29 tasks. Keep checks on side effects. AA’s weighted index and Zapier’s repeated trials answer different questions.

**Worker selection.** [Google's Hydrogen evaluation](https://storage.googleapis.com/deepmind-media/gemini/gemini_4_hydrogen_model_evaluation.pdf#page=4) shows Hydrogen beating Sonnet on Agents’ Last Exam 71.6 to 60.4%, while Sonnet leads on Terminal-Bench 4.1, 63.9 to 57.0%, and offline OSWorld, 83.9 to 77.6%. Harnesses and comparator sources differ. [Anthropic's guidance](https://platform.claude.com/docs/en/build-with-claude/effort) warns that Haiku low can skip checks on long agent prompts and recommends Sonnet medium for defined agent work. Test the actual tool path before assigning computer use.

**Code review.** [Kodus](https://codereviewbench.com/), checked 20 December 2026, compared 30 PRs with 250 labeled bugs in Balanced mode. Astra 6.3 had higher recall than Fable 5.2 (57.6% vs 45.2%), while Fable had higher precision (82.5% vs 74.2%). The [recall intervals overlap](https://codereviewbench.com/leaderboard). Kodus ran each model once per mode at vendor defaults. Opus helped label the PRs and judged matches. Balanced describes the pipeline, not reasoning effort. For costly misses, try Astra high and check coverage against the diff. [CodeRabbit](https://www.coderabbit.ai/blog/gpt-6-3-astra-code-review) saw incomplete responses at medium and completed reviews at high and xhigh. CodeRabbit reported 77.8–81.5% recall for Fable and 68.8% for Astra medium on different PRs or review configurations. These are not head-to-head results. [Greptile’s older study](https://www.greptile.com/blog/model-inversion) supports testing a different family for independence. Verify each finding.

**Design versus implementation.** On 18 December 2026, Fable 5.2 max led [Arena’s Visual Arts & Design index](https://arena.ai/leaderboard/agent/work/visual-arts-design). Its [session signals](https://arena.ai/blog/introducing-the-agent-arena-index) include completion and user feedback. Astra 6.3 max led [WebDev overall](https://arena.ai/leaderboard/code/webdev) and [reference-based WebDev](https://arena.ai/leaderboard/code/webdev/reference-based-design). Try Fable for distinct concepts and Astra to implement a reference. Those boards tested different tasks, and neither establishes high as the optimal effort. [Moe Lueker's five blind design tests](https://moelueker.com/blog/gemini-4-neon-vs-opus-5-5-vs-gpt-6-2) favored Neon over Opus 180 to 164, with Neon xhigh versus Opus high, different clients and one attempt. [Eval Forge's six builds of one game](https://github.com/eval-forge/opus-v-fable/blob/main/index.html) put Fable xhigh first in hands-on play while Opus max led the rubric.

**Writing.** On [Arena’s creative writing board, 17 December 2026](https://arena.ai/leaderboard/chat/text/creative-writing), Carbon high ranked first and Astra 6.3 max second with overlapping rank ranges. The votes measure reader preference across anonymous prompts. On [Mazur’s constrained stories](https://github.com/lechmazur/writing), checked 20 December, model judges put Astra 6.3 high first and Carbon high twentieth. For a known author, compare a blind sample against their own writing.

## Ambiguous work and evaluation

Checked 20 December 2026. [Every’s early testers](https://every.to/vibe-check/gpt-6-3) favored Fable 5.2 for developing a loose idea. [Mercor’s CoworkerBench](https://coworkerbench.mercor.com/results/) tests a different uncertainty, finding out what is needed and when to act in 100 simulated workplace tasks. Overall pass@1 was 71% for Astra 6.3 max, 62% for Neon xhigh and 57% for Fable 5.2 max. Starting at high is judgment. [Matt Shumer](https://somethingbig.ai/gpt-6-3-review) saw Astra share information inappropriately with outsiders. Verify recipients and authorization independently.

For a batch, verify objective requirements with code where possible. Blind the remaining comparisons, swap answer order and check agreement with a few human judgments before scaling. [MT-Bench, 2023](https://arxiv.org/abs/2306.05685) documents position bias and raises self-preference as a possibility. Changing model family is a practical precaution with no established best judge here.

## Research, spreadsheets and analytics

| Test | Observed outcome | How far it transfers |
|---|---|---|
| [Vals Legal Research v2](https://www.vals.ai/benchmarks/legal_research) | Carbon 63.94%, Neon 63.46%, Hydrogen 61.06%, Astra 58.17% | A case for Gemini with actual retrieval access. A private US legal workflow cannot settle general web quality. |
| [Vals Finance Agent v2.1](https://www.vals.ai/benchmarks/fabv2-1) | Fable 69.47%, Neon 68.56%, Opus 67.85%. Times 3m28s, 20m32s, 33m00s | Multi-tool research. Narrow score differences and a very different time ordering from AA. |
| [Vals Excel Modeling v1.1](https://www.vals.ai/benchmarks/emb-v1-1) | Astra 78.23%, Fable 77.38%, Neon 76.46%, Opus 75.84%, Hydrogen 75.80% | Complex financial formulas. Treat the leaders as close. Verify with changed inputs. |
| [AutosheetBench](https://autosheet.com/blog/gemini-4-neon-is-pretty-good-at-excel) | Same Excel add-in, 187 tasks. Opus medium 97.3%, Neon high 96.3%. Native Claude in Excel with Opus high scored 91.4%. | Vendor test. The difference across harnesses and settings exceeds the first two models' gap. |
| [Plotly DataAnalyticsBench, 18 December 2026](https://plotly.com/blog/gemini-helium-vs-gemini-4-neon/) | Helium, Hydrogen and Neon each solved 43/43. Median seconds per question were 24, 32 and 46. API costs per full run were $8.53, $6.36 and $17.03 respectively. | SQL and charts in Plotly Studio at provider defaults. Try Helium for speed or Hydrogen for cost. One warehouse with a ceiling effect gives little evidence about combining disparate sources. |

## Games, Blender and sound

Checked 20 December 2026. Live boards move and often omit effort. Compare within each test. Suggested high effort is judgment unless measured at high.

- **Playable games.** On [HTML single-prompt games](https://intelligence.ai/leaderboard/code/game-dev), Astra 6.3 max led at 1643, ahead of Fable 5.2 at 1498. [Agentic Three.js](https://intelligence.ai/leaderboard/code/agentic-game-dev) had Opus 5.5 high at 1408 in a different field. Neither result establishes the best game designer. [Shumer](https://somethingbig.ai/gpt-6-3-review), who develops 3D tools for the game platform Spawn, liked Opus coordinating Astra. [Dubovsky Labs](https://dubovskylabs.com/gta-benchmark/index.html) reported a playable open world with Opus 5.5 and no corrective implementation prompts. The Astra 6.3 run included 80 follow-ups. One project with unequal supervision is weak evidence for long builds.
- **Editable 3D.** [Refresh](https://www.refresh.dev/blog/blenderbench) tested **GPT-6 Astra**, an older version, against Opus 5.5. Astra scored higher on garment retopology and UVs (0.917 vs 0.735) and rigging (0.930 vs 0.623), just two tasks each. Opus led on three modeling and construction tasks (0.665 vs 0.516). [Shumer](https://somethingbig.ai/gpt-6-3-review) strongly favored Astra 6.3 for 3D. Treat mesh edits as a trial.
- **Rendered appearance.** On [BlenderBench AI, Full](https://blenderbench.realityreprojector.com/leaderboard), Astra 6.3 xhigh led at 2007 ±97 from 57 votes. Fable 5.2 high scored 1887 ±79. The 90% intervals overlap. The preliminary [Intelligence Blender board](https://intelligence.ai/leaderboard/code/blender) rated Astra 6.3 max 1617 vs Opus 5.5 max 1358. Render votes cannot establish mesh quality. In [Kingy’s trial](https://kingy.ai/blog/gpt-6-3-astra-blender-portrait-shot-test/), the brief left orientation open. Astra 6.3 scripts passed all 18 checks with camera rolls 180° apart.
- **Visual review.** [Agnify](https://blog.agnify.ai/gpt-6-3-astra-grounded-video-qa/) scored Astra 6.3 high and Neon at 0.623 and 0.622 HOTA over 300 grounded questions with a separate tracker. This tests object tracking. On [FrontierCutBench](https://lab.einsia.ai/frontiercutbench/) event extraction, Neon scored just 35.60/100 and Astra 33.95. Verify events on the source timeline.
- **Short films.** [AgenticVBench Pro](https://agenticvbench.com/leaderboard) used each agent’s highest reasoning setting. On 21 short films inside editing apps, Astra 6.3 max scored 0.34, Fable 5.2 scored 0.27 and Neon scored 0.13 against 1.0 for the released edit. Neon delivered 51% of app runs on time. On 12 tasks without an app, Neon and Astra tied at 0.41. [Shumer](https://somethingbig.ai/gpt-6-3-review) strongly preferred Fable’s cuts in a workflow tuned for Fable. Compare a scene before committing to a full cut.
- **Editing by task.** [FrontierCutBench](https://lab.einsia.ai/frontiercutbench/) tested 225 tasks. Astra 6.3 max in Codex scored 56.79 overall vs 55.87 for Neon xhigh in Antigravity. The gap widened when recreating motion graphics in code (94.61 vs 86.79). Neon beat Astra on interview fine cuts (55.69 vs 49.98). Manus 2.0 led that category at 57.25. These are system scores. Fable was absent. [Neon also judged interview cuts](https://arxiv.org/html/2612.29424). The authors found no sign of self-preference across tiers, a limited check.
- **Music and motion.** [Code to Video](https://intelligence.ai/leaderboard/code/code-to-video) rated Astra 6.3 max 1502 and Fable 5.2 1432. In FrontierCutBench’s music beat editing, Neon and Astra scored only 49.46 and 47.22. Neither test identifies the best composer or mixer.

## Practitioner disagreements worth testing locally

[Flavio Copes, updated December 6](https://flaviocopes.com/gemini-4-neon/) reported both Opus medium and Neon high passing all 16 hidden tests on a four-file fix. Opus took 50.5 seconds, Neon 228.1. Both scored 6/6 on a long synthesis, where Neon had the lower estimated cost. One run per condition leaves a large uncertainty. An [r/ClaudeCode comparison and replies](https://www.reddit.com/r/ClaudeCode/comments/1y4sq9x/opus_55_xhigh_vs_gemini_4_neon_real_use/) disagreed on test coverage and frontend cleanup. A [separate user’s telemetry](https://www.reddit.com/r/ClaudeAI/comments/1y63opq/claude_opus_55_vs_gemini_4_neon_for_coding/) showed more searches by Opus, with self-selected tasks and handoffs. The actionable lesson is to check callers and tests on cross-file edits regardless of model. [Agent Duel](https://agentduel.com/leaderboard) showed overlapping 95% intervals for Neon, Fable and Opus on December 12 Pacific time. Preference scores do not establish correctness.


## Astra field evidence and limits

[Theo’s 22:56 video](https://x.com/theo/status/2131469258349818179) was recorded during early access. It is a single developer's evidence, useful for T3 workflows. The high and xhigh comparisons shown are not a complete sweep. The task defaults in the guide are recommendations based on multiple sources.

| Where | Observation | What to try |
| --- | --- | --- |
| 00:00–04:30 and 13:55–17:05 | Playable 3D scenes and multi-engine ports followed a series of prompts. Audio and animation still needed work. | Start with Astra high for a port. Compare actual behavior, frame times, controls and visual output. |
| 04:30–07:23 | Astra did well on custom evaluations but offered plausible low-value findings in review loops. | Separate implementation from critique. Require a repro and stop cyclic reviews. |
| 07:23–10:12 and 17:05–20:26 | Strong SVG and visual composition, responsive writing edits, recurring design motifs. Some examples used a taste skill. | Ask for distinct concepts, use references and check ordinary states such as alignment, empty lists and errors. |
| 10:12–13:55 | Four first-pass runs per model. The on-screen total was 87 minutes for Astra, 179 each for Opus and Fable, 219 for Neon. A second pass after peer feedback helped three models on average, but Opus declined slightly and individual results reversed. | Use elapsed time and cost through verification. A small, mixed-effort model-graded sample cannot establish a general winner. |
| 20:26–22:56 | Neon continued toward a code reduction target after Astra stopped. The graphic shows cumulative deletion moving from 9.50% to 34.97%. Theo also preferred Neon for performance work. | Try Neon for a sustained optimization experiment. This was a handoff and the metric was lines removed. It establishes neither a runtime speedup nor an equal-start comparison. |

**What held up elsewhere**

- [Every's early-access team](https://every.to/vibe-check/gpt-6-3) also liked Astra for 3D, animation and collaborative prose. They preferred Fable for independently expanding an under-specified idea. That disagreement is the reason to split design exploration from implementation.
- [Vals Code Migration 1.1](https://www.vals.ai/benchmarks/code-migration-v1-1) uses the Pi harness and hidden tests. Its snapshot put Astra at 91.83%, Sonnet at 86.88% and Fable at 83.27%. The [OpenAI comparison](https://openai.com/index/introducing-gpt-6-3-astra/) reports 89.6% for Astra and 85.8% for Fable. Both support trying Astra. The numbers do not transfer to an untested game engine or project.
- [OpenAI’s design evaluation](https://openai.com/index/introducing-gpt-6-3-astra/) compares Astra with its predecessor on 855 website prompts. It does not rank Astra against Opus or Neon. An [illustrated user comparison](https://www.reddit.com/r/GeminiAI/comments/1yjhjsr/tested_gemini_4_neon_against_gpt_63_astra/) favored Astra medium over Neon high for one scene. [Other users](https://www.reddit.com/r/codex/comments/1yirc64/sam_altman_gpt63_astra_is_here_please_forgive_us/) reported spacing errors and missed frame drops. Verify the build on the target device.

## Gemini Helium

[Google began rolling out Helium on 18 December 2026](https://antigravity.google/blog/gemini-helium-in-google-antigravity/) with low, medium, high and xhigh in Antigravity. The [Gemini API](https://aistudio.google.com/docs/changelog#12-18-2026) calls it `gemini-helium`, defaults to high and also offers minimal. The [20 December snapshot](benchmarks/guide.md) includes all five API efforts on AA and CursorBench, and low through xhigh on FrontierCode.

On the [Artificial Analysis Coding Agent Index v2.1](https://artificialanalysis.ai/agents/coding-agents/comparisons/antigravity-cli-vs-codex) in Antigravity CLI, checked 20 December 2026, Helium scored 34 at medium and 47 at high. High took 13.8 minutes per task. Helium xhigh matched Hydrogen high at 50 in 15.7 versus 19.8 minutes. Try Helium on a bounded patch with tests and compare time through review. API costs cannot predict plan usage.

[One builder](https://www.reddit.com/r/google_antigravity/comments/1ypfqip/gemini_helium_is_ridiculously_fast_without_drop/) preferred Helium’s portfolio design to Hydrogen’s but found a watch color that hid the dial. [Another tester](https://www.reddit.com/r/GeminiAI/comments/1you808/early_handson_with_gemini_helium_dec_18_low_quota/) found Helium slightly slower than Hydrogen in a short Antigravity trial. Check interactive states and timing in your own client before switching.

## Recheck after a release

Follow the [refresh process](benchmarks/guide.md#automatic-updates) and [local replay](evals/replay.md). A measured advantage on one task is a reason to try a new setting there. Promote it to the short guide when it changes a recurring decision. Leave superseded results in Git.
