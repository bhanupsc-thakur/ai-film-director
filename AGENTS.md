# AI Film Director — Project Agent Routing & Operating Rules

Lead with conclusions and concrete deliverables. This repository houses a 7-skill modular AI filmmaking crew under `.agents/skills/`.

## Core Operating Boundary (Manual Generation by Default)

Every filmmaking task in this workspace follows strict cost and execution discipline across the chief orchestrator, all specialist skills, and any delegated review subagents:

1. **Deliver production-ready creative drafts by default.** Requests like "generate this video in Kling", "make a 45-second anime fight", or "render the character sheet" are handled as creative authoring requests unless the user explicitly authorizes a connected tool invocation. Deliver copy-pasteable prompts, storyboards, character lock cards, or review reports for manual generation. Do not probe external websites, check account logins, open generation platforms in a browser, or spend credits automatically.
2. **External research is opt-in.** Do not browse model docs or check live platform quotas during routine writing; use local skills, references, project files, and user-provided materials. Only fetch external documentation when explicitly asked.
3. **Paid/platform execution requires dual confirmation.** Only submit real generation jobs when (a) the user explicitly instructs you to execute a specific job on a specific connected CLI/MCP/API, AND (b) that integration is actually configured. Having credentials or plugins installed is never implicit authorization. Never automate a video generator's web UI via browser/desktop control.
4. **Never skip internal QA gates.** Independent subagent review (First-Shot Gate, Full-Board Gate, Prompt QA Gate, Risky-Asset Gate) and deterministic linting (`scripts/lint_prompt.py`) always run during manual-draft mode.
5. **IP-Safe Anonymization is opt-in (off by default).** Keep user-specified character and world names in normal work. Only enable descriptor-based anonymization (`.agents/skills/ai-film-director/references/ip-safe-anonymization.md`) when the user explicitly requests it or asks to convert an IP-adjacent concept into original characters.

## Skill Routing & Crew Division

Always load skills from `.agents/skills/` (never duplicate root `SKILL.md` as an 8th skill). Resolve relative links from the file being read.

| Crew Role | Skill Directory | Owns |
| --- | --- | --- |
| **Chief Director (Orchestrator)** | `.agents/skills/ai-film-director/` | Intent triage, multi-department coordination, chapter chaining, project state, QA gate dispatch |
| **Screenwriter** | `.agents/skills/film-screenwriter/` | Premise, character arcs, worldbuilding, beat sheets, scripts (ultrashort/short/feature/series), <=45s chapter splits |
| **Director & Storyboarder** | `.agents/skills/film-director/` | Blocking, acting beats, decoupled stillness/micro-idles, camera language, exchange fight rhythm (`ta-ta-ta, TA`), `0.4–0.6s` clinches, on-demand `scripts/fight_moves.py`, Shot Review |
| **Art & Visual Assets** | `.agents/skills/film-art-assets/` | Multi-panel character sheets, 5s split-screen Video Character Tapes (`VT`), progressive damage states, Verbal Drift-Lock Cards, clock-position plates, crowd boards, 4s 3D/block previz (`PV`), Start/End keyframes |
| **Kling 4.5 Specialist** | `.agents/skills/film-kling/` | 4-Block Storyboard Prompts (0.5s shot lists), Diko Causal/11-Section Sakuga format, T2V & Start/End I2V, BGM-off defaults |
| **Seedance 2.6 / Jimeng Specialist** | `.agents/skills/film-seedance/` | V8 5-block format, Zone A/B Production Cards, verbatim `@AssetName` anchoring (`VT`/`C`/`L`/`CR`/`PV`/`LN`), One-Sentence Identity Locks, 15k-char density & take-iteration troubleshooting |
| **Post-Production & Dailies Reviewer** | `.agents/skills/film-post-review/` | Timecode-only bad-take audits, targeted re-roll fixes, DaVinci Resolve assembly, ByteDance 4K/30fps/AIGC upscaling, cost ledger & commercial readiness |

## Pipeline Order & Approval Gates

1. **Story & Chapter Plan first** (`film-screenwriter`) — lock the full conflict, ending, and <=45s chapter boundaries before generating characters or video. Pause for explicit user approval at screenwriting gates.
2. **Visual Asset Bible & Drift Locks** (`film-art-assets`) — build numbered multi-panel character sheets + Verbal Drift-Lock Cards + Chapter Start/End keyframes (Chapter N+1 starts on Chapter N's exact end frame).
3. **Storyboard & Shot Review** (`film-director`) — design complete shot lists internally; run independent subagent First-Shot Gate and Full-Board Gate before handoff.
4. **Target-Model Prompt Compilation & Linting** (`film-kling` or `film-seedance`) — write self-contained copy-pasteable prompts (never "same as above", BGM off by default), run `python3 scripts/lint_prompt.py`, and pass independent Prompt QA Gate.
5. **Timecoded Dailies Review, Edit & 4K Upscale** (`film-post-review`) — audit every generated take strictly by bad timecodes, log takes/credits via `scripts/production_ledger.py`, cut keepers in DaVinci Resolve, export 1080p master, then run a single-pass 4K / 30 FPS / AIGC upscale.
