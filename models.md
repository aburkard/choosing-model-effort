# What changes the pick

Use this when a choice is close. These are starting judgments. Check the exact version, access and effort in the live catalog. For measured settings, see the [lookup](benchmarks/guide.md). The [field notes](evidence.md) separate practitioner impressions from tests.

## Fit the harness first

Observed worker IDs include `gpt-6.3-astra`, `gpt-6.2-sol`, `claude-fable-5-2`, `claude-opus-5-6`, `claude-sonnet-5-6`, `claude-haiku-5-5`, `gemini-4-neon`, `gemini-4-hydrogen`, `gemini-4-carbon` and `gemini-helium`. In T3 pass effort separately.

- T3's observed worker options are `reasoningEffort` for Codex, `effort` for Claude Code and `thought_level` for Antigravity. Select the provider instance as well as the model. Opus through Antigravity may have a different ceiling, tool set and quota pool from native Claude.
- For research, check retrieval on one representative source. Prefer the route that can open and cite the actual material. With equivalent access, try Neon for large citation sets and Astra for targeted follow-ups. Search summaries alone cannot verify a quote. In local tests Codex could access some public Reddit replies that other tools missed. Recheck access as providers change.
- For computer use, confirm the right browser session and interaction tools. For spreadsheets, check actual formula and recalculation support. For ML, check runtime, data, accelerator access and ability to execute the evaluation. Let execution access decide the shortlist.
- For a long run, favor an agent that can execute and check each milestone. If useful context is expensive to recreate, stay with the current session. For independent review, provide the patch and contract without the author's conclusion. Request the location, impact and failing case. Stop after verification if no substantiated issue remains. Change family when it broadens coverage, especially for a consequential assumption.

## LLM research

