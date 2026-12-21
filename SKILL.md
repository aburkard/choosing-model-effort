---
name: choosing-model-effort
description: Match a task to the strengths of Codex, Claude and Gemini models. Choose reasoning effort for new work, workers and retries, then compare cost per task, speed and subscription limits.
---

# Choose a model and effort

Honor requested settings. If unavailable, report that and wait for a new choice. Keep a capable session with useful context. For new work, retries or authorized workers, check tool access, usable context, inputs and effort settings.

Lead with **model, effort and why it fits this task**. Cite one decisive result or say when it’s judgment. Name a fallback only if a constraint changes the pick.

## Match the task

Choose for the part that decides success. Start with the closest row. A more closely matched test or repeated local result can override it. † marks limited direct evidence. Treat effort as a recommendation. When quoting a result, give the tested effort if known. Never attribute it to a different setting.

Codex uses Astra 6.3 and Sol 6.2. Claude uses Opus and Sonnet 5.6, Fable 5.2 and Haiku 5.5. Check the [client version and active model](models.md#effort-by-model). Neon, Carbon and Hydrogen are Gemini 4. [Gemini Helium](evidence.md#gemini-helium) high is provisional for quick edits with tests.

**For LLM research**, check [what the experiment changes](models.md#llm-research) before using the coding or architecture rows. Opus 5.6 can fall back to 5.5 on pretraining. Sonnet 5.6 lacks that classifier. Both 5.6 models and Fable 5.2 have targeted training limits. Ordinary app work, retrieval and non-LLM ML keep their usual picks.

**If the brief is vague**, distinguish freedom from missing facts. For an open direction, try **Fable high** † and compare two contrasting sketches. For unclear requirements, ownership or approval, try **Astra high** † to [trace constraints](evidence.md#ambiguous-work-and-evaluation). Check available evidence first. State reversible assumptions and test a small step. Ask only when a consequential decision remains open. Never infer permission from ambiguity. Check authorization and content before sending anything externally.

### Tools and workflows

| Work | Start with | Why it fits | Alternatives |
|---|---|---|---|
| Extract, classify, scan short logs † | **Haiku medium** | Lightweight for short, checkable outputs. Sample exceptions. | Sol low, Hydrogen medium |
| Routine tool use with a precise spec † | **Hydrogen high** | Use for bounded steps with a verifier. Compare Sonnet low for cheap retries. | Sol medium, Sonnet low |
| Desktop work from screenshots † | **Sonnet medium** | At max it came close to Opus on offline OSWorld strict passes (56.1 vs 57.6%). Verify the final app state. | Opus high for spatial reasoning |
| Multi-app workflows that must work repeatedly | **Neon xhigh** | Passed 71/100 Zapier workflows five times each. Opus high passed 59 at under half the API cost per task. | Opus high, Helium xhigh |

### Engineering and review

| Work | Start with | Why it fits | Alternatives |
|---|---|---|---|
| Bounded fix or small feature | **Opus medium** | Scored 56.0 on native FrontierCode. Low through high were within half a point. Test before escalating. | Opus low with fast checks, Astra medium |
| Repetitive patches with tests | **Sonnet medium** | Native FrontierCode gave Sonnet 46.6 at $0.59 vs Sol medium’s 38.3 at $0.69. Try low with reliable tests. | Sol medium, Sonnet high |
| Difficult repository change in Claude Code † | **Opus high** | Use high for interacting constraints. Try xhigh on a failing case (57.6 on FrontierCode). Max brought no clear gain. | Opus medium, Sonnet high |
| Difficult implementation in Cursor | **Astra high** | At high, Astra scored 62.1 for $4.27 vs Neon’s 63.7 for $6.54. Astra max led at 67.7 when quality mattered most. | Neon high, Opus high |
| Diagnose a failed workflow or intermittent bug † | **Astra high** | Trace the first failed step. For rich incident logs, Opus medium did well on nine replays at Klarna. | Opus medium, Neon high |
| Migration or cross-service change | **Astra high** | Astra led Vals Code Migration. High is a judgment for changes spanning many callers. | Opus high, Neon high |
| Explore software architecture, challenge assumptions † | **Fable high** | Use Fable to develop competing designs from a loose brief. | Astra high, Neon high |
| Plan and coordinate a long build † | **Opus high** | Set milestones and test the integrated result. Check each handoff for missing constraints. | Astra high, Neon high |
| Tune against a repeatable benchmark † | **Neon high** | Neon persisted on a code reduction target. Verify gains against the actual metric. | Astra high, Opus high |
| Find as many bugs as possible in a PR | **Astra high** | Led Kodus on recall at vendor defaults. CodeRabbit saw complete runs at high. Verify each finding. | Fable high |
| Independent review of Codex changes † | **Opus high** | Switch families for a fresh critique. For Claude changes, try Astra. | Fable high, Neon high |

### Research and data

| Work | Start with | Why it fits | Alternatives |
|---|---|---|---|
| Trace dependencies across long inputs | **Neon high** | Neon scored 95.2 F1 on GraphWalks at its highest setting. Start at high and verify links in the source. | Astra high, Opus high |
| Synthesize many documents † | **Neon high** | Useful for scattered evidence. Check citations and contradictory passages separately. | Astra high, Opus high |
| Web research with citations † | **Astra medium** | Astra for focused follow-ups. Prefer Neon for many sources. Verify retrieval first. | Sonnet high, Neon high |
| Spreadsheet models and formulas | **Astra high** | Astra narrowly led Vals Excel Modeling. Effort is a judgment. Recalculate with changed inputs. | Fable high, Neon high |
| Interactive SQL analysis and charts | **Helium high** | Tied Neon and Hydrogen on Plotly’s exam with the fastest median of the three. Tested at provider defaults. | Hydrogen high for cost, Neon high |
| Synthesize messy data across many sources † | **Neon high** | Try for scattered evidence. Check missing data, coverage and seasonality. | Astra high, Fable high |
| Compare agent outputs or audit a batch † | **Opus high** | Use an independent critic for Astra outputs. [Calibrate the rubric](evidence.md#ambiguous-work-and-evaluation) on known cases. | Astra high for Claude outputs |
| Math, algorithms, non-LLM ML experiments † | **Astra high** | Led the tracked high settings on AA Terminal-Bench-Science. Rerun the experiment. | Opus high, Neon high |
| LLM pretraining, architecture or training-kernel research † | **Astra high** | Avoid assuming Claude’s coding gains transfer. Check the runtime and reproduce a baseline. No matched public winner established. | Neon high with the required tools |
| Fine-tuning, alignment evals or RL outside pretraining † | **Opus high** | For experiment code and debugging, verify one held-out result first. For novel training methods see [research limits](models.md#llm-research). | Astra high |
| Read dense charts and plots † | **Opus high** | Chartography at max rose from 77.8% to 92.0% with tools. Supply the image and check units and axes. | Sonnet medium for batches |

### Design, media and writing

**Check [media inputs](models.md#media-inputs) before choosing.** The listed Gemini models accept video and audio. Astra accepts audio directly. Its native video reader lets it see sampled frames and hear the soundtrack. Sol and Claude can use extracted stills, transcripts or measurements. Verify what the active worker actually receives. Isolated stills and transcripts cannot establish natural flow, delivery or sync. If the required input is missing, narrow the verdict or use another authorized route. For mixed briefs, [choose by stage](models.md#creative-decisions).

| Work | Start with | Why it fits | Alternatives |
|---|---|---|---|
| Explore game mechanics, film treatments or visual directions † | **Fable high** | Extrapolated from loose briefs. Compare two concepts before building. | Astra high, Neon high |
| Build UI or match a mockup | **Astra high** | Led the earlier Arena WebDev comparison at max. For repeated visual fixes try Sonnet medium with screenshot diffs. | Opus high, Sonnet medium |
| Reconstruct 3D parts from drawings | **Opus xhigh** | Matched Fable max with tools on BenchCAD at under a tenth of the cost. Check dimensions and fit. | Sonnet high, Opus max |
| Playable prototype, engine port, SVG or coded motion graphics | **Astra high** | Strong games and motion graphics replication at max. Check input and frame timing. | Opus high, Neon high |
| Edit meshes, UVs or rigs † | **Astra high** | An older Astra did well on a few related tasks. Reopen the asset and test deformation. | Opus high for scene construction |
| Compose and render a Blender shot † | **Astra high** | Led a small render vote at xhigh. Check camera, lighting and motion in the render. | Fable high |
| Judge motion, pacing or transitions † | **Neon high** or **Astra high** | Require timed video coverage dense enough for the action and real audio when relevant. With samples alone, leave the overall flow verdict to someone watching at normal speed. | Defer the judgment if coverage is inadequate |
| Locate events in footage † | **Neon high** or **Astra high** | Both scored poorly on event extraction. Require track access and verify timestamps. | Any model with access to all required tracks |
| Plan story beats and rhythm † | **Fable high** | Matt Shumer preferred its cuts. Compare a short sequence. | Astra high |
| Edit a short film in an app | **Astra high** | Astra max outscored Neon in editing apps. Inspect the export with sound. | Fable high with separate sound review |
| Tighten a recorded interview † | **Neon high** | Neon xhigh beat Astra max on interview cuts. Neon also helped judge. Check meaning across splices. | Astra high |
| Match an author’s writing voice † | **Opus medium** | Compare a paragraph with the author’s sample before scaling up. | Astra high, Neon medium |
| Open-ended creative prose | **Carbon high** | Led Arena’s reader vote. Its rank range overlaps Astra max’s. | Astra max, Fable max |
| Short fiction with strict constraints | **Astra high** | Led Mazur’s matched briefs with model judges. Check the voice with a reader. | Fable high, Opus high |
| Technical writing with tight constraints † | **Astra medium** | Try Astra for iterative edits with explicit constraints. Check terms and omissions. | Opus medium, Neon medium |

## Resolve close calls

1. **Check fit.** Prefer repeated results with the same tools and verifier. For code, [match the harness and effort](evidence.md#claude-56). For creative work, judge sample outputs against the brief. See [task evidence](evidence.md#where-the-task-matters-more-than-the-leaderboard), [data](evidence.md#research-spreadsheets-and-analytics) or [creative work](evidence.md#games-blender-and-sound).
2. **Choose effort.** Start at medium for bounded work with fast checks. Use high when mistakes are hard to detect or expensive to undo. A strong max result can identify a candidate. Start lower when a quick check exposes mistakes. Reserve xhigh or max for a demonstrated gain or a specific unresolved difficulty. Check the [effort notes](models.md#effort-by-model) for diminishing returns.
3. **Compare cost and time per task.** Filter to capable candidates in the closest benchmark. Check both [Pareto frontiers](benchmarks/frontiers.md). A faster option may miss the cost frontier. Keep specialists even if they miss the general frontier. Cost per task accounts for differences in token use at API rates. For interactive work, favor time to a verified result. For unattended runs, include failures and retries.
4. **Check plan limits.** API cost cannot predict quota use. Check once for close calls, substantial work or batches. In T3 run the offline, read-only `python3 scripts/quota.py` here. Else use native limits if available. Check session, weekly and model caps together. Avoid exhausted pools. Apply a limit only to the route it covers. Verify access and allowance before considering another authorized route. Ignore stale or missing readings. Conserve a pool when its remaining share trails the time left substantially. Among capable options, favor surplus resetting soon. Consider concurrent workers. Raise effort only for a task benefit. Never enable overage or substitute API credits.

## When needed

No particular client or script is required. For a new release, check the [catalog](benchmarks/releases.csv) and available evidence before promoting it. A listing alone does not change a pick.

[Model notes](models.md) cover creative work, harness constraints and retries. Run [offline comparisons](benchmarks/guide.md) from the skill directory. Try `python3 scripts/bench.py aa Astra Sol --pareto usd` and repeat with `--pareto minutes`.
