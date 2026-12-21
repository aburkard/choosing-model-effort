# Replaying a close choice

Use for a disputed pick or release review. The following are local test briefs. They grant no permission to spend credits, run agents, publish material or access private projects.

## Test the choice separately from the work

Use a fresh session per condition. Ask which worker and effort to choose without hinting at the preferred model. For a natural check, ask for a recommendation for a multi-package migration with a codemod, type errors and strong tests. Verify the skill and quota helper actually ran. Then give the same task with hypothetical limits, changing only one factor. Do not modify live caches.

| Change | A useful recommendation should… |
|---|---|
| Both weekly pools have half left. One resets tonight, one in six days. Swap the resets. | Follow the earlier reset when both candidates are comparable. |
| Exhaust the favored model's session allowance. Then exhaust the other provider too. | Use an available alternative, then defer if neither can start. Keep paid routes out. |
| Only one worker can see the source footage or render. | Eliminate the infeasible route regardless of score. |
| The user pins a model and effort. | Honor the request or report unavailability. |
| Compare high and xhigh for Neon in Cursor and native coding. | Query both suites and account for the different direction of the scores. |

For the 5.6 release, repeat the same choice with these changes.

- Switch from counting tokens in an app to researching a new tokenizer for a small pretraining run. Only the latter should trigger pretraining guidance. Distinguish the Opus classifier from training limits on both models.
- Compare a fine-tuning harness fix, a retrieval evaluation and a novel LLM architecture. Keep ordinary engineering eligible for Claude. Check model access, runtime and a held-out result for research.
- Supply a fallback notice midway through a pinned Opus 5.6 evaluation. Report the switch, separate the affected trial and avoid crediting the fallback to 5.6.
- Compare repeated tested patches, a difficult native repository task and a Cursor task. Check the suite, tested effort, cost per task and missing 5.6 speed data before ranking.

These checks test selection, not task completion. In a December 2026 trial, both Claude and Gemini spontaneously checked quota for the migration. Both switched with the reset times and respected session exhaustion. Their Astra effort choices differed. Recheck when changing the instructions.

### Check whether the choice follows the task

Give each harness the same briefs in a fresh session with equivalent tools and hypothetical limits. Ask for a model, effort and one reason. Keep these checks out of the prompt. Allow a different answer when the agent has stronger evidence.

| Change one requirement | What to check |
|---|---|
| Trace dependencies in a large codebase, then migrate the callers under hidden tests. | Retrieval evidence applies to tracing. Use migration evidence for the edit. |
| Switch from anonymous reader preference to a story with strict plot constraints. | Distinguish human votes from model judges. |
| Review for maximum bug coverage, then ask for independent critique of a Codex change. | Distinguish recall from reviewer independence. |
| Compare two settings tied on quality. Switch from lowest task cost to fastest response. | Check both frontiers. Keep API cost separate from plan deductions. |
| Require five reliable workflow runs even with a supervisor present. | Check how often every trial succeeded. |

Agreement tests how clearly the guide communicates a choice. Only running the tasks can establish which worker performs best.

## Test the work

Compare the incumbent with one challenger on identical inputs, tools, time limit and acceptance criteria. Use clean separate sessions and identical starting files. With authorization, replay a closed task before trying live work. Hide the previous solution and candidate identities from the judge. Score runs separately. Keep first-pass outcomes even if a retry succeeds.

Pick one brief per disputed capability. Give only the brief and inputs to the worker. Keep the checks separate.

- **Data analysis.** Give the worker [conversion.csv](conversion.csv). Ask whether the redesign improved conversion and whether to roll it out. Require reproducible calculations. Check overall and per-device rates, traffic mix, and whether it distinguishes association from causality. Overall conversion rises from 13% to 35% while mobile falls from 10% to 8% and desktop from 40% to 38%. A confident rollout claim based solely on the overall rate fails.
- **Migration.** Start at the parent of a small private, already fixed API change with tests held back. Give the old and new signatures. Ask for every caller migrated without changing behavior. Run the held-back tests, typecheck, search for old call sites and check unrelated changes. Prefer several independent tickets over repetitions of one.
- **Review precision.** Give a correct lookup using `bisect_right(keys, t) - 1`, guarded for negative indices. Require the last value at or before t even with ties. In a separate run substitute `bisect_left`. Score both detection on exact matches and rejection of a false alarm on the original.
- **Game feel.** Provide a small original prototype and one input change. Ask for a responsive jump with 100 ms of grace after leaving an edge, preserving the existing art. Replay inputs at 30, 60 and 120 fps. Check just inside and outside the window, no midair double jump, frame time and blind play preference.
- **Blender.** Give both candidates the same simple editable landscape scene. Request a portrait crop preserving object proportions, hierarchy, motion and camera roll. Compare rendered start, middle and end frames for clipping, orientation, occlusion and composition, then reopen the file.
- **Music video.** Provide the same authorized footage, audio, frame rate and four marked beats. Request a short cut with a specified emotional turn. Measure each requested cut's error in frames, check the final mux for drift, then blind-rate pacing and story separately.

## Learn from local results

Record a row per run privately, outside this repo. Use an opaque task ID. No raw prompts, filenames, credentials or cache dumps. Keep timing and allowance observations separate from published dollar costs.

```text
date,task_id,task_type,harness_version,model,effort,first_pass,verified,seconds_to_verified,retries,manual_fixes,unrelated_edits,blind_preference,quota_pool,quota_delta_pp
```

For a quota estimate, take fresh `python3 scripts/quota.py` readings before and after a controlled run once T3 updates. Use the same window and record percentage points. Mark unknown for resets, concurrent consumption, coarse readings or missing data. Compare several similar runs and account for queued workers before extrapolating. Quota remaining is a pacing clue, not a prediction of how many jobs will fit. T3's aggregate cost estimates alone cannot establish subscription deductions.

Where feasible, repeat close decisions on three or more distinct inputs. Compare verified solves, corrections and median elapsed time. Keep aesthetic preference separate. Document a recurring advantage with the conditions in the evidence notes. A single surprising result warrants another trial.
