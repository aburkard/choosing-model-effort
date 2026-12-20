# What changes the pick

Use this when a choice is close. These are starting judgments. Check the exact version, access and effort in the live catalog. For measured settings, see the [lookup](benchmarks/guide.md). The [field notes](evidence.md) separate practitioner impressions from tests.

## Fit the harness first

Observed worker IDs include `gpt-6.3-astra`, `gpt-6.2-sol`, `claude-fable-5-2`, `claude-opus-5-5`, `claude-sonnet-5-5`, `claude-haiku-5-5`, `gemini-4-neon`, `gemini-4-hydrogen` and `gemini-4-carbon`. In T3 pass effort separately.

- T3's observed worker options are `reasoningEffort` for Codex, `effort` for Claude Code and `thought_level` for Antigravity. Select the provider instance as well as the model. Opus through Antigravity may have a different ceiling, tool set and quota pool from native Claude.
- For research, check retrieval on one representative source. Prefer the route that can open and cite the actual material. With equivalent access, try Neon for large citation sets and Astra for targeted follow-ups. Search summaries alone cannot verify a quote. In local tests Codex could access some public Reddit replies that other tools missed. Recheck access as providers change.
- For computer use, confirm the right browser session and interaction tools. For spreadsheets, check actual formula and recalculation support. For ML, check runtime, data, accelerator access and ability to execute the evaluation. Let execution access decide the shortlist.
- For a long run, favor an agent that can execute and check each milestone. If useful context is expensive to recreate, stay with the current session. For independent review, provide the patch and contract without the author's conclusion. Request the location, impact and failing case. Stop after verification if no substantiated issue remains. Change family when it broadens coverage, especially for a consequential assumption.

## Effort by model

| Model | Use less when… | Spend more when… | Where to stop |
|---|---|---|---|
| Astra 6.3 | Low for a direct follow-up, medium for bounded implementation | High for integration, xhigh for a stubborn algorithm or tricky terminal work | Max for a specific hard target. AA terminal scores flatten after xhigh while CursorBench still improves. |
| Sol 6.2 | Low for a simple transform, medium for tested repeated patches | High if more constraints interact | Compare with Astra medium before xhigh. Sol max scores higher on native FrontierCode but takes longer on the AA index. |
| Opus 5.5 | Medium for voice, fixes and rapid feedback | High for edge cases, xhigh for a subtle missed dependency | Try a focused check before max. Subjective writing benefits from a sample more reliably than extra reasoning. |
| Fable 5.2 | Medium for constrained ideation | High for independent design, xhigh for a difficult architecture with a way to judge proposals | Max has mixed returns. Check both Fable and shared allowance. |
| Sonnet 5.5 | Medium for precise, bounded specs | High for branching tool workflows | If it needs repeated supervision, compare Opus medium before raising effort again. |
| Haiku 5.5 | Low for a short, deterministic transform | Medium when tools or multiple instructions matter | Upgrade the model if it skips validation or drops instructions. |
| Neon 4 | Medium for bounded synthesis or edits | High for scattered evidence, optimization loops or many callers | Trial xhigh only on a concrete gap. FrontierCode and CursorBench disagree on its value. |
| Hydrogen 4 | Medium for repeatable extraction | High for tool-heavy execution | For difficult cross-file reasoning compare Neon before xhigh. |
| Carbon 4 | No default assignment | Trial high for a terminal task with a local baseline | Its AA terminal score is competitive but general speed and coding results give little reason for routine use. |

[Persistent](https://developers.openai.com/api/docs/guides/persistent-reasoning) is for sustained measurable work with a budget and stop condition. T3 listing Ultra or [Ultrathink](https://code.claude.com/docs/en/model-config#use-ultrathink-for-one-off-deep-reasoning) does not make them equivalent across harnesses. Verify effective behavior before use. No routine promotion without matched evidence.

## Creative decisions

Distinguish the brief, the implementation and the result. These are alternatives for a given stage, not a recipe to launch several workers.

- **Games** — Fable for unexplored mechanics, Opus for keeping a multi-step build coherent, Astra for a playable prototype or engine port. Test controls, frame pacing and whether the loop is worth repeating. A polished screenshot misses all three.
- **Blender** — For iterative scene work, start with Opus if it has a good local track record. Astra is a strong candidate for scripted geometry, cameras and transforms. Require access to actual renders before relying on visual feedback. Compare the same camera and frame, including orientation and occlusion.
- **Music and video** — Fable for story or shot selection. Astra for coded animation, technical assembly and sync when it can inspect the source. Check beats against timestamps and preview a short rendered section with sound. Native audio support in an API doesn't guarantee the worker can hear the file.
- **UI and prose** — For originality, use a reference and ask for distinct concepts. For a tight spec choose on fidelity. Compare one screen at target size or a paragraph against the author's voice before paying for a long revision.

## Retry and cost

When a tool fails, fix access or change harness. When evidence is missing, obtain the trace or failing case. When an approach misses a known constraint, raise effort once or try a different model with the failing check. If the problem is uncertain taste, get feedback on a small sample.

Use elapsed time through verification for interactive work. For parallel runs, measure time until the last necessary result and total consumption across workers. Their contexts are separate, but a shared allowance can drain together. Avoid launching a whole batch against a narrow remaining margin. Refresh before another wave if the earlier reading may no longer apply. Never use nominal API price to infer plan deductions.
