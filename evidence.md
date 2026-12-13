# Model selection evidence · 12 December 2026

Open this for an explanation or an update. The short [guide](SKILL.md) is a starting policy for interactive, subscription-backed work. Benchmark costs below are published API estimates. Subscription usage, context occupancy, latency and answer quality are separate quantities. An extra review is worthwhile when it produces a verifiable improvement.

## Available choices

Use the live client catalog and honor the requested provider. These are model IDs to look for, not guaranteed entitlements. Pin a supported effort when comparing models. In T3 the option keys observed were `reasoningEffort` for Codex, `effort` for Claude and `thought_level` for Antigravity. Verify the current keys before launching. A worker that lacks the necessary files or tools cannot replace a worker that has them.

- **OpenAI** — `gpt-6.3-astra`, `gpt-6.2-sol`. The [Astra API](https://developers.openai.com/api/docs/models/gpt-6.3-astra) accepts low, medium, high, xhigh and max. [Persistent reasoning](https://developers.openai.com/api/docs/guides/persistent-reasoning) is a separate mode. Use a measurable goal, stopping rule and budget. Don't pass Persistent or Ultra as a portable worker effort. The CLI advertised Sol 6.2 even when a T3 manifest listed 6.1. If Sol is missing, Opus medium is a reasonable alternative for routine patches.
- **Anthropic** — `claude-opus-5-5`, `claude-fable-5-2`, `claude-sonnet-5-5`, `claude-haiku-5-5`. Check [effort support](https://platform.claude.com/docs/en/build-with-claude/effort) and [Fable access](https://support.claude.com/en/articles/15424964-claude-fable-models-on-your-plan). Start with Opus high if Fable is unavailable and the user left the choice open. Sonnet medium is a useful worker for a written spec with acceptance tests. Raise Haiku from low to medium when it needs to use tools.
- **Google** — `gemini-4-neon`, `gemini-4-hydrogen`. T3 selects effort separately. The standalone CLI can combine name and effort, e.g. `gemini-4-neon-high`. [Antigravity models](https://antigravity.google/docs/models/) and the CLI list support low through xhigh on both. Hydrogen medium fits repeatable extraction, high fits bounded tool workflows. Carbon has no default assignment. Its high setting offers no reliable edge over Neon high in the coding comparisons below.

## When the choice is close

- **Claude.** Give Fable the goal, constraints and acceptance check. Ask for runnable evidence and outstanding risks. For weakly tested changes, use Opus high to trace edge cases before raising effort. Check [Fable plan access](https://support.claude.com/en/articles/15424964-claude-fable-models-on-your-plan). On Max and Ultra, Fable can use up to half the shared weekly allowance. Check remaining usage before long runs or parallel reviews.
- **Gemini.** For a multi-file edit, give Neon a concise contract and ask it to trace affected callers, run the relevant tests and inspect the diff. If it missed a consumer, supply the missing check or use a fresh Opus high review. For tuning, specify what must stay correct, how to measure improvement and when to stop.
- **Codex.** Ask for blockers and untested assumptions. Use Astra low for a simple follow-up if available, medium for a bounded port with checks, high for cross-service changes and xhigh for a stubborn bounded problem. Compare max against an extra verification pass. For metered [Astra API](https://developers.openai.com/api/docs/models/gpt-6.3-astra) requests above 272,000 input tokens, long-context rates apply to the whole request. Check current terms separately for subscriptions.
- **Creative work.** For art direction try Fable high with a reference. For implementation use Astra high and inspect a rendered result at the intended size. Check controls and frame times for games. For video, give the model the source audio, storyboard, generation budget and target device. Check sync and readability on a rendered preview. Publishing needs separate authorization. For voice-sensitive revisions, compare a short sample before raising Opus to high.
- **Parallel reviews.** Assign independent risks or hypotheses. Each worker reads its own input and uses its provider's allowance. The parent's window carries the brief, returned messages and anything it reopens. Compare total usage, elapsed time and distinct verified findings. See [Codex subagents](https://developers.openai.com/codex/subagents/) and [Claude subagents](https://code.claude.com/docs/en/sub-agents).

## How much thinking to buy

**Astra.** The [Artificial Analysis model page](https://artificialanalysis.ai/models/gpt-6-3-astra) and [v5.0.2 methodology](https://artificialanalysis.ai/methodology/intelligence-benchmarking) explain the composite. The [effort-by-effort readout](https://agentspulse.github.io/tutorials/gpt-6-3-astra-cost/) is a secondary transcription of the AA charts. Values are a snapshot. Dollar figures are mean composite task cost. The terminal and repository columns are scores on individual evaluations.

| Effort | Index, rounded | USD/task | Terminal-Bench 4.1 | FrontierCode-AA 2.0 |
| --- | ---: | ---: | ---: | ---: |
| Low | 43 | 0.39 | 48.5% | 23.3% |
| Medium | 57 | 1.01 | 60.6% | 44.8% |
| High | 61 | 1.95 | 64.1% | 45.0% |
| Xhigh | 62 | 2.74 | 66.7% | 44.6% |
| Max | 64 | 6.13 | 66.2% | 48.4% |

Medium delivers the biggest observed improvement over the preceding step. High is a reasonable choice when integration errors are costly. Xhigh can help terminal work. Max bought more on one repository suite and little on another. [OpenAI’s launch results](https://openai.com/index/introducing-gpt-6-3-astra/) use different snapshots and settings. Keep the tables separate. A [single-user Codex allowance test with replies](https://www.reddit.com/r/codex/comments/1yj0nph/i_tested_astra_63_vs_sol_62_at_medium_thinking/) also illustrates why a lower token count need not imply a smaller plan deduction. Percentage readings on a short run are noisy.

## Effort changes the ranking

[Cognition FrontierCode 2.0](https://cognition.com/frontiercode), 11 December update, all reasoning levels. Each cell is **weighted score percent / mean USD per rollout**, rounded from the published leaderboard data. Blocking failures score zero. Claude, Gemini and GPT use Claude Code, Antigravity CLI and Codex respectively. These figures measure the combination of model and harness. Costs use the benchmark's API price assumptions and do not predict subscription quota.

| Model | Low | Medium | High | Xhigh | Max |
| --- | ---: | ---: | ---: | ---: | ---: |
| Fable 5.2 | 35.3 / 2.62 | 38.8 / 3.10 | 46.2 / 8.40 | 50.2 / 17.73 | 48.2 / 55.87 |
| Opus 5.5 | 14.9 / 0.75 | 31.4 / 1.70 | 36.3 / 2.42 | 44.7 / 5.18 | 47.3 / 12.82 |
| Sonnet 5.5 | 9.7 / 0.37 | 15.0 / 0.48 | 23.0 / 1.07 | 36.5 / 3.32 | 42.2 / 19.94 |
| Haiku 5.5 | 10.6 / 0.07 | 14.1 / 0.10 | 19.3 / 0.14 | 22.9 / 0.23 | 28.9 / 0.37 |
| Gemini 4 Neon | 27.4 / 0.96 | 38.2 / 2.17 | 46.2 / 4.38 | 44.8 / 7.67 | — |
| Gemini 4 Hydrogen | 10.5 / 0.35 | 28.2 / 0.90 | 38.2 / 2.40 | 38.9 / 4.95 | — |
| Gemini 4 Carbon | 31.5 / 7.72 | 40.9 / 4.49 | 42.6 / 5.06 | — | — |
| GPT-6.3 Astra | 18.3 / 0.74 | 35.3 / 1.34 | 39.3 / 2.22 | 43.9 / 2.89 | 44.1 / 4.56 |
| GPT-6.2 Sol | 33.1 / 0.40 | 38.3 / 0.69 | 39.7 / 0.88 | 39.8 / 0.98 | 43.8 / 1.29 |

[Cognition's methodology](https://cognition.com/frontiercode) distinguishes this score from pass rate. Small gaps without uncertainty estimates are weak evidence. In particular, the observed differences between Astra xhigh and max, and between Hydrogen high and xhigh, offer little basis for a blanket escalation.

[CursorBench 4.1](https://cursor.com/evals), 18 November update, evaluates ambiguous multi-file tasks in Cursor. Neon low, medium, high and xhigh scored 45.5, 57.7, 63.7 and 65.4%. High to xhigh raised cost from $6.54 to $10.67. Fable high, xhigh and max scored 56.5, 58.8 and 61.3%, costing $10.51, $17.84 and $48.11. Both models improve at the last step here and regress on FrontierCode. CursorBench's displayed Astra results in this snapshot are for 6.2. Never transfer them to 6.3.

[Anthropic's Fable system card](https://assets.claude.com/27d60918d218125e7504bc7354c4b4626ec56b11.pdf), November, §§8.4, 8.8, 8.10.1, reports earlier numbers. On FrontierCode 22 of 660 max attempts timed out. On ProgramBench, adding a remaining-context count after each step moved Fable from 85.6 to 91.6%, while Opus went from 91.2 to 91.1%. T3's visible context gauge helps the user monitor this. It does not establish that the model receives the same feedback.

## Where the task matters more than the leaderboard

**Fixes with tests.** On [Anthropic's 463-problem offline subset](https://platform.claude.com/docs/en/about-claude/models/optimizing-for-cost-and-intelligence), Opus medium, high and xhigh solved 93.1, 95.5 and 96.5% at $0.22, $0.30 and $0.75 per solve. Fable high reached 96.3% at $1.39. On a related SWE-bench Pro subset, a simulated Opus low attempt followed by high only on failures cost about $0.17 per task versus $0.29 for all-high. The verifier was the benchmark's own test suite. This strategy is useful when failures are observable and reruns are safe. Open-ended planning, subjective writing and irreversible changes do not have that property. [Braintrust's three real PRs](https://www.braintrust.dev/evals/fable-52-vs-gpt-62-coding-agents) also show how a smaller model can clear bounded tasks at lower cost. Three tasks are insufficient for a general ranking.

**Long inputs and tools.** [Google's Neon evaluation](https://storage.googleapis.com/deepmind-media/gemini/gemini_4_neon_model_evaluation.pdf#page=6) reports 95.2 versus Opus's 66.8 F1 on GraphWalks breadth-first search at 256K–1M tokens. This measures structured retrieval. Test a real synthesis against original documents. On SWE-sweep, Neon scored 39.0% using its native harness with subagent capability and 12.8% in mini-SWE. Google normally used highest thinking, with exceptions and external comparator results. [Zapier's 657-task AutomationBench](https://zapier.com/benchmarks/gemini-neon-4-report) found Neon at 49.6/53.3/54.3/56.3% from low through xhigh. High beat Carbon high's 53.9% in that evaluation. Xhigh took 106.3 tool calls per task versus 57.6 at low. This favors medium or high for ordinary tool work. Carbon remains a specialist alternative without a distinct default role here.

**Worker selection.** [Google's Hydrogen evaluation](https://storage.googleapis.com/deepmind-media/gemini/gemini_4_hydrogen_model_evaluation.pdf#page=4) shows Hydrogen beating Sonnet on Agents’ Last Exam 71.6 to 60.4%, while Sonnet leads on Terminal-Bench 4.1, 63.9 to 57.0%, and offline OSWorld, 83.9 to 77.6%. Harnesses and comparator sources differ. [Anthropic's guidance](https://platform.claude.com/docs/en/build-with-claude/effort) warns that Haiku low can skip checks on long agent prompts and recommends Sonnet medium for defined agent work. Test the actual tool path before assigning computer use.

**Code review.** [CodeRabbit's December 11 Astra evaluation](https://www.coderabbit.ai/blog/gpt-6-3-astra-code-review) tested 6.3 medium twice against 69 known bugs, averaging 68.8% recall and 31.5% precision against those labels. The pipeline could still complete with gaps. [Fable](https://www.coderabbit.ai/blog/fable-5-2-vs-gpt-6-2-astra-sol) caught 63–66 of 81 issues on one set and 49–54 of 85 on another. [Opus](https://www.coderabbit.ai/blog/opus-5-5-model-review) Standard and Max are multi-stage pipeline configurations. Different PRs and settings prevent a direct ranking. An unmatched comment may still be valid. [Greptile's July study](https://www.greptile.com/blog/model-inversion) gives a rationale for trying a different model family on critical reviews, with older models and an automated judge. Ask for the failing case, location, impact and check, then verify it.

**Visual work and prose.** [Arena WebDev, December 10](https://arena.ai/leaderboard/code/webdev) placed Opus max and Fable xhigh first and second among human-ranked entries. Astra 6.3 max had an automated entry. [Moe Lueker's five blind design tests](https://moelueker.com/blog/gemini-4-neon-vs-opus-5-5-vs-gpt-6-2) favored Neon over Opus 180 to 164, with Neon xhigh versus Opus high, different clients and one attempt. [Eval Forge's six builds of one game](https://github.com/eval-forge/opus-v-fable/blob/main/index.html) put Fable xhigh first in hands-on play while Opus max led the rubric. [Arena Creative Writing, November 22](https://arena.ai/leaderboard/chat/text/creative-writing) placed Fable max, Opus high and Neon xhigh in its top five. Neither maximal effort nor any single voice follows from these results. Compare drafts against the intended audience.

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
- [Lech Mazur’s matched story comparison](https://github.com/lechmazur/writing) placed Astra high first, with overlapping intervals for the previous Astra. Model judges graded constrained fiction. For personal voice, supply a sample and compare a paragraph before scaling. Claude's lightweight CLI is also a practical choice when minimal coding context matters.
- [CodeRabbit’s medium-effort replay](https://www.coderabbit.ai/blog/gpt-6-3-astra-code-review) recovered 65.2% and 72.5% on two passes of the same 69 known issues. One pass can miss a defect. The 31.5% precision figure measures matches to labeled issues, not the proportion of true claims. An alternate reviewer is worth trying for consequential risks. Verify assumptions against the actual diff.

## How to update

Recheck the model IDs, release dates, effort options and task definitions. Keep per-attempt scores distinct from verified success, model preference and time spent. A different harness, prompt, test suite or retry policy can reverse a ranking. Prefer a small, blinded replay of current work when evidence disagrees. Record the effort, wall time, cached and new tokens, actual provider quota if available, failures and manual corrections.

Older OpenCode classifier experiments and superseded model tables remain in version history. They tested different tasks. Only promote a model into the short guide when it changes a recurring choice.
