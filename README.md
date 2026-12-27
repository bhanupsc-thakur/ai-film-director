# AI Film Director

**A modular 7-skill AI filmmaking crew + deterministic CLI toolkit for Claude Code, Codex, Antigravity, and Cursor.**

Turn any story idea, character sheet, or action sequence into a disciplined, multi-chapter film production pipeline—combining **Diko's** multi-agent film crew & QA gates with **DeRonin's** battle-tested 4-Block Kling 4.5 workflow, **Nano Banana 3** character drift-locks, **Seedance V8** A/B production cards, **automated pre-generation prompt linting**, **timecode-only dailies review**, and **single-pass 4K / 30 FPS post-production**.

---

## Why This Repo Exists (What It Upgrades)

| Dimension | Baseline Workflows | **AI Film Director (`bhanupsc-thakur/ai-film-director`)** |
| --- | --- | --- |
| **Crew Architecture** | 6 Chinese-only skills ending at prompt writing | **7 English-first skills** adding `film-post-review` (timecoded dailies, DaVinci Resolve assembly, ByteDance 4K/30fps upscale, cost ledger, original-IP commercial audit) |
| **Kling 4.5 Prompting** | Heavy 11-section sakuga format OR unstructured prose | **Dual-mode**: Default **DeRonin 4-Block Storyboard Skeleton** (`HEADER → CHARACTERS → FIXED RULES → SHOT BY SHOT` timed to 0.5s, Start+End frame chaining) + optional **Diko Causal / 11-Section Sakuga** mode |
| **Character Consistency** | Reference image alone (helmets close, faces morph, colors shift) | **Numbered 6-panel sheets** (Nano Banana 3 / GPT Image / Diko grids) paired with **Verbal Drift-Lock Cards** rewritten verbatim in Block 2 of every chapter |
| **Pre-Generation QA** | Manual proofreading (burning credits on 63-cut prompts or timeline gaps) | **Zero-dependency `scripts/lint_prompt.py`** mechanically catching cut-density overflow (>25–32 shots/45s), timeline gaps/overlaps, >45s overruns, `"same as above"` shortcuts, BGM conflicts, and `@AssetName` mismatches BEFORE spending a dollar |
| **Post-Take Economics** | Ad-hoc notes mixing USD & platform credits | **`scripts/production_ledger.py`** tracking takes, keep rate %, bad timecodes, hours, USD spend, and platform upscale credits in separate columns |
| **Cross-Agent Support** | Single-agent path assumptions | First-class **`CLAUDE.md` + `AGENTS.md` + `agents/openai.yaml`** and preset installer for **Claude Code, Codex/Antigravity, Cursor, and project-local** workspaces |

---

## End-to-End Production Pipeline

```mermaid
flowchart LR
    S["1. Story & <=45s Chapters\n(film-screenwriter)\n[User Approval Gate]"] --> A["2. Character Sheets, Drift-Locks\n& Start/End Keyframes\n(film-art-assets)\n[Gate 3 Risky-Asset QA]"]
    A --> D["3. Blocking, Fights & Shot List\n(film-director)\n[Gates 1 & 2 Shot QA]"]
    D --> P["4. Video Prompts + Linting\n(film-kling / film-seedance)\n[lint_prompt.py + Gate 4 QA]"]
    P --> R["5. Timecoded Dailies & Ledger\n(film-post-review)\n[List ONLY Bad Timecodes]"]
    R --> M["6. DaVinci 1080p Cut +\nSeparate Music Mix +\n4K / 30 FPS / AIGC Upscale"]
```

---

## The 7-Skill Film Crew (`.agents/skills/`)

