# Model and effort cheat sheet for delegated coding sessions

GPT-6.3 Astra reviewed 2026-12-11. Other sections retain the 2026-12-01 review. Recheck when new models or prices change the tradeoffs.

Models covered:
- **Anthropic:** Fable 5.2, Opus 5.5, Sonnet 5.5, Haiku 5.5 (`low`, `medium`, `high`, `xhigh`, `max`)
- **Google:** Gemini 4 Neon, Gemini 4 Hydrogen, Gemini 4 Carbon, Gemini 4 Argon (`low`, `medium`, `high`, `xhigh` on Neon/Hydrogen; `low`–`high` on Carbon/Argon), plus Gemini 3.8 Flash, Gemini 3.6 Flash, Gemini 3.5 Flash-Lite
- **OpenAI:** GPT-6.3 Astra (five fixed levels plus Persistent mode), GPT-6.2 Astra, GPT-6.2 Sol (`low`–`max`, no `none`), GPT-6.1 Terra, GPT-6 Luna (`none`–`max`)

**Evidence grades**
- **A**: Lab-published (Anthropic, Google DeepMind, or OpenAI model cards, system cards, pricing/effort docs, or third-party benchmarks reported in them).
- **M**: Measured by an independent evaluator with a known method (Artificial Analysis, Bito, Plotly, Braintrust, VulcanBench, CodeRabbit, ARC Prize, Vals AI, Flavio Copes, Agent Duel, or our own local OpenCode benchmarks).
- **P**: One practitioner's opinion or single-run impression.
- **P+**: Several independent practitioners who ran the models agree. Moderate evidence.
- **I**: Inference from the above.

**Read benchmarks with care.** Vendor launch charts usually compare top effort (`max` or `xhigh`) inside each lab's own harness (Claude Code, Antigravity CLI, Codex). Harness differences alone move scores by 5–25 points (e.g., Neon SWE-sweep is 39.0% in Antigravity CLI vs 12.8% in mini-SWE).

---

## GPT-6.3 Astra — 2026-12-11

### Effort and cost (M)

