# AI Film Director — Claude Code Guide

This repository provides a 7-skill AI film crew located under `.agents/skills/` (installable into `~/.claude/skills` via `python3 scripts/install.py --target claude`).

Follow the full routing, quality-gate, and manual-generation-by-default rules in [AGENTS.md](AGENTS.md) and [.agents/skills/ai-film-director/SKILL.md](.agents/skills/ai-film-director/SKILL.md).

## Quick Operational Summary

- **Order of production**: Story & <=45s Chapter Plan (`film-screenwriter`, wait for user approval) → Character Sheets + Verbal Drift-Lock Cards + Start/End Chapter Keyframes (`film-art-assets`) → Storyboard + Internal Shot Review (`film-director`) → Self-Contained Video Prompts + `scripts/lint_prompt.py` + Prompt QA (`film-kling` / `film-seedance`) → Timecoded Dailies Audit + Ledger + DaVinci/4K Upscale (`film-post-review`).
- **Default to manual generation**: Deliver clean, copy-pasteable prompts and production docs. Never run paid generation APIs or automate generator websites unless explicitly authorized for a connected CLI/MCP.
- **No shortcuts in prompts**: Re-state every character's full visual spec and drift-lock rules in every chapter prompt (never write "same as above"). Disable BGM/text/UI by default so music is mixed cleanly in post.
- **Automated checks before delivery**:
  - Lint Fountain `.fountain` scripts: `python3 scripts/lint_prompt.py --mode fountain path/to/script.fountain`
  - Lint Kling 4-block prompts: `python3 scripts/lint_prompt.py --mode kling path/to/prompt.txt`
  - Lint Seedance V8 prompts: `python3 scripts/lint_prompt.py --mode seedance --assets "C01A_Hero,L01_Rooftop" path/to/prompt.txt`
  - Query fight moves / build `ta-ta-ta, TA` exchange: `python3 scripts/fight_moves.py --exchange 4 --styles "dagger-cqc,judo-wrestling" --markdown`
  - Log takes & costs: `python3 scripts/production_ledger.py --help`
  - Verify skills & installation: `python3 scripts/check_skills.py --strict` and `python3 scripts/install.py --target claude --check`
