# AI Film Director — Gemini CLI & Antigravity Guide

This repository provides a 7-skill AI filmmaking crew located under `.agents/skills/` (installable into `~/.gemini/skills` via `python3 scripts/install.py --target gemini`, or `~/.agents/skills` via `--target agents`).

Follow the canonical routing, manual-generation-by-default boundary, and QA gate rules in [AGENTS.md](AGENTS.md) and [.agents/skills/ai-film-director/SKILL.md](.agents/skills/ai-film-director/SKILL.md).

## Quick Operational Summary

- **Order of production**: Story, Fountain script & <=45s Chapter Plan (`film-screenwriter`, wait for user approval) → Multi-panel Character Sheets + Verbal Drift-Lock Cards + Start/End Chapter Keyframes (`film-art-assets`) → Blocking, Fight Choreography & Internal Shot Review (`film-director`) → Self-Contained Video Prompts + `scripts/lint_prompt.py` + Prompt QA (`film-kling` / `film-seedance`) → Timecoded Dailies Audit + Ledger + DaVinci/4K Upscale (`film-post-review`).
- **Default to manual generation**: Deliver clean, copy-pasteable scripts, character prompts, video prompts, or dailies reviews. Never call paid generation APIs or automate generator web UIs unless explicitly authorized for a connected CLI/MCP.
- **No shortcuts in prompts**: Re-state every character's full Verbal Drift-Lock Card and fixed spatial/color rules in every chapter prompt (never write `"same as above"`). Keep BGM, subtitles, and UI OFF by default.
- **Zero-dependency CLI checks**:
  - Lint Fountain `.fountain` scripts: `python3 scripts/lint_prompt.py --mode fountain path/to/script.fountain`
  - Lint Kling 4-block prompts: `python3 scripts/lint_prompt.py --mode kling [--chained] path/to/prompt.txt`
  - Lint Seedance V8 prompts: `python3 scripts/lint_prompt.py --mode seedance --assets "C01A_Hero,L01_Rooftop" path/to/prompt.txt`
  - Query fight moves / build `ta-ta-ta, TA` exchange: `python3 scripts/fight_moves.py --exchange 4 --styles "dagger-cqc,judo-wrestling" --markdown`
  - Export a single-file bundle for Gemini Gems / web chat: `python3 scripts/export_bundle.py --preset full --out ai-film-director-bundle.md`
  - Verify skills & installation: `python3 scripts/check_skills.py --strict` and `python3 scripts/install.py --target gemini --check`
