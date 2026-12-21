# choosing-model-effort

A short task-to-model reference for Codex, Claude Code and Gemini. Works as plain Markdown or an agent skill. No T3 account, API key, background service or installation scripts required. The [skill](SKILL.md) explains which model fits the task, how much reasoning to use and when to switch. [Evidence](evidence.md) holds measured tradeoffs, competing results and sources. Reviewed 21 December 2026, including [Claude 5.6 and LLM research safeguards](evidence.md#claude-56).

## Use

Select a model only when needed. An explicit request takes priority. The guide neither starts an agent nor changes the default provider. It does not require opening the research notes for routine tasks.

## Comparisons

See [task scores and Pareto comparisons](benchmarks/frontiers.md) without running any code. [Model notes](models.md) explain effort, access and retries. [Benchmark lookup](benchmarks/guide.md) covers the offline data and release refresh. [Local comparisons](evals/replay.md) describe repeatable checks on real workflows. Only load the relevant reference.

## Automatic maintenance

[GitHub Actions](https://github.com/aburkard/choosing-model-effort/actions/workflows/maintain.yml) runs on the upstream public repo each day at 09:23 UTC. It checks [models.dev](https://models.dev/) for changes to model IDs, effort options and list prices. It refreshes the benchmark tables weekly, on catalog changes and on manual dispatch. The job publishes validated data directly to main. No bot runs when you install the skill. Forks skip upstream publishing.

[Releases](benchmarks/releases.csv) lists tracked reasoning models and new candidates. Price columns are published USD per million input or output tokens. An absent effort list means unknown. [models.dev license](benchmarks/models.dev-LICENSE). [Benchmark sources and safeguards](benchmarks/guide.md).

A separate maintainer task evaluates substantial changes against practitioner reports and independent review before revising recommendations. Benchmark dates describe data collection. Dated field notes reflect the evidence available at the time.

## Optional subscription limits

Outside T3, use your client's own usage information if available. Otherwise skip quota comparisons. In T3, run `python3 scripts/quota.py` from this directory for a read-only summary of T3's default Codex, Claude and Antigravity instances. Requires Python 3.9+ with no dependencies. The helper reads `$T3CODE_HOME/caches` (default `~/.t3/caches`) on demand. It makes no network requests and saves nothing. Only the summary belongs in the model context. Never paste the raw cache files.

Compare quota remaining with time remaining **within each window**. A weekly allowance can look comfortable while the session cap blocks work. Check Claude's general and Fable windows for Fable. Antigravity's Claude/GPT pool is separate from Gemini and the native subscriptions. Percentages do not measure comparable amounts of work across providers.

The cache format is internal to T3 (tested on 0.1.16). A reading older than 15 minutes, a passed reset or an unknown scope supplies no routing signal for that window. A missing reset gives no reason to hurry. Use the regular task guidance when data is unavailable. This is an advisory check, with no automatic switching, quota reservations, API billing or background process.

Run `python3 -B -m unittest discover -s tests` to test with synthetic data.

## Install and update

Put one copy under a skills directory your client reads. For clients supporting the shared agent skills path, a fresh install looks like this.

```sh
git clone https://github.com/aburkard/choosing-model-effort.git ~/.agents/skills/choosing-model-effort
```

Use your client's actual skill root if different. Some clients restrict symlink targets. To update a Git install, run `git pull --ff-only` from a clean copy, or use your existing skill manager. Pinned installations stay pinned until updated. Reload your client if it caches skills.
