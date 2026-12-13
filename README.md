# choosing-model-effort

A short task-to-model reference for Codex, Claude Code and Gemini through Antigravity. The [skill](SKILL.md) suggests one starting point and when to change it. [Evidence](evidence.md) holds measured tradeoffs, competing results and sources. Last reviewed 13 December 2026.

## Use

Select a model only when needed. An explicit request takes priority. The guide neither starts an agent nor changes the default provider. It does not require opening the research notes for routine tasks.

## Comparisons

[Model notes](models.md) explain effort, access and retries. [Benchmark lookup](benchmarks/guide.md) covers the offline data and release refresh. [Local comparisons](evals/replay.md) describe repeatable checks on real workflows. Only load the relevant reference.

## Subscription limits

Run `python3 scripts/quota.py` from this directory for a read-only summary of T3's default Codex, Claude and Antigravity instances. Requires Python 3.9+ with no dependencies. The helper reads `$T3CODE_HOME/caches` (default `~/.t3/caches`) on demand. It makes no network requests and saves nothing. Only the summary belongs in the model context. Never paste the raw cache files.

Compare quota remaining with time remaining **within each window**. A weekly allowance can look comfortable while the session cap blocks work. Check Claude's general and Fable windows for Fable. Antigravity's Claude/GPT pool is separate from Gemini and the native subscriptions. Percentages do not measure comparable amounts of work across providers.

The cache format is internal to T3 (tested on 0.1.16). A reading older than 15 minutes, a passed reset or an unknown scope supplies no routing signal for that window. A missing reset gives no reason to hurry. Use the regular task guidance when data is unavailable. This is an advisory check, with no automatic switching, quota reservations, API billing or background process.

Run `python3 -B -m unittest discover -s tests` to test with synthetic data.

## Install and update

Keep one copy in a directory your agent reads. On a Mac running all three providers, this setup uses a real directory under `~/.gemini/config/skills/choosing-model-effort` and links to it from the Claude and Codex personal skill roots. Some Antigravity clients list external symlinks but refuse to read their targets. Verify with a fresh session after installation. Avoid adding duplicate skill roots.

When the model lineup changes, check live availability and supported settings, repeat representative tasks and refresh the evidence first. Keep older experiments in version history. Add a row only when it changes a decision.