| Skill | Role | Core Responsibilities |
| --- | --- | --- |
| [`ai-film-director`](.agents/skills/ai-film-director/SKILL.md) | **Chief Director / Showrunner** | Triage, multi-department routing, chapter chaining, manual-generation-by-default safety, opt-in IP-safe anonymization, QA gate dispatch |
| [`film-screenwriter`](.agents/skills/film-screenwriter/SKILL.md) | **Screenwriter & Chapter Architect** | Visual-only screenwriting red lines, 8-step format scaling, <=45s continuous chapter splitting, Tier A/B/C asset-driven Story DNA |
| [`film-director`](.agents/skills/film-director/SKILL.md) | **Director & Fight Choreographer** | 180° screen-side locks, speaker/listener acting, ~15–22 shots/45s combat pacing, body-to-body distance, fighter-anchored light trails, 3-pass Shot Review |
| [`film-art-assets`](.agents/skills/film-art-assets/SKILL.md) | **Art Dept & Visual Asset Bible** | Nano Banana 3 numbered 6-panel sheets, Diko 3:4 & 16:9 turnarounds, Verbal Drift-Lock Cards, Start+End chapter keyframe chaining, single-frame repair |
| [`film-kling`](.agents/skills/film-kling/SKILL.md) | **Kling 4.5 Prompt Specialist** | 4-Block Storyboard Skeleton (0.5s shot lists), optional 11-Section Sakuga format, Start/End & First-Frame I2V + T2V, mandatory BGM-off / clean-canvas defaults |
| [`film-seedance`](.agents/skills/film-seedance/SKILL.md) | **Seedance / Jimeng Specialist** | V8 5-block format, Zone A/B Production Cards, strict verbatim `<<@AssetName>>` anchoring, timecode vs. action-beat pacing |
| [`film-post-review`](.agents/skills/film-post-review/SKILL.md) | **Dailies, Edit & 4K Upscale** | Surgical *"List ONLY bad timecodes"* review, partial-take salvage, DaVinci Resolve assembly, ByteDance 4K/Standard/30fps/AIGC upscale (never 60fps for anime), cost ledger & commercial IP readiness |

---

## Installation

### Option 1: One-Line Agent Install Prompt

Paste this to **Claude Code**, **Codex**, **Antigravity**, or **Cursor**:

> Clone `https://github.com/bhanupsc-thakur/ai-film-director`, run `scripts/install.py` to install all 7 skills into my agent skill directory, verify 7/7 pass with `--check`, and report the installed path.

### Option 2: Zero-Dependency CLI Installer (Python 3.9+ stdlib only)

```bash
git clone https://github.com/bhanupsc-thakur/ai-film-director.git
cd ai-film-director

# Install for Claude Code (~/.claude/skills)
python3 scripts/install.py --target claude

# Or Codex / Antigravity (~/.agents/skills)
python3 scripts/install.py --target agents

# Or Cursor (~/.cursor/skills)
python3 scripts/install.py --target cursor

# Or any custom / project-local directory
python3 scripts/install.py --dest "/path/to/my-film/.agents/skills"

# Verify 7/7 installed files match byte-for-byte (read-only)
python3 scripts/install.py --target claude --check

# Upgrade later (atomically backs up modified skills before replacing)
python3 scripts/install.py --target claude --update
```

> **Note**: Do NOT manually copy the root `SKILL.md` into your skill directory as an 8th skill—`scripts/install.py` installs the 7 sibling directories under `.agents/skills/` cleanly.

---

## Deterministic CLI Tooling

Every script uses **Python standard library only** (zero external packages, zero network calls).

### 1. Scaffold a Staged Film Project (`scripts/init_project.py`)

```bash
python3 scripts/init_project.py ./ash-courier \
  --title "The Ash Courier" --model kling --chapters 4 --stage full
```

Creates `00_overview/` through `09_master/`, `production-bible.md`, chained `chapters.json` (`CH02.start_frame_ref == CH01.end_frame_ref`), `characters.json`, and `production-ledger.csv`. Re-running never overwrites existing records.

### 2. Lint Video Prompts Before Spending Credits (`scripts/lint_prompt.py`)

