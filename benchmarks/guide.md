# Benchmark lookup

Run from the skill directory. No network calls during selection. The snapshot date appears in each result. Use a model name or several names as filters. The default output lists measured efforts for those models.

```sh
python3 scripts/bench.py aa Astra Sol --pareto usd
python3 scripts/bench.py aa Astra Sol --pareto minutes
python3 scripts/bench.py frontier Neon Opus Fable --effort high --effort xhigh
python3 scripts/bench.py cursor Helium Hydrogen
python3 scripts/bench.py frontier "Opus 5.6" "Sonnet 5.6" --pareto usd
python3 scripts/bench.py aa --metric tools --effort high
```

For metered plans, compare task quality and time through verification. Check each pool against its own reset window. To estimate how many jobs fit, use [controlled local runs](../evals/replay.md#learn-from-local-results) on the same plan and harness. FrontierCode and CursorBench report scores here without comparable task times.

Compare quality against cost per task with `--pareto usd` and against estimated time with `--pareto minutes` on AA. Ordinary lookups show cost by default. Pareto filtering keeps a setting if no other included setting is at least as good on both axes and strictly better on one. Exact ties survive. It uses the displayed scores, which can be rounded. Small differences may be noise. Choose the suite and shortlist first. A lower price per token can still cost more per completed task. An omitted setting is unmeasured here, never a zero.

| Snapshot | Interpretation |
|---|---|
| [aa.csv](aa.csv) | [Artificial Analysis v5.1](https://artificialanalysis.ai/methodology/intelligence-benchmarking) broad index in points. [Cost per task](https://artificialanalysis.ai/models/comparisons/gpt-6-3-astra-vs-gpt-6-2-sol) accounts for input, cache reads and writes, reasoning and answer tokens at API rates. AA averages the cost per task within each evaluation and applies the index weights. [Minutes](https://artificialanalysis.ai/providers/openai) are estimated from output volume and end-to-end speed. Neither predicts a particular T3 job. Claude entries use AA's default fallback conditions. |
| [frontier.csv](frontier.csv) | [Cognition FrontierCode 2.0](https://cognition.com/frontiercode), 132 repository tasks. Weighted rubric score in percent with blocking failures scored zero, mean rollout USD. Uses each provider's harness. |
| [cursor.csv](cursor.csv) | [CursorBench 4.1](https://cursor.com/evals), score percent and cost per task inside Cursor. Useful for ambiguous coding requests. A worker in another harness can behave differently. |

[AA changed the index in v5.1](https://artificialanalysis.ai/articles/artificial-analysis-intelligence-index-v5-1). The 20 December 2026 snapshot starts a new baseline. Compare scores, costs and times within one version. Settings with only subtests appear in those lookups and stay off the composite frontiers.

AA subtests via `--metric` report percentages only. `terminal` is Terminal-Bench 4.1, `repo` FrontierCode-AA 2.0, `tools` AutomationBench-AA 1.5, `science` Terminal-Bench-Science 0.1, `physics` FrontierPhysics, `pdf` GDP.pdf 1.1 and `hle` HLE-Diamond. Aggregate cost and speed are unavailable for individual subtests. Keep native FrontierCode and FrontierCode-AA separate.

AA release tables supply the exact rows for [Astra and Sol](https://artificialanalysis.ai/models/comparisons/gpt-6-3-astra-vs-gpt-6-2-sol), [Opus and Sonnet 5.6](https://artificialanalysis.ai/models/comparisons/claude-opus-5-6-vs-claude-sonnet-5-6), [Fable](https://artificialanalysis.ai/models/comparisons/claude-fable-5-2-vs-gpt-6-3-astra), [Hydrogen and Haiku](https://artificialanalysis.ai/models/comparisons/gemini-4-hydrogen-vs-claude-haiku-5-5), [Helium](https://artificialanalysis.ai/models/comparisons/gemini-helium-vs-gpt-6-3-astra) and [Carbon and Neon](https://artificialanalysis.ai/models/comparisons/gemini-4-carbon-vs-gemini-4-neon).

On 21 December the previous AA comparisons for Opus and Sonnet 5.5 returned 404. Their [20 December AA rows](aa-2026-12-20-claude-5.5.csv) are archived outside live comparisons. Both remain on the coding boards. Use versioned filters for side-by-side comparisons. AA did not yet report 5.6 task times, so the time frontier cannot rank those models. See [fallback conditions](../evidence.md#claude-56) before interpreting scores.

## Automatic updates

The upstream [workflow](../.github/workflows/maintain.yml) runs [maintain.py](../scripts/maintain.py). [models.dev](https://models.dev/api.json) provides structured catalog metadata for native OpenAI, Anthropic and Google reasoning models with tool use. We track the initial shortlist plus eligible releases from 13 December 2026. Specialty endpoints and aliases may be omitted. A catalog entry is provisional. Match exact model names and effort labels before attributing results.

The job checks the public comparison pages above and attempts a new comparison against GPT-6.3 Astra for each new model. A new release can be missing from individual boards. The lookup reports only measured settings. The snapshot date is the last successful collection, not necessarily a new evaluation. Source availability, terms and redistribution rights are separate from this repository's code.

Unexpected methodology versions, lost measurements, large score or cost shifts and incomplete baseline coverage stop publication. A failed refresh leaves the last good commit available. The next run retries due work. No API credentials or personal quota files are required. Only data files are eligible for the workflow's write step.

## Maintaining the importer

For a new release with nonstandard naming, update the exact source mappings in [refresh.py](../scripts/refresh.py). Keep old comparisons separate from new suite versions. Use `CODING_ONLY` for missing AA coverage and `EXCLUDE` for missing coding boards. Check source terms and attribution before adding new sources. Test changes in a disposable checkout with `python3 scripts/maintain.py --full` and `python3 -B -m unittest discover -s tests`.

For a recommendation change, check live support, compare matched settings and look for practitioner counterexamples. Use [local comparisons](../evals/replay.md) for disputed picks. Date new claims and keep superseded versions in Git.
