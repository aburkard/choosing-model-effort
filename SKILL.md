---
name: choosing-model-effort
description: Choose a model and reasoning effort across Codex, Claude and Gemini for a task, worker, retry or quality, latency and subscription tradeoff.
---

# Choose a model and effort

Honor requested settings. If unavailable, report that and wait for a new choice. Keep a capable session with useful context. Use the table for new work, an authorized worker or a change of approach. Check the actual harness has the inputs, tools, access and effort options the job requires.

## Quick picks

Match the hardest part to verify. Prefer a specific task over a generic workflow. Start with **bold** or use a capable alternative. A † marks a judgment call with limited direct evidence. Efforts are recommendations even when the benchmark used a different setting.

Codex uses Astra 6.3 and Sol 6.2. Claude uses Fable 5.2 and Opus, Sonnet and Haiku 5.5. The table uses Gemini 4. [Gemini Helium](evidence.md#gemini-helium) high is provisional for quick edits with tests. Confirm availability in your own client.

| Work | Codex | Claude | Gemini |
|---|---|---|---|
| Extract, classify, scan short logs | Sol low | **Haiku medium** | Hydrogen medium |
| Repetitive patches with tests | **Sol medium** | Sonnet medium | Hydrogen high |
| Bounded fix or small feature | Astra medium | **Opus medium** | Neon medium |
| Routine tool use with a precise spec | Sol medium | Sonnet medium | **Hydrogen high** |
| Intermittent failure with traces † | **Astra high** | Opus high | Neon high |
| Migration or cross-service change | **Astra high** | Opus high | Neon high |
| Explore architecture, challenge assumptions † | Astra high | **Fable high** | Neon high |
| Plan and coordinate a long build † | Astra high | **Opus high** | Neon high |
| Tune against a repeatable benchmark † | Astra high | Opus high | **Neon high** |
| Trace dependencies or synthesize long inputs | Astra high | Opus high | **Neon high** |
| Web research with citations † | **Astra medium** | Sonnet high | Neon high |
| Spreadsheet models and formulas | **Astra high** | Fable high | Neon high |
| Explore messy data and caveats | Astra high | Fable high | **Neon high** |
| Math, algorithms, ML experiments | **Astra high** | Fable high | Neon high |
| Explore visual directions or game mechanics † | Astra high | **Fable high** | Neon high |
| Build UI, SVG, playable games, ports or coded animation | **Astra high** | Opus high | Neon high |
| Edit a Blender scene with render feedback † | Astra high | **Opus high** | Neon high |
| Cut footage for story and rhythm † | Astra high | **Fable high** | Neon high |
| Personal voice or creative prose † | Astra high | **Opus medium** | Neon medium |
| Technical writing with tight constraints † | **Astra medium** | Opus medium | Neon medium |
| Independent code review † | Astra medium | **Opus high** | Neon high |

## Decide between candidates

- Prefer demonstrated results on similar work. For live iteration, minimize time to a verified result. For metered plans, use actual allowance and reset windows. Token counts and API prices cannot tell you how many tasks will fit. For unattended work, favor reliability. For independent review, prefer fresh context and a different family when practical.
- Safe retries with fast checks favor medium for bounded edits. Keep high when tracing many callers. Hard-to-detect mistakes or costly rework favor a stronger model up front. Get missing evidence before escalating. Reserve xhigh or max for a specific unresolved difficulty.
- For close calls, substantial new work or a worker batch, check available subscription limits once. In T3 run the offline, read-only `python3 scripts/quota.py` here. Else use native limits if exposed or skip this check. Check session, weekly and model caps together. Avoid exhausted pools. Ignore stale or missing readings. Conserve a pool when its remaining share trails the time left substantially. Among capable options, favor surplus resetting soon. Consider concurrent workers. Raise effort only for a task benefit. Never enable overage or substitute API credits.

## When needed

No particular client or script is required. For a new release, check the [catalog](benchmarks/releases.csv) and available evidence before promoting it. A listing alone does not change a pick.

- [Model notes](models.md) for effort changes, creative work, harness constraints and retries.
- [Evidence](evidence.md) for sources, confidence, practitioner observations and local tests.
- See [time and coding comparisons](benchmarks/frontiers.md) or run `python3 scripts/bench.py frontier Astra Neon` or `python3 scripts/bench.py aa --pareto minutes`. [Lookup options](benchmarks/guide.md) include individual tests and optional API cost.