```bash
# Lint a Start+End chained Kling 4.5 4-Block prompt
python3 scripts/lint_prompt.py --mode kling --chained examples/kling-4block-anime-fight.txt

# Lint a standalone Kling 4.5 drama prompt
python3 scripts/lint_prompt.py --mode kling examples/kling-4block-dialogue.txt

# Lint a Seedance V8 prompt and verify exact verbatim @AssetName bindings
python3 scripts/lint_prompt.py --mode seedance \
  --assets "L01_Laundromat_Night,C01A_Mira_GreyWorkShirt" \
  examples/seedance-v8-zone-b.txt
```

Mechanically catches:
- Missing 4-Block or Seedance V8 headers
- Duration overruns (>45s) or mismatch between header duration and final timestamp
- Half-second timeline gaps, overlaps, backwards intervals, or non-zero start
- **Cut-density overflow** (warns >25, errors >32 equivalent shots per 45s — preventing the *"63 cuts in 45s"* trap)
- Lazy shortcuts (`"same as above"`, `"ditto"`, unresolved placeholders) & thin character blocks
- Missing BGM-off / no-UI guardrails or conflicting music drops inside shot lines
- Missing Start/End frame locks in `--chained` mode
- Misspelled, missing, duplicate, or unapproved `@AssetName` references in Seedance V8

### 3. Track Takes, Keep Rate, Bad Timecodes & Spend (`scripts/production_ledger.py`)

```bash
# Log a rejected take with exact failing timecodes
python3 scripts/production_ledger.py add \
  --ledger ./ash-courier/production-ledger.csv \
  --chapter CH04 --take 1 --model "Kling 4.5 Preview" \
  --duration-s 18 --status reject --cost-usd 1.25 --hours 0.20 \
  --bad-timecodes "0:07.0-0:08.0 blade pierced without stopping; 0:09.0 helmet closed" \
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

---

## Original Worked Examples (`examples/`)

All bundled examples use **100% original characters and scenes** (zero copyrighted IP) and are continuously verified in CI:

- [`examples/character-sheet-lock-card.md`](examples/character-sheet-lock-card.md) — Nano Banana 3 numbered 6-panel character sheet prompt + paired Verbal Drift-Lock Card
- [`examples/kling-4block-anime-fight.txt`](examples/kling-4block-anime-fight.txt) — 18s chained anime duel finale using the 4-Block Skeleton (passes `lint_prompt.py --mode kling --chained`)
- [`examples/kling-4block-dialogue.txt`](examples/kling-4block-dialogue.txt) — 10s live-action nocturnal station dialogue scene using the 4-Block Skeleton (passes `lint_prompt.py --mode kling`)
- [`examples/seedance-v8-ab-card.md`](examples/seedance-v8-ab-card.md) & [`examples/seedance-v8-zone-b.txt`](examples/seedance-v8-zone-b.txt) — Seedance V8 Zone A/B Production Card with verified `<<@AssetName>>` anchoring

---

## Example Prompts to Drive the Crew

1. **Lock Story & Chapters First**:
   > *"AI Film Director: turn this concept into a 3-minute original anime duel split into <=45s continuous chapters. Give me the story and chapter breakdown first and wait for my OK."*
2. **Lock Character Sheets & Drift Cards**:
   > *"Keep our approved story and generate Nano Banana 3 6-panel character sheet prompts + Verbal Drift-Lock Cards for both fighters, plus Start/End keyframe prompts for Chapters 1–4."*
3. **Compile & Lint Kling 4.5 Prompts**:
   > *"Keep our confirmed shots and character drift-locks. Write Chapter 2 as a Kling 4.5 4-Block Storyboard prompt with Start/End frame chaining, no BGM, and lint it with `scripts/lint_prompt.py`."*
4. **Surgical Post-Take Dailies Review**:
   > *"Audit Take #3 of Chapter 2 for action continuity, character consistency, and audio. List ONLY the bad timecodes with the minimal surgical fix."*

---

## Running Tests Locally

```bash
python3 -m unittest discover -s tests -v
```

---

## Attribution & License

Released under the [MIT License](LICENSE). See [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md) for credits to Diko (`zhaidike123456ai-ux/diko-ai-film-director` and `asset-story-video-director`) and Ronin (`@DeRonin_`).