Classify the work by the change being tested. [Anthropic’s safeguards and the limits of the evidence](evidence.md#llm-research-safeguards) apply even to small experiments.

- **Developing pretraining techniques.** For new LLM data mixtures, tokenizer designs, architectures, optimizers or scaling experiments, start with Astra high if available and permitted. This is a judgment about continuity and research fit. Verify a known result under the same compute budget first. For a Claude-only comparison, use Opus 5.5 as a disclosed baseline if allowed. Respect model pins.
- **Developing ML kernels.** Both 5.6 models have targeted knowledge limits. The classifier generally leaves standard hardware work alone. Both can block kernel development for certain nonstandard accelerators. For ordinary profiling and implementation, choose by tool access and validate numerical parity and throughput on the target device.
- **Using or adapting a trained model.** For fine-tuning runs, RL evaluation or safety tests unrelated to pretraining, try Opus high for involved implementation, Sonnet medium for bounded harness edits. Separate a new training-method hypothesis from routine experiment plumbing. Verify a held-out metric and inspect failures. For RAG, prompts, inference integration, token counting, literature summaries or general ML, use the matching task row.

**If a safeguard triggers**, report the notice and check the actual model before attributing results. In Claude Code inspect the transcript and `/status`. A switch can persist. In an API client check refusal and fallback metadata. Record mixed runs separately. If a required model cannot finish, report that constraint. Raising effort cannot remove training limits or fix a block.

## Effort by model

Both 5.6 models default to medium with adaptive thinking always on. [Claude Code](https://code.claude.com/docs/en/model-config) recommends v2.1.354 or later. Verify the active version, model and effort, especially with org defaults, fast mode or delegated workers. For API runs, [budget for thinking](https://platform.claude.com/docs/en/build-with-claude/effort) before diagnosing a truncated or empty response as lack of capability. Retest settings carried over from 5.5.

| Model | Use less when… | Spend more when… | Where to stop |
|---|---|---|---|
| Astra 6.3 | Low for a direct follow-up, medium for bounded implementation | High for integration, xhigh for a stubborn algorithm or tricky terminal work | Max for a specific hard target. AA terminal scores flatten after xhigh while CursorBench still improves. |
| Sol 6.2 | Low for a simple transform, medium for tested repeated patches | High if more constraints interact | Compare with Astra medium before xhigh. Sol max scores higher on native FrontierCode but takes longer on the AA index. |
| Opus 5.6 | Medium for fixes, incident reconstruction or matching a voice. Low for quick experiments with tests. | High for long builds, analysis and review. Xhigh for difficult spatial work or a demonstrated coding miss. | Max for a measured benefit on hard reasoning or terminal tasks. For research, set a stopping condition to limit excess reading. |
| Fable 5.2 | Medium for constrained ideation | High for independent design, xhigh for a difficult architecture with a way to judge proposals | Max has mixed returns. Check both Fable and shared allowance. |
| Sonnet 5.6 | Low with a reliable external check. Medium for repeated patches, UI corrections or defined tool work. | High when changes interact or the agent must check its own work. | Compare Opus low or medium before Sonnet xhigh. Max barely moved native coding scores over xhigh. |
| Haiku 5.5 | Low for a short, deterministic transform | Medium when tools or multiple instructions matter | Upgrade the model if it skips validation or drops instructions. |
| Neon 4 | Medium for bounded synthesis or edits | High for scattered evidence, optimization loops or many callers | Try xhigh for repeatable multi-app workflows. FrontierCode and CursorBench disagree on coding gains. |
| Hydrogen 4 | Medium for repeatable extraction | High for tool-heavy execution | For difficult cross-file reasoning compare Neon before xhigh. |
| Carbon 4 | Trial a short passage first | High for open-ended prose in Arena’s preference test | For a constrained story, compare Astra high. |
| Helium | High for interactive SQL, supervised workflows and quick edits with tests | Try xhigh for higher reliability | For repeated multi-app work, compare Neon xhigh. |

[Persistent](https://developers.openai.com/api/docs/guides/persistent-reasoning) is for sustained measurable work with a budget and stop condition. T3 listing Ultra or [Ultrathink](https://code.claude.com/docs/en/model-config#use-ultrathink-for-one-off-deep-reasoning) does not make them equivalent across harnesses. Verify effective behavior before use. No routine promotion without matched evidence.

## Media inputs

Check the model **and** the current app, worker and tools. These are [documented input capabilities](evidence.md#media-support), checked 20 December 2026 and updated for Claude on 21 December. All listed models accept text and images. Audio means the model can hear the signal. A transcript preserves words but loses vocal delivery and background sound.

| Model | Video input | Audio input | What to check |
|---|---|---|---|
| Gemini 4 Neon, Carbon, Hydrogen and Gemini Helium | Native video, sampled | Native | Check whether the file viewer or attachment route accepts video. Verify time range, sampling rate and audio layer. |
| GPT-6.3 Astra | Native video tool requests timed frames and audio | Native | Look for a video reader in the active Codex session. Check which tracks arrived, even if the response includes timestamps. |
| GPT-6.2 Sol | No | No | Extract stills for composition or supply a transcript for wording. |
| Claude Fable 5.2, Opus 5.6, Sonnet 5.6 and Haiku 5.5 | No documented native input | No documented native input | Can operate editors and reason over images, transcripts or measurements. Dictation supplies text. |

**“Does this flow naturally?”** Start with a short section including both sides of a cut. Opening a player does not mean the worker saw playback. With sampled video, describe observed changes, name the intervals and tracks inspected and flag gaps. Recheck fast action at higher sampling rates. Leave the overall flow verdict to someone watching at normal speed with sound when relevant. With only stills or a transcript, limit feedback to composition or wording. Distinguish a silent source from missing audio access.

**“Is it in sync?”** Compare decoded frame timestamps and waveform onsets on the same timeline. Report the offset and precision. A model’s estimate by ear can be off even when it gets both tracks.

Check the returned media itself. Metadata, editor control and successful uploads alone are insufficient. Keep private media on approved routes. A file reader can upload local files. Preserve offline constraints and existing billing.

## Creative decisions

Choose for the hardest unresolved part. These are alternatives, with no need to launch multiple workers. An agent’s editing results say little about which image, video or audio generator to use.

| Decision | Starting point | Smallest useful check |
|---|---|---|
| Is a game fun? | Fable high for competing mechanics. Astra high to implement a playable loop. Opus high for integration across a long build. | Play through a choice, failure and restart. Check input lag and frame pacing separately from replay appeal. |
| What should a film feel like? | Fable high for treatments, scene beats and shot lists. For a script with many fixed plot constraints, try Astra high. | Compare two versions of one scene. Check character intent, screen direction and continuity. |
| Will the edit work? | Astra high for a finished sequence in an editor, Neon high for interview cuts. Check project access and [export review](#media-inputs) separately. | Replay the cut with handles on both sides. Check dialogue, eyelines, sync and dropped frames. |
| What happens when? | Astra high or Neon high with access to the required tracks. A transcript alone cannot verify visible action or sound. | Seek to each claimed time. Distinguish what is seen, heard and inferred. |
| Is the 3D asset usable? | Try Astra high for mesh edits, rigging or animation. The closest topology and rigging tests used an older Astra. Use Opus xhigh for reconstructing dimensioned parts. Test topology separately. | Reopen the file. Check topology, UVs and deformation at extreme poses. |
| Does the render read? | Astra high for staging, lighting and camera. Try xhigh for a stubborn reference mismatch. | Compare a frame at the same lens and pose. Check roll, shadows and occlusion, then scrub for flicker or sliding. |
| Does the sound fit? | Astra high for assembly from known cues. For scoring, sound design or mix quality, favor listening access and a short audition. No clear winner. | Listen across a transition. Check beat alignment, clipping and speech clarity separately from mood. |
| Does the writing land? | Carbon high for free prose, Astra high for interlocking constraints, Opus medium for a supplied voice. | Blind-read a paragraph against the reference. Score required facts and style separately. |

For a loose brief, vary one important choice in the sample. For example, try revealing a threat before or after the protagonist sees it. Carry the preferred decision into the build. [Evidence and limits](evidence.md#games-blender-and-sound).

## Retry and cost

When a tool fails, fix access or change harness. When evidence is missing, obtain the trace or failing case. When an approach misses a known constraint, raise effort once or try a different model with the failing check. If the problem is uncertain taste, get feedback on a small sample.

Use elapsed time through verification for interactive work. For parallel runs, measure time until the last necessary result and total consumption across workers. Their contexts are separate, but a shared allowance can drain together. Avoid launching a whole batch against a narrow remaining margin. Refresh before another wave if the earlier reading may no longer apply. Never use nominal API price to infer plan deductions.
