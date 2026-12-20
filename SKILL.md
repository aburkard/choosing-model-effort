---
name: choosing-model-effort
description: Match a task to the strengths of Codex, Claude and Gemini models. Choose reasoning effort for new work, workers and retries, then compare cost per task, speed and subscription limits.
---

# Choose a model and effort

Honor requested settings. If unavailable, report that and wait for a new choice. Keep a capable session with useful context. For new work, retries or authorized workers, check tool access, usable context, inputs and effort settings.

Lead with **model, effort and why it fits this task**. Cite one decisive result or say when it’s judgment. Name a fallback only if a constraint changes the pick.

## Match the task

Choose for the part that decides success. Start with the closest row. A more closely matched test or repeated local result can override it. † marks limited direct evidence. Treat effort as a recommendation. When quoting a result, give the tested effort if known. Never attribute it to a different setting.

Codex uses Astra 6.3 and Sol 6.2. Claude uses Fable 5.2 and Opus, Sonnet and Haiku 5.5. Neon, Carbon and Hydrogen are Gemini 4. [Gemini Helium](evidence.md#gemini-helium) high is provisional for quick edits with tests.

### Tools and workflows

| Work | Start with | Why it fits | Alternatives |
|---|---|---|---|
| Extract, classify, scan short logs † | **Haiku medium** | Lightweight for short, checkable outputs. Sample exceptions. | Sol low, Hydrogen medium |
| Routine tool use with a precise spec † | **Hydrogen high** | Use for bounded steps with a verifier. Compare Sonnet for desktop control. | Sol medium, Sonnet medium |
| Multi-app workflows that must work repeatedly | **Neon xhigh** | On Zapier, 71/100 workflows passed all five runs versus 55 at high. Use even with supervision if retries are costly. | Neon high, Helium xhigh |

### Engineering and review

| Work | Start with | Why it fits | Alternatives |
|---|---|---|---|
| Bounded fix or small feature | **Opus medium** | Solved 93.1% of Anthropic’s offline SWE-bench Pro subset at medium. Favor this test when failures are easy to catch. | Astra medium, Neon medium |
| Repetitive patches with tests | **Sol medium** | Sol medium outscored Astra medium on native FrontierCode. Tests make retries practical. | Sonnet medium, Hydrogen high |
| Intermittent failure with traces † | **Astra high** | Trace state across services and test competing causes. | Opus high, Neon high |
| Migration or cross-service change | **Astra high** | Astra led Vals Code Migration. High is a judgment for changes spanning many callers. | Opus high, Neon high |
| Explore architecture, challenge assumptions † | **Fable high** | Use Fable to develop competing designs from a loose brief. | Astra high, Neon high |
| Plan and coordinate a long build † | **Opus high** | One developer favored Opus coordinating Astra. Check each milestone. | Astra high, Neon high |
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
| Math, algorithms, ML experiments † | **Astra high** | Led the tracked high settings on Terminal-Bench-Science. Rerun the experiment. | Fable high, Neon high |

### Design, media and writing

| Work | Start with | Why it fits | Alternatives |
|---|---|---|---|
| Explore visual directions or game mechanics † | **Fable high** | Early testers liked Fable for expanding loose briefs. Judge actual concepts. | Astra high, Neon high |
| Build UI or match a mockup | **Astra high** | Astra max led Arena WebDev overall and with references. Compare renders before escalating. | Opus high, Neon high |
| SVG, playable games, ports or coded animation | **Astra high** | Early demos showed playable scenes and engine ports. Check controls and frame timing. | Opus high, Neon high |
| Edit a Blender scene with render feedback † | **Opus high** | Opus did well on a small modeling subset. Inspect a render for camera and lighting errors. | Astra high, Neon high |
| Cut footage for story and rhythm † | **Fable high** | Matt Shumer preferred Fable’s cuts. Compare short edits of the same footage. | Astra high, Neon high |
| Match someone’s voice † | **Opus medium** | Compare a paragraph with the author’s sample before scaling up. | Astra high, Neon medium |
| Open-ended creative prose | **Carbon high** | Led Arena’s reader vote. Its rank range overlaps Astra max’s. | Astra max, Fable max |
| Short fiction with strict constraints | **Astra high** | Led Mazur’s matched briefs with model judges. Check the voice with a reader. | Fable high, Opus high |
| Technical writing with tight constraints † | **Astra medium** | Try Astra for iterative edits with explicit constraints. Check terms and omissions. | Opus medium, Neon medium |

## Resolve close calls

1. **Check fit.** Prefer repeated results with the same tools and verifier. For a small tested fix, an offline repair benchmark is closer than a broad coding index. For creative work, judge sample outputs against the brief. See [task evidence](evidence.md#where-the-task-matters-more-than-the-leaderboard), [data](evidence.md#research-spreadsheets-and-analytics) or [creative work](evidence.md#games-blender-and-sound).
2. **Choose effort.** Start at medium for bounded work with fast checks. Use high when mistakes are hard to detect or expensive to undo. A strong max result can identify a candidate. Start lower when a quick check exposes mistakes. Reserve xhigh or max for a demonstrated gain or a specific unresolved difficulty. Check the [effort notes](models.md#effort-by-model) for diminishing returns.
3. **Compare cost and time per task.** Filter to capable candidates in the closest benchmark. Check both [Pareto frontiers](benchmarks/frontiers.md). A faster option may miss the cost frontier. Keep specialists even if they miss the general frontier. Cost per task accounts for differences in token use at API rates. For interactive work, favor time to a verified result. For unattended runs, include failures and retries.
4. **Check plan limits.** API cost cannot predict quota use. Check once for close calls, substantial work or batches. In T3 run the offline, read-only `python3 scripts/quota.py` here. Else use native limits if available. Check session, weekly and model caps together. Avoid exhausted pools. Apply a limit only to the route it covers. Verify access and allowance before considering another authorized route. Ignore stale or missing readings. Conserve a pool when its remaining share trails the time left substantially. Among capable options, favor surplus resetting soon. Consider concurrent workers. Raise effort only for a task benefit. Never enable overage or substitute API credits.

## When needed

No particular client or script is required. For a new release, check the [catalog](benchmarks/releases.csv) and available evidence before promoting it. A listing alone does not change a pick.

[Model notes](models.md) cover creative work, harness constraints and retries. Run [offline comparisons](benchmarks/guide.md) from the skill directory. Try `python3 scripts/bench.py aa Astra Sol --pareto usd` and repeat with `--pareto minutes`.
