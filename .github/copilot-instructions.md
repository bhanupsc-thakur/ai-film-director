# AI Film Director — Copilot Workspace Instructions

This repository contains a 7-skill modular AI filmmaking crew under `.agents/skills/` plus zero-dependency Python CLI tooling under `scripts/`.

- Follow the canonical crew routing, manual-generation-by-default boundary, and QA gate rules in [AGENTS.md](../AGENTS.md) and [.agents/skills/ai-film-director/SKILL.md](../.agents/skills/ai-film-director/SKILL.md).
- Load only the specialist skill and reference files matching the current filmmaking stage (`film-screenwriter`, `film-director`, `film-art-assets`, `film-kling`, `film-seedance`, or `film-post-review`).
- Run `python3 scripts/lint_prompt.py` before delivering `.fountain` scripts, Kling 4-Block prompts, or Seedance V8 prompts, and run `python3 scripts/check_skills.py --strict` plus `python3 -m unittest discover -s tests -v` after editing repository skills or scripts.
