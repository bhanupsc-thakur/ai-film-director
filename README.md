# AI Film Director

**A modular 7-skill AI filmmaking crew + deterministic CLI toolkit focused on 2D anime & cinematic shorts (Kling 4.5 & Seedance 2.6), built to run natively on Claude, Google Gemini, OpenAI, Cursor, and GitHub Copilot (CLI, IDE, Web UI, or raw API).**

Turn any story idea, character sheet, or action sequence into a disciplined, multi-chapter film production pipeline—combining **Diko's** multi-agent film crew & QA gates, **DeRonin's** battle-tested 4-Block Kling 4.5 workflow & 4K post-production, **`screenwriting-skills` dramaturgy** (Egri, McKee, Truby 7/22 organic anatomy, Cron's third rail, Genre Anatomy, Japanese *Kishōtenketsu*, Series Engines, and Fountain `.fountain` screenplays), and **Higgsfield *Arena Zero 2* Seedance 2.6 production craft** (5s video character tapes, 3D/block previz with anti-bleed, exchange fight rhythm, and zero-bloat CLI move lookup)—backed by **automated screenplay & prompt linting**, **skill compliance checks**, **standalone Web/API prompt bundles**, and **take/cost ledger tracking**.

---

## Works With Every Major LLM Provider

| Provider / Surface | Native Entry / Integration | Install / Usage |
| --- | --- | --- |
| **Anthropic Claude Code** | [`CLAUDE.md`](CLAUDE.md), [`.claude-plugin/`](.claude-plugin/plugin.json) | `/plugin marketplace add bhanupsc-thakur/ai-film-director` or `python3 scripts/install.py --target claude` |
| **OpenAI Codex / ChatGPT Desktop** | [`AGENTS.md`](AGENTS.md), [`.codex-plugin/`](.codex-plugin/plugin.json), `agents/openai.yaml` | `codex plugin marketplace add bhanupsc-thakur/ai-film-director` or `python3 scripts/install.py --target agents` |
| **Google Gemini CLI & Antigravity** | [`GEMINI.md`](GEMINI.md), [`AGENTS.md`](AGENTS.md), `.agents/skills/` | `python3 scripts/install.py --target gemini` (Gemini CLI) or `--target agents` (Antigravity) |
| **Cursor & GitHub Copilot** | [`.github/copilot-instructions.md`](.github/copilot-instructions.md), `.agents/skills/` | `python3 scripts/install.py --target cursor` (or open cloned repo directly) |
| **Claude Projects / Gemini Gems / Custom GPTs / Raw APIs** | [`llms.txt`](llms.txt) + [`scripts/export_bundle.py`](scripts/export_bundle.py) | Export single-file role packs (`--preset writer|kling|seedance|full`, `--no-refs`, `--include-moves`) to upload or pass as `system` prompt |

---

## Why This Repo Exists (What It Upgrades)

| Dimension | Baseline Workflows | **AI Film Director (`bhanupsc-thakur/ai-film-director`)** |
| --- | --- | --- |
| **Screenwriting & Dramaturgy** | Light outline prompts or massive un-routed theory dumps | **Task-routed `film-screenwriter`**: Three-Layer Premise Stack, Truby 7/22 Organic Anatomy & Four-Corner Opposition, Genre Anatomy, Series Engines, Japanese *Kishōtenketsu*, subtextual dialogue diagnostics, **Fountain `.fountain` output**, and <=45s chapter chaining |
| **Crew Architecture** | 6 Chinese-only skills ending at prompt writing | **7 English-first skills** adding `film-post-review` (timecoded dailies, DaVinci Resolve assembly, ByteDance 4K/30fps upscale, cost ledger, original-IP commercial audit) |
| **Kling 4.5 & Seedance 2.6 Prompting** | Heavy sakuga prose OR unstructured V8 drafts | **Dual-engine mastery**: Kling **4-Block Storyboard Skeleton** (`HEADER → CHARACTERS → FIXED RULES → SHOT BY SHOT`, Start/End frame chaining) + **Seedance 2.6 V8** (4-type refs `VT`/`C`/`PV`/`LN`, One-Sentence Identity Anchors, exact/zero-count locks, 15k-char density rules & take troubleshooting) |
| **Character & Action Consistency** | Static ref alone or 25k-token move dictionaries bloating context | **Multi-panel sheets + 5s Video Character Tapes (`VT`) + 4s Color-Coded Previz (`PV`) + Verbal Drift-Lock Cards** + progressive damage stages + **zero-bloat CLI move bank** (`scripts/fight_moves.py`, 120 moves / 12 archetypes queried on demand) |
| **Pre-Generation QA** | Manual proofreading (burning credits on 63-cut prompts, previz bleed, or >15k chars) | **Zero-dependency `scripts/lint_prompt.py`** linting **Fountain scripts**, **Kling 4-Block** (cut-density, timeline gaps, >45s, BGM conflicts, multi slow-mo), and **Seedance 2.6 V8** (`@AssetName` exact checks, 15k-char ceiling, previz anti-bleed, CJK spoken-language lock) |
| **Post-Take Economics** | Ad-hoc notes mixing USD & platform credits | **`scripts/production_ledger.py`** tracking takes, keep rate %, bad timecodes, hours, USD spend, and platform upscale credits in separate columns |
| **Cross-Provider Portability** | Single-agent path assumptions | **`CLAUDE.md` + `GEMINI.md` + `AGENTS.md` + Copilot + `llms.txt` + `export_bundle.py` + Claude/Codex plugin marketplaces + `check_skills.py --strict`** |

---

## End-to-End Production Pipeline

```mermaid
flowchart LR
    S["1. Story, Fountain Script & <=45s Chapters\n(film-screenwriter)\n[User Approval Gate + Fountain Lint]"] --> A["2. Sheets, 5s Tapes, Previz,\nDrift-Locks & Keyframes\n(film-art-assets)\n[Gate 3 Risky-Asset QA]"]
    A --> D["3. Blocking, Fights & Shot List\n(film-director + fight_moves.py)\n[Gates 1 & 2 Shot QA]"]
    D --> P["4. Video Prompts + Linting\n(film-kling / film-seedance)\n[lint_prompt.py + Gate 4 QA]"]
    P --> R["5. Timecoded Dailies & Ledger\n(film-post-review)\n[List ONLY Bad Timecodes]"]
    R --> M["6. DaVinci 1080p Cut +\nSeparate Music Mix +\n4K / 30 FPS / AIGC Upscale"]
```

---

## The 7-Skill Film Crew (`.agents/skills/`)

| Skill | Role | Core Responsibilities |
| --- | --- | --- |
| [`ai-film-director`](.agents/skills/ai-film-director/SKILL.md) | **Chief Director / Showrunner** | Triage, multi-department routing, chapter chaining, manual-generation-by-default safety, opt-in IP-safe anonymization, QA gate dispatch |
| [`film-screenwriter`](.agents/skills/film-screenwriter/SKILL.md) | **Master Screenwriter & Chapter Architect** | Three-Layer Premise Stack, Truby 7/22 Organic Anatomy & Four-Corner Opposition, Character/Conflict Escalation, Scene & Subtextual Dialogue Craft, Genre Anatomy, Series Engines, Japanese *Kishōtenketsu*, Fountain `.fountain` output, <=45s chapter splitting, Tier A/B/C Story DNA |
| [`film-director`](.agents/skills/film-director/SKILL.md) | **Director & Fight Choreographer** | 180° screen-side locks, speaker/listener acting, decoupled stillness + micro-idles, exchange fight rhythm (`ta-ta-ta, TA`, cut on hit, `0.4–0.6s` clinches), on-demand `scripts/fight_moves.py`, 3-pass Shot Review |
| [`film-art-assets`](.agents/skills/film-art-assets/SKILL.md) | **Art Dept & Visual Asset Bible** | 6-panel character sheets, **5s split-screen Video Character Tapes (`VT`)**, progressive damage states, Verbal Drift-Lock Cards, clock-position plates (`"design reference only"`), crowd boards (`CR`), **4s color-coded previz (`PV`)**, Start/End keyframes & pre-video still cleanup |
| [`film-kling`](.agents/skills/film-kling/SKILL.md) | **Kling 4.5 Prompt Specialist** | 4-Block Storyboard Skeleton (0.5s shot lists), optional 11-Section Sakuga format, Start/End & First-Frame I2V + T2V, mandatory BGM-off / clean-canvas defaults |
| [`film-seedance`](.agents/skills/film-seedance/SKILL.md) | **Seedance 2.6 / Jimeng Specialist** | V8 5-block format, Zone A/B Production Cards, verbatim `<<@AssetName>>` anchoring (`VT`/`C`/`L`/`CR`/`PV`/`LN`), One-Sentence Identity Anchors, 15k-char density rules & take-iteration troubleshooting |
| [`film-post-review`](.agents/skills/film-post-review/SKILL.md) | **Dailies, Edit & 4K Upscale** | Surgical *"List ONLY bad timecodes"* review, partial-take salvage, DaVinci Resolve assembly, ByteDance 4K/Standard/30fps/AIGC upscale (never 60fps for anime), cost ledger & commercial IP readiness |

---

## Installation

### Option 1: Plugin Marketplace (Claude Code & Codex)

**Claude Code:**
```text
/plugin marketplace add bhanupsc-thakur/ai-film-director
/plugin install ai-film-director@ai-film-director-marketplace
```

**Codex CLI / Desktop:**
```bash
codex plugin marketplace add bhanupsc-thakur/ai-film-director
```

### Option 2: One-Line Agent Install Prompt

Paste this to **Claude Code**, **Codex**, **Gemini CLI**, **Antigravity**, or **Cursor**:

> Clone `https://github.com/bhanupsc-thakur/ai-film-director`, run `scripts/install.py` to install all 7 skills into my agent skill directory, verify 7/7 pass with `--check`, and report the installed path.

### Option 3: Zero-Dependency CLI Installer (Python 3.9+ stdlib only)

```bash
git clone https://github.com/bhanupsc-thakur/ai-film-director.git
cd ai-film-director

# Personal install by provider:
python3 scripts/install.py --target claude          # ~/.claude/skills
python3 scripts/install.py --target agents          # ~/.agents/skills (Codex / Antigravity)
python3 scripts/install.py --target gemini          # ~/.gemini/skills (Gemini CLI)
python3 scripts/install.py --target cursor          # ~/.cursor/skills

# Project-local install inside a cloned repo:
python3 scripts/install.py --target claude-project  # ./.claude/skills
python3 scripts/install.py --target gemini-project  # ./.gemini/skills
python3 scripts/install.py --target project         # ./.agents/skills

# Or any custom directory:
python3 scripts/install.py --dest "/path/to/my-film/.agents/skills"

# Verify 7/7 installed files match byte-for-byte (read-only)
python3 scripts/install.py --target claude --check

# Upgrade later (atomically backs up modified skills before replacing)
python3 scripts/install.py --target claude --update
```

> **Note**: Do NOT manually copy the root `SKILL.md` into your skill directory as an 8th skill—`scripts/install.py` installs the 7 sibling directories under `.agents/skills/` cleanly.

### Option 4: Claude Projects, Gemini Gems, Custom GPTs & Raw APIs (No CLI Needed)

Use [`llms.txt`](llms.txt) directly with web-connected models, or export clean standalone Markdown packs with [`scripts/export_bundle.py`](scripts/export_bundle.py):

```bash
# Export the complete 7-skill crew + all references into one uploadable Markdown file
python3 scripts/export_bundle.py --preset full --out ai-film-director-full.md

# Export a focused role pack (writer, director, art, kling, seedance, or post)
python3 scripts/export_bundle.py --preset writer --out screenwriter-pack.md
python3 scripts/export_bundle.py --preset kling --out kling-crew-pack.md

# Compact SKILL.md-only pack for tight Custom GPT / system-prompt limits
python3 scripts/export_bundle.py --preset full --no-refs --out core-only.md

# Check char / byte / approximate token size before uploading
python3 scripts/export_bundle.py --preset full --stats-only
```

---

## Deterministic CLI Tooling

Every script uses **Python standard library only** (zero external packages, zero network calls).

### 1. Scaffold a Staged Film Project (`scripts/init_project.py`)

```bash
python3 scripts/init_project.py ./ash-courier \
  --title "The Ash Courier" --model kling --chapters 4 --stage full
```

Creates `00_overview/` through `09_master/`, `production-bible.md`, chained `chapters.json` (`CH02.start_frame_ref == CH01.end_frame_ref`), `characters.json`, and `production-ledger.csv`. Re-running never overwrites existing records.

### 2. Lint Scripts & Video Prompts Before Spending Credits (`scripts/lint_prompt.py`)

```bash
# Lint a Fountain (.fountain) screenplay for visual-only craft & format hygiene
python3 scripts/lint_prompt.py --mode fountain examples/ash-courier-ch4.fountain

# Lint a Start+End chained Kling 4.5 4-Block prompt
python3 scripts/lint_prompt.py --mode kling --chained examples/kling-4block-anime-fight.txt

# Lint a standalone Kling 4.5 drama prompt
python3 scripts/lint_prompt.py --mode kling examples/kling-4block-dialogue.txt

# Lint a Seedance 2.6 V8 prompt with video tapes & previz anti-bleed verification
python3 scripts/lint_prompt.py --mode seedance \
  --assets "L01A_RedPit_Midday,VT01B_Sera_Scuffed_5s,VT02A_Voss_Armored_5s,PV04_ClinchThrow_4s" \
  examples/seedance-v8-previz-clinch.txt
```

Mechanically catches:
- **Fountain scripts**: missing scene headings, `"we see"` / `"we hear"` / camera leaks inside spec scripts, unfilmable interiority (`"realizes"`, `"secretly thinks"`), emotional/bloated parenthetical crutches
- **Kling 4-Block**: missing blocks, >45s overruns, timeline gaps/overlaps, **cut-density overflow** (warns >25, errors >32 equivalent shots/45s — preventing the *"63 cuts in 45s"* trap), `"same as above"` shortcuts, BGM-off conflicts, multi slow-motion overuse, missing Start/End chain locks
- **Seedance 2.6 V8**: missing V8 blocks, misspelled/missing/duplicate/unapproved `@AssetName` tags, `@Asset` leaks into shot prose, **15,000-char ceiling** (warn >13.5k, error >15k), **previz clay/mannequin anti-bleed enforcement**, multi slow-motion overuse, and **CJK dialogue spoken-language warnings**

### 3. Zero-Bloat Fight Move Lookup & Exchange Builder (`scripts/fight_moves.py`)

Rather than bloating every prompt with a 700-move dictionary, query `data/fight-moves.json` (120 film-readable moves across 12 archetypes) on demand for ~300 tokens:

```bash
# List all 12 fighting archetypes
python3 scripts/fight_moves.py --list-styles

# Query close/clinch counters for dagger CQC
python3 scripts/fight_moves.py --style dagger-cqc --range clinch --role counter --limit 5

# Generate a storyboard-ready 4-beat "ta-ta-ta, TA" exchange (no neutral resets, explicit physical cost)
python3 scripts/fight_moves.py --exchange 4 --styles "dagger-cqc,judo-wrestling" --seed 42 --markdown
```

### 4. Track Takes, Keep Rate, Bad Timecodes & Spend (`scripts/production_ledger.py`)

```bash
# Log a rejected take with exact failing timecodes
python3 scripts/production_ledger.py add \
  --ledger ./ash-courier/production-ledger.csv \
  --chapter CH04 --take 1 --model "Kling 4.5 Preview" \
  --duration-s 18 --status reject --cost-usd 1.25 --hours 0.20 \
  --bad-timecodes "0:07.0-0:08.5 blade pierced without stopping; 0:09.0 helmet closed" \
  --notes "Reinforced body-to-body stop & OPEN-FACED helmet lock"

# Log final 4K upscale separately in platform credits (never mixed with USD)
python3 scripts/production_ledger.py add \
  --ledger ./ash-courier/production-ledger.csv \
  --chapter MASTER --take 1 --model "ByteDance Upscale 4K/30fps/AIGC" \
  --duration-s 260 --status keep --platform-credits 210.98 --hours 0.50

# Print keep rate, hours, USD spend, and platform credits by chapter
python3 scripts/production_ledger.py summary --ledger ./ash-courier/production-ledger.csv
python3 scripts/production_ledger.py bad-timecodes --ledger ./ash-courier/production-ledger.csv
```

### 5. Validate Skill Compliance & Links (`scripts/check_skills.py`)

```bash
python3 scripts/check_skills.py --strict
```

Enforces `agentskills.io` & Codex rules across all 7 skills: matching kebab-case names, `description <= 1024` chars, `"Use when"` trigger clauses, lean `SKILL.md` size, valid `agents/openai.yaml`, and zero broken relative links across `README.md`, `AGENTS.md`, `CLAUDE.md`, `GEMINI.md`, `llms.txt`, Copilot instructions, and all skills.

---

## Original Worked Examples (`examples/`)

All bundled examples use **100% original characters and scenes** (zero copyrighted IP) and are continuously verified in CI:

- [`examples/ash-courier-ch4.fountain`](examples/ash-courier-ch4.fountain) — Visual-only Fountain screenplay chapter that flows directly into the Kling 4-Block anime duel below (passes `lint_prompt.py --mode fountain`)
- [`examples/character-sheet-lock-card.md`](examples/character-sheet-lock-card.md) — Nano Banana 3 numbered 6-panel character sheet prompt + paired Verbal Drift-Lock Card
- [`examples/kling-4block-anime-fight.txt`](examples/kling-4block-anime-fight.txt) — 18s chained anime duel finale using the 4-Block Skeleton (passes `lint_prompt.py --mode kling --chained`)
- [`examples/kling-4block-dialogue.txt`](examples/kling-4block-dialogue.txt) — 10s live-action nocturnal station dialogue scene using the 4-Block Skeleton (passes `lint_prompt.py --mode kling`)
- [`examples/seedance-v8-ab-card.md`](examples/seedance-v8-ab-card.md) & [`examples/seedance-v8-zone-b.txt`](examples/seedance-v8-zone-b.txt) — Seedance V8 Zone A/B Production Card with verified `<<@AssetName>>` anchoring
- [`examples/seedance-v8-previz-clinch.txt`](examples/seedance-v8-previz-clinch.txt) — Seedance 2.6 clinch reversal using 5s Video Character Tapes (`VT`), smooth mannequin previz (`PV`) with anti-bleed fence, One-Sentence Identity Lock, and `0.6s` beats (passes `lint_prompt.py --mode seedance`)

---

## Example Prompts to Drive the Crew

1. **Lock Premise, Fountain Script & Chapters First**:
   > *"AI Film Director: build our Three-Layer Premise Stack, Truby 7-step spine, and a 3-minute original anime duel split into <=45s continuous chapters in `.fountain` format. Wait for my OK before generating assets."*
2. **Doctor Weak Dialogue or Saggy Act 2**:
   > *"Use `film-screenwriter` to audit this scene's value turn, fix on-the-nose dialogue so it passes the Cover-the-Names test, and check Truby's 6 middle-act components."*
3. **Lock Character Sheets, 5s Tapes & Drift Cards**:
   > *"Keep our approved story and generate 6-panel character sheet + 5s split-screen tape prompts, Verbal Drift-Lock Cards, and Start/End keyframe prompts for Chapters 1–4."*
4. **Compile & Lint Kling 4.5 or Seedance 2.6 Prompts**:
   > *"Keep our confirmed shots and character drift-locks. Write Chapter 4 as a Kling 4.5 4-Block (or Seedance 2.6 V8) prompt with no BGM, query `scripts/fight_moves.py` for the clinch reversal, and lint it with `scripts/lint_prompt.py`."*
5. **Surgical Post-Take Dailies Review**:
   > *"Audit Take #3 of Chapter 4 for action continuity, character consistency, and audio. List ONLY the bad timecodes with the minimal surgical fix."*

---

## Running Tests Locally

```bash
python3 scripts/check_skills.py --strict
python3 -m unittest discover -s tests -v
```

---

## Attribution & License

Released under the [MIT License](LICENSE). See [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md) for credits to Diko (`zhaidike123456ai-ux/diko-ai-film-director` and `asset-story-video-director`), Ronin (`@DeRonin_`), Terry (`jtydhr88/screenwriting-skills`), and Higgsfield Studio's public *Arena Zero 2* production brief.
