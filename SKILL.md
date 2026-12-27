---
name: ai-film-director
description: "Repository entry skill for the 7-module AI Film Director crew: screenwriting, storyboarding & fight choreography, character sheets & drift-locks, Kling 4.5 & Seedance V8 prompts, automated prompt linting, timecoded dailies review, and 4K post-production."
---

# AI Film Director (Repository Entry)

## Installing or Upgrading the Crew

When the user explicitly asks to install or upgrade this repository's skills, follow [README.md](README.md#installation):

- Install all 7 sibling skills from `.agents/skills/` into the agent's skill directory (`~/.claude/skills`, `~/.agents/skills`, or a project-local `.agents/skills/`).
- Prefer running `python3 scripts/install.py --target <claude|agents|cursor>` (or `--dest <path>`), then verify with `--check`.
- **Never** copy this root `SKILL.md` as an 8th skill—it is only the repository-root entry point for agents working directly inside this checkout.
- Only install when explicitly asked; do not install during browsing, Q&A, or normal filmmaking tasks.

## Directing a Film From This Checkout

Read and execute the full orchestrator instructions in [.agents/skills/ai-film-director/SKILL.md](.agents/skills/ai-film-director/SKILL.md), resolving all relative references from that directory. Dispatch specialist tasks to the sibling skills under `.agents/skills/`:

- `film-screenwriter` — Story, scripts, dialogue, <=45s chapter splitting
- `film-director` — Blocking, camera, acting, animation, fight choreography, Shot Review
- `film-art-assets` — Character sheets (Nano Banana 3 / GPT Image / MJ), drift-locks, Start/End chapter keyframes
- `film-kling` — Kling 4.5 4-Block storyboard prompts & 11-Section sakuga prompts
- `film-seedance` — Seedance V8 5-block prompts & Zone A/B production cards
- `film-post-review` — Timecode-only dailies audits, DaVinci Resolve cut, ByteDance 4K/30fps upscale, cost ledger

Manual generation is always the default. IP-safe anonymization is off by default unless explicitly requested.
