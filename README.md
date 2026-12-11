# choosing-model-effort

An agent skill for picking the right model and reasoning effort level across **Claude** (Fable 5.2, Opus 5.5, Sonnet 5.5, Haiku 5.5), **Gemini** (4 Neon, 4 Hydrogen, 4 Carbon, 3.6 Flash, 3.5 Flash-Lite), and **OpenAI** (GPT-6.3 Astra, GPT-6.2 Sol, GPT-6.1 Terra, GPT-6 Luna) — before launching sub-sessions or subagents, when escalating a stalled run, or when balancing speed, API cost, and subscription limits.

- `SKILL.md`: the skill itself — cross-provider pick table, per-provider ladders, briefing habits, and step-up/step-down rules.
- `evidence.md`: graded benchmark data, pricing, effort curves, practitioner consensus, sources, and open questions.

GPT-6.3 Astra updated 2026-12-11, including fixed effort levels, Persistent mode and media workflows. Other families were last reviewed 2026-12-01. When a newer model wave ships, re-check `evidence.md` against current sources before trusting the picks.

## Install

Clone into your user skills directory (and optionally symlink for Codex):

```bash
git clone https://github.com/aburkard/choosing-model-effort.git ~/.claude/skills/choosing-model-effort
ln -s ~/.claude/skills/choosing-model-effort ~/.agents/skills/choosing-model-effort
```

Works in Claude Code (`~/.claude/skills/`), Codex (`~/.agents/skills/`), and OpenCode (reads both and deduplicates by skill ID).
