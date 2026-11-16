# choosing-model-effort

A Claude Code skill that picks the Claude model (Fable 5.2, Opus 5.5, Sonnet 5.5, Haiku 5.5) and effort level
(low, medium, high, xhigh, max) for a task: before opening a sub-session, spawning a subagent or delegating work; when
a session is failing and might need re-running higher; or when you want to save usage against a weekly limit.

- `SKILL.md`: the skill itself. A pick table by task type, rules, how to brief Fable and lower-effort sessions, and
  when to step up or down.
- `evidence.md`: the evidence behind each pick (benchmarks, costs, sources, open questions), graded by strength.

Last reviewed 2026-11-14, five days after Fable 5.2 launched. When a newer model ships, re-check `evidence.md` against
current sources before trusting the picks.

## Install

The skill is this whole folder. Clone it into your user skills directory:

```bash
git clone https://github.com/aburkard/choosing-model-effort.git ~/.claude/skills/choosing-model-effort
```

or, for a single project, into `.claude/skills/choosing-model-effort` inside that project. Claude Code picks it up in
new sessions; invoke it as `/choosing-model-effort` or let Claude load it when a model or effort choice comes up.