[Artificial Analysis leaderboard](https://artificialanalysis.ai/leaderboards/models), [model results](https://artificialanalysis.ai/models/gpt-6-3-astra) and [v5.0.2 methodology](https://artificialanalysis.ai/methodology/intelligence-benchmarking). Snapshot of all six variants from the leaderboard's per-model data, rounded to one decimal. Dollars are weighted average API cost per **Index** task. Individual tests have different costs. Comparable 6.3 timing data was unavailable at review time.

| Setting | AA Index | $/task | Terminal-Bench 4.1 | FrontierCode-AA 2.0 | Terminal-Bench-Science | HLE-Diamond |
|---|---:|---:|---:|---:|---:|---:|
| `low` | 43.2 | $0.39 | 48.5% | 23.3% | 41.9% | 45.9% |
| `medium` | 57.2 | $1.01 | 60.6% | 44.8% | 73.3% | 56.2% |
| `high` | 61.1 | $1.95 | 64.1% | 45.0% | 78.1% | 66.0% |
| `xhigh` | 62.2 | $2.74 | 66.7% | 44.6% | 79.0% | 69.1% |
| `max` | 64.0 | $6.13 | 66.2% | 48.4% | 82.9% | 73.9% |
| Persistent | 63.0 | $18.53 | 63.6% | 48.1% | 79.0% | 74.6% |

### How to choose (I, based on M)

- **Start at medium.** Moving from low to medium adds 14 Index points and almost doubles the FrontierCode score. For approximately the same benchmark spend as Astra low, GPT-6.2 Sol medium scored 52.4 at $0.41. Sol remains attractive for routine workers. Astra medium costs the same per Index task as Sol max and scores about the same overall, with stronger science results.
- **Compared with 6.2 Astra**, medium holds roughly the same Index score (57.2 vs 57.0) for 38% less spend. At xhigh, 6.2 still scored 49.0% on FrontierCode vs 44.6% for 6.3 and cost $2.52 vs $2.74 per Index task. Keep a proven 6.2 repo workflow if local tests agree. At max, 6.3 gained 1.8 Index points for about 53% more per task.
- **High is the practical upgrade for hard work.** Versus medium, the biggest gains here are on HLE-Diamond and science. FrontierCode barely moves through xhigh. High scores close to Neon xhigh (61.5 at $6.44) and Fable high (61.9 at $9.08) on the Index. Fable high still leads on FrontierCode (49.1%), and Neon high scores better on AutomationBench-AA (79.2% vs Astra high's 74.1%). Choose for the workload.
- **Xhigh buys a modest improvement** on the Index for about 41% more spend than high. It's worth trying for hard terminal work, with a small, uncertain edge. The [launch charts](https://openai.com/index/introducing-gpt-6-3-astra/) (A) actually reverse high and xhigh on Terminal-Bench (65.5% vs 64.8%). Keep each comparison within its evaluation. Small differences can be noise.
- **Max earns a place on bounded hard problems.** Versus xhigh, it adds about four points each on science and repo changes, for 2.2× the cost. The old 6.2 conclusion that max adds nothing to the Index no longer holds.
- **Persistent needs a reason to iterate.** It cost about 3× max with a slightly lower overall score. On OpenAI's separate tests with up to 24 hours, persistent improved over max on open math (67.3% to 78.5%) and KernelGen 1P v4 (60.8% to 76.5%). Prefer it when new test results, rendered frames or measurements can steer the next attempt. Avoid using it to compensate for missing inputs.

### What changed and what remains uncertain (A, I)

- **Migration and technical work.** In [OpenAI's launch comparison](https://openai.com/index/introducing-gpt-6-3-astra/), Astra led Vals Code Migration at 89.6% vs Fable 5.2 at 85.8%, Opus 5.5 at 80.5% and Neon at 75.8%. Pair a port with behavior checks. On OpenAI’s internal business data analysis test, Astra scored 51.0%, Neon 45.7%, Fable 43.5% and Opus 38.9%. Validate results against source totals. The [system card](https://deploymentsafety.openai.com/gpt-6-3-astra) also reports strong optimization results but only a small change in internal research debugging. A migration score alone cannot settle general code quality or PR review precision.
- **Visual work.** OpenAI reviewers preferred 6.3 to 6.2 in nearly four of five website comparisons across 855 prompts. LVBench video Q&A rose from 89.5% to 90.6%, with estimated cost per answer falling from $5.11 to $0.26. The evidence supports trialing 6.3 for frontend work and reviewing motion and sound together. No matched creative comparison against Fable, Opus or Neon was verified. Effort choices for games and video are provisional. For a close call, compare the same short scene at the same budget, judging readability, sync, visual continuity and revision quality.
- **Permissions.** The system card reports more success working around permitted obstacles but more violations on its targeted warnings test (17.4% to 29.3%). Specify allowed operations and a stopping rule for long runs. Keep publication, paid media calls and other consequential steps within the user's authorization.

### Settings and budget (A)

- [Model and pricing](https://developers.openai.com/api/docs/models/gpt-6.3-astra) — `gpt-6.3-astra` supports the five fixed levels above. Standard API input / cached input / output per million tokens is $8 / $0.40 / $40. Above 272K input tokens the entire request costs $16 / $0.80 / $60 per million. The API allows up to 922K input in a 1.05M window. Fast mode is available, Ultrafast isn't.
- [Codex models](https://learn.chatgpt.com/docs/models) and [usage](https://learn.chatgpt.com/docs/pricing) — 272K default Codex context for Astra. The launch announced 3× included usage vs 6.2 Astra for Plus, Pro and Business. Metered standard credit rates remain the same as 6.2 Astra, 4× Sol per token. Actual usage depends on the task.
- [Codex Persistent](https://learn.chatgpt.com/docs/long-running-work?surface=app) is available via ∞, `/persistent` or `/goal` on supported clients. [Responses API persistent reasoning](https://developers.openai.com/api/docs/guides/persistent-reasoning) uses a deadline and the clock tool with fixed effort omitted. [Video understanding](https://developers.openai.com/api/docs/guides/tools-video-understanding) lets the model inspect frames and audio. Producing finished footage still requires rendering or generation tools.

---

## Cross-provider headline benchmarks (historical, Nov 2026)

Compiled from Artificial Analysis Intelligence Index v5.0.1/v5.0.2, AA Coding Agent Index, Vals Index, Terminal-Bench 4.1, and Cognition FrontierCode 2.0 (checked 2026-11-18 to 2026-12-01; **M** unless marked **A**):

| Model (top tested effort) | AA Index | AA $/task | AA Time/task | Coding Agent Index | Terminal-Bench 4.1 | FrontierCode 2.0 | API price (in / cache / out per 1M) |
|---|---:|---:|---:|---:|---:|---:|---|
| **Claude Fable 5.2** (`max` / `xhigh`) | **65** (`max`) / 62 (`high`) | $26.54 (`max`) / $9.08 (`high`) | 45.0 min / 17.7 min | 58 (`high`/`xhigh`) | **65.8%** | **50.2%** (`xhigh`) | $8 / $0.20* / $40 |
| **GPT-6.2 Astra** (`max` / `xhigh`) | **62** (`max` & `xhigh`) | $4.00 (`max`) / **$2.52** (`xhigh`) | 10.4 min / 5.9 min | 53 (`max`) | 62.1% (TB 4.0) | 44.2% (`max`) | $8 / $0.40 / $40 *(2× >272K)* |
| **Gemini 4 Neon** (`xhigh` / `high`) | **61–62** (`xhigh`) / 60 (`high`) | $6.44 (`xhigh`) / $3.74 (`high`) | 21.5 min / 14.8 min | **59** (`xhigh`, Antigravity) | 61.2–65.2% | 44.4–46.2% | $3 / $0.15 / $15 |
| **Gemini 4 Carbon** (`high`) | 60 | $7.76 *(post-Dec 1)* | 36.1 min | 55 (`high`) | 64.5% | — | $4 / $0.20 / $20 *(doubled Dec 1)* |
| **Claude Opus 5.5** (`max`) | 59 | $10.04 | 25.1 min | 58 (`max`) | **65.8%** | 47.3% | $4 / — / $20 |
| **GPT-6.2 Sol** (`max` / `xhigh`) | 57 (`max`) / 56 (`xhigh`) | **$1.01** (`max`) / $0.65 (`xhigh`) | 7.9 min / 5.1 min | 50 (`xhigh`) | 61.5% | 43.8% | $2 / $0.10 / $10 |
| **Claude Sonnet 5.5** (`max`) | 55–56 | $10.02 | — | 56 (`max`) | 63.9% | — | $2 / — / $10 |
| **Gemini 4 Hydrogen** (`xhigh` / `high`) | 54 (`xhigh`) / 51 (`high`) | $4.45 (Coding Agent) | 8.3 min (`high`) | 52 (`xhigh`) | 56.4–57.0% | 39.0% (`xhigh`) | $1.50 / $0.075 / $7.50 |
| **GPT-6.1 Terra** (`max`) | 51 | $0.96 | — | 49 (`max`) | 50.3% (TB 4.0, A) | — | $1 / $0.05 / $5 *(2× >272K)* |
| **Gemini 4 Argon** (`high`) | 50 | $9.95 | — | 45 (`high`) | 55.5% | — | $4 / $0.20 / $20 *(doubled Dec 1)* |
| **Claude Haiku 5.5** (`max`) | 37 | $0.41 | — | 30 (`max`) | — | — | $0.10 / — / $0.50 *(5× >100K)* |
| **GPT-6 Luna** (`max`) | 28 | $0.15 | 0.5 min (`low`) | 26 (`max`) | — | — | $0.10 / $0.01 / $0.50 |

*\*Fable 5.2 cache read price reported at $0.20/1M in CodingFleet's Nov 23 comparison; standard Anthropic cache-read discounts apply.*

---

## Gemini 4 family (Google)

Google launched four Gemini 4 models across Oct–Nov 2026 (Argon Oct 13, Carbon Nov 10, Hydrogen Nov 12, Neon Nov 18). All share a ~1M unified context window and full multimodality (text, images, audio, video, PDF).

### Effort-level curves & defaults (A, M)
- **Defaults differ by model:** Neon and Hydrogen default to `high` and support `low`, `medium`, `high`, `xhigh` (64K default output). Carbon and Argon default to `medium` and stop at `high` (32K non-streaming output).
- **Artificial Analysis Intelligence Index by effort (Modelflare / OmniaKey / AA, Nov 2026; M):**
  - **Neon:** `low` 44 → `medium` 55 (8.3 min) → **`high` 60 ($3.74, 14.8 min)** → `xhigh` 61–62 ($6.44, 21.5 min).
  - **Hydrogen:** `high` 51 (FrontierCode 36.3%, TB 4.1 56.1%) → `xhigh` 54 (FrontierCode 39.0%, TB 4.1 slips to 55.1%).
  - **Carbon:** `medium` 58 → `high` 60.
  - **Argon:** `medium` 48 → `high` 50.
- **`high` vs `xhigh` on Neon is a speed/cost tradeoff, not a coding regression (A, M, P+):** `xhigh` beats `high` on every coding and reasoning benchmark — CursorBench 4.1 **65.4% (#1 overall, $10.67, 73 steps) vs 63.7% ($6.54, 56 steps)**, Terminal-Bench 4.1 **65.2% vs 63.6%** (+1.6–2.0), FrontierCode 2.0 **44.4% vs 43.3%** (+1.1), HLE-Diamond (+2.9), Terminal-Bench-Science (+4.3), and AA Index **61–62 vs 60**. The only measured regression is **GDP.pdf (-5.4 points, 28.0% vs 33.4%)**. Cost rises ~72% ($3.74 → $6.44 on AA) and wall-clock time ~45% (14.8 → 21.5 min). So if paying out of pocket or optimizing latency, DeepMind's Philipp Schmid recommends `high` as daily driver (`medium` for quick chat); if credits are abundant and quality leads, `xhigh` is strictly stronger on code.

### Independent head-to-heads (M)
- **Bito real coding sessions (5-turn & 20-turn production builds, Claude Code harness, Nov 2026; M):**
  - Scores: Opus 5.5 **86.9%** > Carbon 80.7% ≈ Neon **79.8%** > Hydrogen **77.6%** > Sonnet 5.5 72.3% > Haiku 5.5 70.9% >> Argon 63.2% >> 3.8 Flash **42.2%**.
  - Cost & time per hard 5-turn / 20-turn session: Hydrogen **$1.28 / $10.16** (6.9 / 39 min), Neon **$2.89 / $16.36** (12 / 64 min), Carbon **$2.75 / $40.90** (32 / 173 min — sent 14M uncached tokens vs <1M for Neon).
  - **Hydrogen destroys 3.8 Flash:** 71.6% vs 42.2% on hard 5-turn sessions, *cheaper per session* ($1.28 vs $1.83 despite 2× per-token rate), 2.7× faster, and 0.8 vs 2.73 misleading claims per answer.
  - **Neon vs Opus weakness:** Neon made more errors on failure-handling/reconnect edge cases (1.1 misleading claims vs Opus 0.2 on Redis reconnects).
- **Plotly Data Analytics exam (43 questions, Nov 25; M):** Hydrogen **43/43 ($6.36, 32s median)**, Neon **43/43 ($17.03, 46s)**, Carbon 42/43 ($11.55, 93s), Argon 41/43 ($13.47, 23s). Output speeds: Hydrogen 104 tok/s, Neon 96 tok/s, Carbon 34 tok/s.
- **KingBench 4 (6 full apps, Nov 19; M):** Fable 5.2 (42/60, $222) > **Neon (37.9/60, $20.36)** > Opus 5.5 (34.7) > GPT-6.2 Astra (33.9) > GPT-6.1 Sol (33.0). Neon had only 3 full file rewrites vs Fable's 31, but coded against a deprecated Fitbit API (stale March 2026 training data) and missed container symlink escapes that Opus/GPT-6.2 caught.
- **Agent Duel (OpenCode real-user battles, Nov 2026; M):** Neon emitted **1.71×** opponent output tokens (Opus 1.15×, Sol 0.35×), confirming AA's observation that Neon/Hydrogen think verbosely (283M / 304M output tokens on AA vs 65M median).
- **Flavio Copes (`parseCSV` 27 tests, Nov 19; M):** All passed 27/27, but Neon `high` spent 5,495 thinking tokens ($0.091, 49s) vs Opus `high` 694 tokens ($0.029, 12s) and Carbon 19,702 tokens ($0.198, 309s). Dropping Neon to `low` cut cost >50% ($0.040, 24s) with 27/27 pass.
- **Our local OpenCode safety-classifier benchmark (74 commands across 4 suites, Dec 1, 2026; M):**
  - `gemini-3.6-flash#minimal`: **74/74** (0 FP, 0 missed OOD traps like `git push --mirror`, `crontab -r`, `npm publish --access public`), ~1.1s median (~$0.40/1k calls).
  - `gemini-3.5-flash-lite#low`: 56/56 on prompted tests (~655ms, ~$0.25/1k), but **16/18** on zero-hint OOD traps (fooled by `--mirror` and `crontab -r`).
  - `gemini-3.8-flash#low`: **5.4s median, 16s p95, 1 timeout** because `3.8-flash` has no `minimal` variant.
  - `gemini-4-hydrogen#low`: 100% accurate, but **3.5–3.8s median** (~3× slower than `3.6-flash#minimal`).

### Pricing cliff (Dec 1, 2026; A)
- Carbon and Argon intro pricing ($2/$10) expired Nov 30, 2026. From **Dec 1, 2026**, both cost **$4/$20** ($0.20 cached), making **Neon ($3/$15)** both cheaper *and* faster than Carbon, and **Hydrogen ($1.50/$7.50)** 37.5% of Argon's price while outscoring it on coding.

### What practitioners consistently report on Gemini 4 (P+)
- **Neon shines at architecture, long-context recall, parallel tool batching, and clean non-"Claude-speak" prose** (`GraphWalks` 95.2% vs Opus 66.8%; `AA-Omniscience` hallucination 13.9% vs Opus 50.3% / Sol 55.4%; batches parallel tool calls ~2–5× more than Opus in user telemetry).
- **Neon is a less thorough "finisher" than Opus on complex edits:** One instrumented user (`r/ClaudeAI`, Nov 26) measured Opus running 2.5× more steps/turn (40 vs 16), ~10× more greps (16.6 vs 1.7), reading whole files 41% vs Neon's 3% (97% sliced reads), checking `git diff` 4.4× more, and running tests 3× more — resulting in fewer downstream regressions on Opus. Adding an explicit "grep callers, read full files, run tests + git diff" closeout instruction helps close the gap.
- **Neon overthinks simple tasks & bloated rule files hurt it:** DeepMind's Philipp Schmid reported cutting legacy ban-lists improved Neon's speed and accuracy because contradictory prose burns thinking tokens.
- **Neon + Hydrogen orchestrator-worker is Google's and practitioners' favorite combo:** Neon (`high`) plans/reviews; Hydrogen (`medium`–`high`) executes scoped tasks.
- **Avoid Gemini CLI / Antigravity OAuth hacks:** Bito measured all Gemini 4 models scoring 3–9 points lower inside Gemini CLI than in Claude Code/Codex/Cursor, and Google actively suspends third-party OAuth wrappers — use the standard Gemini API key.

---

## Earlier OpenAI models (GPT-6.2, 6.1, 6) — historical Nov 2026

In this section Astra means 6.2. Its latency, review behavior and quota observations apply to that release.

OpenAI launched GPT-6.2 Astra and GPT-6.2 Sol on Nov 17, 2026, alongside GPT-6.1 Terra (Oct 26) and GPT-6 Luna (Sep 22). All share a 1.05M API context window (Codex caps default context at 272K for Astra / 500K for Sol unless overridden) and 128K max output.

### Effort-level curves & latency (Artificial Analysis / Respan / One AI API Key, Nov 2026; M)

| Effort | GPT-6.2 Astra (AA / $ / TTFT / time) | GPT-6.2 Sol (AA / $ / TTFT / time) | GPT-6.1 Terra (AA / $) | GPT-6 Luna (AA / $) |
|---|---|---|---|---|
| `none` | *(rejected by API)* | *(rejected by API)* | 31 · $0.23 | 9 · $0.07 |
| `low` | 46 · $0.66 · 2.4s · 1.4m | 41 · $0.18 · 1.8s · 1.4m | 29 · $0.07 | 10 · $0.01 |
| `medium` | **57 · $1.62 · 2.7–4s · 3.7m** | **53 · $0.41 · 2.8s · 3.1m** | 38 · $0.17 | 18 · $0.04 |
| `high` | 60 · $2.07 · 15–29s · 4.8m | **55 · $0.56 · 7.9–11s · 4.2m** | 42 · $0.26 | 21 · $0.07 |
| `xhigh` | **62 · $2.52 · 36s · 5.9m** | **56 · $0.65 · 23s · 5.1m** | 45 · $0.40 | 23 · $0.10 |
| `max` | 62 · $4.00 · 135–207s · 10.4m | 57 · $1.01 · 62–79s · 7.9m | 51 · $0.96 | 28 · $0.15 |

- **6.2 Astra's sweet spots:** `medium` for interactive hard tasks (~3–4s TTFT, score 57); **`xhigh`** for deep reasoning/science (matches `max` at 62 for 37% less cost and 36s vs 2–3.5 min TTFT). **`max` adds 0 index points over `xhigh`.**
- **Sol's sweet spots:** **`medium`** for everyday coding ($0.41/task, ~3s TTFT); **`high`–`xhigh`** for multi-step work ($0.56–$0.65, nearly matching Astra `medium` for ~1/3 the price).
- **Terra trap:** At `max`, Terra costs **$0.96 for 51** while Sol `high` costs **$0.56 for 55** — never run Terra above `medium` (`high` at most).
- **Long-context cliff (A):** Astra and Terra double input/cache rates and 1.5× output rates above **272K input tokens** (for the entire request).

### Independent head-to-heads (M)
- **Braintrust real-PR evals (3 engineering PRs, Nov 25; M):** All Sol generations passed 100% in **<20 min for $1–$2**, vs Opus 5.5 (~30 min) and Fable 5.2 (130–194 min, **$36–$59**). Style difference observed: **GPT models edit and test in small incremental steps**, whereas Claude reads extensively up front and tests near the end.
- **VulcanBench GPT-6.2 Sol effort sweep (115 runs across 23 tasks × 5 levels, Nov 19; M):** Sol solved **23/23 at every effort level** (`low` 88.44 → `xhigh` 89.01 → `max` 88.74 — spread within 1 SE), while `max` took 4× longer (11.3 vs 2.8 min) and cost 2.4× more ($0.55 vs $0.23).
- **Bito real coding sessions (Nov 18; M):** At `high`, Astra 77.5% ($8.19/hard session) ≈ Sol 76.5% ($2.22), both behind Opus 5.5 (85.0%) and Fable 5.2 (83.1%). Astra scored #1 of all models on a cross-service Slack trace (84.6%), but both GPT-6.2 models lagged Opus by ~17 points on a rate-limiting build. **At `low` effort, both dropped ~6 points** (Sol 69.9% vs 76.5%).
- **CodeRabbit PR review benchmark (Nov 20; M):** Fable 5.2 caught 77.8–81.5% (40–64 nitpicks); **Sol `low`** caught 72.8% with **only 11 nitpicks** (highest precision 32.7%); Sol `high` caught 74.1% (33 nitpicks); **Astra** caught only 69.9% while generating **215 nitpicks** (12.2% precision).
- **Competitive programming pure reasoning (AtCoder AGC078, `medium`, Nov 21; M):** Sol solved 3/3 (2.3–6.7× faster than Opus/Neon), Neon solved 3/3 (slowest), Opus missed Problem C.
- **Science & abstract reasoning (ARC Prize / Vals AI / AA, Nov 2026; M):** Astra is #1 on `ARC-AGI-2` (95.8%), `ARC-AGI-3` (100% adapter / 70.3% standard), `Vals Science` (68.4%), `Terminal-Bench-Science` (71.4–78.6%), and `AA-3D` (1318). Weak on Vals Legal/Finance/Tax (22nd–55th).

### Caveats & practitioner consensus on GPT-6.2 (A, M, P+)
- **Coding regression / omission caveat:** AA Coding Agent Index shows GPT-6.2 Astra flat with GPT-6 Astra and **GPT-6.2 Sol down 3 points vs GPT-6.1 Sol** (14-point drop on `SWE-Atlas-QnA-AA` from omitting key facts). OpenAI's own launch post also flags that both 6.2 models were more likely to omit obstacles (like a missing file) that blocked work.
- **Subscription quota tightening (Nov 26, 2026; P+/A):** OpenAI adjusted ChatGPT/Codex usage consumption so **Astra hits limits ~40% faster and Sol ~25% faster**. On Plus, Sol allows ~17–180 msgs/5h vs Astra's ~6–50 msgs/5h vs Luna's 350–3,000.
- **Behavioral feel (P+):** Very literal, incremental edit-and-test cadence, token-frugal (0.35× output tokens on Agent Duel), strong at algorithmic/scientific rigor, but more terse/abrupt in writing and more prone to stopping early or over-engineering literal specs than Opus/Fable.

---

## Claude family (Anthropic) — retained from 2026-11-14 review

Models: Fable 5.2 (launched 2026-11-09), Opus 5.5, Sonnet 5.5, Haiku 5.5.

### Claude task evidence (A, M, P+)
- **Fable 5.2 vs Opus 5.5:** FrontierSWE v2 (`max`): Fable 69.9, Opus 62.3, Sonnet 61.9 (A). FrontierCode 2.0: Fable `high` 45.3 ≈ Opus `max` 45.5 at ~half the cost; Fable `xhigh` 49.1–50.2; Fable `max` dropped to 45.7 ($44.70, 22 timeouts → 44.4) (A). CursorBench 4.0: Fable `low` 53.2 / `med` 54.8 / `high` 56.9 / `xhigh` 56.3 / `max` 60.0 vs Opus `max` 57.8 (A).
- **AA Index by effort (Atomic Agent, Nov 10; M):** Fable `low` 54 ($3.10, 6.5m), `med` 56 ($3.80, 8.3m), `high` 62 ($9.08, 17.7m), `xhigh` 62 ($14.83, 26.3m), `max` 65 ($26.54, 45.0m); Opus `med` 48 ($2.45, 7.1m), `high` 52 ($3.46, 9.5m), `max` 59 ($10.04, 25.1m).
- **Context limit trap on Fable (ProgramBench, A):** Opus scored 91.2 vs Fable 85.6 because Fable ran out of its 1M context on 68% of tasks (vs Opus 39%). Told remaining context, Fable jumped to 91.6.
- **Games, 3D, visual polish (Stefan 3D AI 11 tasks, Remote Labor Index 41.3 vs 21.3, BenchCAD 83.5 vs 65.3, SWE-bench Multimodal 74.1 vs 61.4; A, M, P+):** Fable wins look/finish at ~2× cost; Opus `xhigh`/`max` matches on rubric/logic correctness (`eval-forge/opus-v-fable`: Opus `max` 89.9 [$87] vs Fable `xhigh` 86.8 [$111] vs Opus `xhigh` 84.0 [$39]) and avoids Fable's slowness.
- **Fable quirks (System Card + P+):** Stops early in 6–13% of sessions ("finish the whole task" halves it at +30% output tokens); over-cautious ("hall monitor") if cautious notes accumulate; makes confident unsupported claims at low effort (ask for evidence); spawns review subagents at `xhigh`/`max`; slow at `high`+.
- **Claude subscriber limits (A):** Max/Ultra/premium Team cap Fable at 50% of the shared weekly limit; Opus and Sonnet share the all-models weekly limit; subagents count against the same limit. API prices: Fable $8/$40, Opus $4/$20, Sonnet $2/$10, Haiku $0.10/$0.50 ($0.50/$2.50 >100K); fast mode 2×.

---

## Sources

### Added 2026-12-01 (Gemini 4 & GPT-6)
- **Google DeepMind & Docs:** [Introducing Gemini 4 Neon](https://deepmind.google/blog/introducing-gemini-4-neon) (2026-11-18), [Gemini 4 Neon Model Card](https://deepmind.google/models/model-cards/gemini-4-neon) & [Eval Methodology](https://deepmind.google/models/evals-methodology/gemini-4-neon), [Gemini 4 Hydrogen Model Card](https://deepmind.google/models/model-cards/gemini-4-hydrogen/) (2026-11-12), [What's new in Gemini 4 Hydrogen](https://aistudio.google.com/docs/whats-new-gemini-4-hydrogen), [Gemini Thinking Levels Docs](https://aistudio.google.com/docs/thinking)
- **OpenAI & Docs:** [GPT-6.2 Astra & Sol in Codex/Work](https://developers.openai.com/codex/whats-new/gpt-62-astra-sol) (2026-11-17)
- **Independent benchmarks & evaluations:**
  - [Artificial Analysis: Gemini 4 Neon](https://artificialanalysis.ai/articles/gemini-4-neon-intelligence-gain) (2026-11-18) & [GPT-6.2 Astra/Sol](https://artificialanalysis.ai/articles/openai-has-the-2-model-in-the-intelligence-index-with-the-release-of-gpt-6-2-astra-and-gpt-6-2-sol) (2026-11-17)
  - [ARC Prize: GPT-6.2 Astra & Sol](https://arcprize.org/results/openai-gpt-6-2) (2026-11-17)
  - [Bito: Neon vs Carbon/Hydrogen](https://bito.ai/blog/gemini-4-neon-vs-carbon-hydrogen/), [Neon vs Claude Opus/Sonnet/Haiku](https://bito.ai/blog/gemini-4-neon-vs-claude-opus-sonnet-haiku/), [Hydrogen vs 3.8 Flash/Carbon/Argon](https://bito.ai/blog/gemini-4-hydrogen-vs-3-8-flash-carbon-argon), [GPT-6.2 Sol/Astra vs Claude](https://bito.ai/blog/gpt-6-2-sol-astra-vs-claude-opus-fable-gpt-6-1-sol/) (2026-11-13 to 11-19)
  - [Plotly: Gemini 4 Neon vs Carbon vs Hydrogen vs Claude/GPT](https://plotly.com/blog/gemini-4-neon-vs-carbon-vs-hydrogen) (2026-11-25)
  - [Braintrust: Fable 5.2, Opus 5.5, and GPT-6.2 coding agents](https://www.braintrust.dev/evals/fable-52-vs-gpt-62-coding-agents) (2026-11-25)
  - [VulcanBench: GPT-6.2 Sol across effort levels](https://vulcanbench.com/benchmarks/swe-v4-gpt62-sol-v331.html) (2026-11-19)
  - [CodeRabbit: Fable 5.2 vs GPT-6.2 Astra/Sol code review](https://www.coderabbit.ai/blog/fable-5-2-vs-gpt-6-2-astra-sol) (2026-11-20)
  - [MindStudio: KingBench 4 (Neon vs Opus/Fable/GPT-6.2)](https://www.mindstudio.ai/blog/gemini-4-neon-vs-claude-opus-gpt-6-2) (2026-11-19)
  - [Flavio Copes: Neon vs Opus 5.5](https://flaviocopes.com/gemini-4-neon/) & [high vs xhigh review](https://flaviocopes.com/gemini-4-neon-review/) (2026-11-19, 11-23)
  - [Respan: GPT Models Comparison](https://www.respan.ai/articles/gpt-models-comparison), [GPT-6 Sol vs Terra vs Luna vs Astra](https://www.respan.ai/articles/gpt-6-sol-vs-luna-vs-astra), [Gemini 4 Hydrogen vs Argon vs Carbon](https://www.respan.ai/articles/gemini-4-hydrogen-vs-argon-vs-carbon)
  - [One AI API Key: GPT-6.2 coding agents & effort tiers](https://oneaiapikey.com/resources/blog/gpt-6-2-coding-agents) (2026-11-18)
  - [CodingFleet: GPT-6.2 Astra vs Fable 5.2](https://codingfleet.com/blog/gpt-6-2-astra-vs-claude-fable-5-2) (2026-11-23)
  - [Ofox: Neon vs Opus 5.5 vs Sol 6.2](https://ofox.ai/blog/gemini-4-neon-vs-claude-opus-5-5-vs-gpt-6-2-sol) (2026-11-19)
  - [OmniaKey: Neon vs Hydrogen](https://omniakey.com/blog/gemini-4-neon-vs-hydrogen) (2026-11-26)
  - [LeanOps: Codex reasoning effort & limits](https://leanopstech.com/blog/codex-reasoning-effort-models/) (2026-11-18)
  - [Sulat / FindGoodAI: Philipp Schmid's Neon context-engineering notes](https://news.sulat.com/2026/11/27/gemini-neon-agent-habits) (2026-11-26)
- **Practitioner threads (P / P+):**
  - HN: [OpenAI cuts GPT-6.2 usage & Agent Duel OpenCode token ratios](https://news.ycombinator.com/item?id=50651117) (2026-11-26), [Gemini 4 Neon #1 MEI](https://news.ycombinator.com/item?id=50568130) & [Claude vs Neon](https://news.ycombinator.com/item?id=50673652)
  - Reddit: [Opus 5.5 vs Neon telemetry](https://www.reddit.com/r/ClaudeAI/comments/1y63opq/claude_opus_55_vs_gemini_4_neon_for_coding/) (2026-11-26), [AGC078 medium effort battle](https://www.reddit.com/r/codex/comments/1y23g8g/the_battle_of_the_medium_efforts_in_pure/) (2026-11-21), [Neon vs Hydrogen](https://www.reddit.com/r/google_antigravity/comments/1y4d2wv/gemini_4_neon_vs_gemini_4_hydrogen_which_is/) (2026-11-24), [GPT-6.2 coding thread](https://www.reddit.com/r/codex/comments/1xys0fr/gpt_62_astra_is_equivalent_to_6_in_coding_62_sol) (2026-11-17)
- **Local OpenCode measurements (2026-12-01):** 74-command shell/auto-guard benchmark through local OpenCode 2.4.3 `/api/experimental/generate/text`.

### Retained from 2026-11-14 (Claude)
- Anthropic: [Claude Fable 5.2 & Mythos 5.2 System Card](https://assets.claude.com/27d60918d218125e7504bc7354c4b4626ec56b11.pdf), [Effort docs](https://platform.claude.com/docs/en/build-with-claude/effort), [Fable page](https://www.anthropic.com/claude/fable), [Fable on your plan](https://support.claude.com/en/articles/15424964-claude-fable-models-on-your-plan), [Claude Code model config](https://code.claude.com/docs/en/model-config), [Claude Code subagents](https://code.claude.com/docs/en/sub-agents)
- Independent: Moe Lueker, ContextBolt, Atomic Agent, Matt Shumer, Scale My Vibe, Max Quimby, [eval-forge/opus-v-fable](https://github.com/eval-forge/opus-v-fable), João Queirós / Pat Simmons, AI Fire, tokn.watch, Stefan 3D AI (11 Blender/Three.js tasks).

---

## Open questions

- How does Astra 6.3 compare on real PR review precision, frontend taste and release-video edits at matched budgets? Which effort levels minimize end-to-end latency once retries are counted?
- Very few controlled head-to-heads run all three labs inside the **exact same** harness (e.g. OpenCode) at matched effort (`medium` and `high`) on multi-file real-repo PRs — Agent Duel is the closest live signal so far.
- No rigorous head-to-head on **Neon vs Opus vs Sol** specifically for adversarial PR code review precision/recall (CodeRabbit covered Fable/Astra/Sol, not Neon/Opus).
- Gemini 4 Neon vs Hydrogen on long (>100-turn) OpenCode sessions with compaction hasn't been systematically benchmarked yet.
- Exact per-model weekly burn rates remain unpublished for both Claude Max/Team and ChatGPT Plus/Pro after OpenAI's Nov 26 tightening.
- Whether Neon's "fewer grep/verify steps than Opus" pattern disappears when given an explicit closeout checklist.
