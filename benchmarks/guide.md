# Benchmark lookup

Run from the skill directory. No network calls during selection. The snapshot date appears in each result. Use a model name or several names as filters. The default output lists measured efforts for those models.

```sh
python3 scripts/bench.py aa Astra Sol --pareto minutes
python3 scripts/bench.py aa --pareto usd
python3 scripts/bench.py frontier Neon Opus Fable --effort high --effort xhigh
python3 scripts/bench.py cursor --pareto usd
python3 scripts/bench.py aa --metric tools --effort high
```

Pareto filtering keeps a setting if no other included setting is at least as good on both axes and strictly better on one. Exact ties survive. It uses the displayed scores, which can be rounded. Small differences may be noise. Compare within the relevant suite and shortlist. An omitted setting is unmeasured here, never a zero.

| Snapshot | Interpretation |
|---|---|
| [aa.csv](aa.csv) | [Artificial Analysis v5.0.2](https://artificialanalysis.ai/methodology/intelligence-benchmarking) broad index in points. USD is weighted estimated API cost per task. [Minutes](https://artificialanalysis.ai/providers/openai) are estimated from output volume and end-to-end speed. Neither predicts a particular T3 job. Claude entries use AA's default fallback conditions. |
| [frontier.csv](frontier.csv) | [Cognition FrontierCode 2.0](https://cognition.com/frontiercode), 132 repository tasks. Weighted rubric score in percent with blocking failures scored zero, mean rollout USD. Uses each provider's harness. |
| [cursor.csv](cursor.csv) | [CursorBench 4.1](https://cursor.com/evals), score percent and cost per task inside Cursor. Useful for ambiguous coding requests. A worker in another harness can behave differently. |

AA subtests via `--metric` report percentages only. `terminal` is Terminal-Bench 4.1, `repo` FrontierCode-AA 2.0, `tools` AutomationBench-AA, `science` Terminal-Bench-Science 0.1, `physics` CritPt v2 hard, `pdf` GDP.pdf and `hle` HLE-Diamond. Aggregate cost and speed are unavailable for individual subtests. Keep native FrontierCode and FrontierCode-AA separate.

AA release tables supply the exact rows for [Astra and Sol](https://artificialanalysis.ai/models/comparisons/gpt-6-3-astra-vs-gpt-6-2-sol), [Opus and Neon](https://artificialanalysis.ai/models/comparisons/claude-opus-5-5-vs-gemini-4-neon), [Fable and Sonnet](https://artificialanalysis.ai/models/comparisons/claude-fable-5-2-vs-claude-sonnet-5-5), [Hydrogen and Haiku](https://artificialanalysis.ai/models/comparisons/gemini-4-hydrogen-vs-claude-haiku-5-5) and [Carbon](https://artificialanalysis.ai/models/comparisons/gemini-4-carbon-vs-gemini-4-neon).

## Refresh after a release

1. Check live model IDs, plan access, tools and supported efforts. For a new release add an exact comparison slug and published model name to `PAIRS` in [refresh.py](../scripts/refresh.py). Never relabel old scores. If coverage is incomplete, keep the new option provisional in the notes. Use `CODING_ONLY` for releases missing from AA and `EXCLUDE` for missing coding boards. Remove those exceptions when coverage arrives. Add the source link here.
2. Stage a new candidate outside the repo. The importer uses curl on the public pages. It rejects unexpected suite versions, missing models and malformed scores. If the layout or suite changes, inspect the source and adapt the parser. Keep incompatible datasets separate.

```sh
stage=$(mktemp -d)
python3 scripts/refresh.py "$stage/candidate"
for file in aa.csv cursor.csv frontier.csv as-of.txt; do
  diff -u "benchmarks/$file" "$stage/candidate/$file"
done
```

3. Review changed scores, removed efforts, currencies, sample sizes, fallback settings and harnesses. Spot-check the winner, a middle setting and a low setting per suite on the linked pages. Only then replace the four snapshot files together. Run `python3 -B -m unittest discover -s tests` and both Pareto lookups.
4. Revisit field reports and [local comparisons](../evals/replay.md). Update the dated [evidence](../evidence.md), model notes and short table only where decisions change. Recheck skill loading and fresh recommendations in the relevant harnesses. Keep old versions in Git.
