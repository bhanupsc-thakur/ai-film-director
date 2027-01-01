---
name: film-art-assets
description: "Art Department & Visual Asset Bible specialist designing multi-panel character sheets, 5-second split-screen video character tapes, Verbal Drift-Lock Cards, clock-position scene plates, crowd boards, 3D/block motion previz, Start/End chapter keyframes, and pre-video still repair. Use when creating character sheets or tapes, preventing face/helmet drift, building previz refs, chaining chapter keyframes, or auditing risky visual assets."
---

# Film Art & Visual Assets Department

**"Show the look. Write the time."** Put every visual invariant into attached references (sheets, video tapes, plates, previz clips) AND lock them with a paired **Verbal Drift-Lock Card** so downstream video prompts carry only *what happens, and when*—without wasting tokens fighting face drift, closed helmets, or warped props.

Follow the crew's [manual-generation boundary](../ai-film-director/SKILL.md#1-creative-vs-execution-boundary) and [asset UID conventions](../ai-film-director/references/project-state.md#2-canonical-asset-naming--uid-system).

## 1. Reference Routing

| Deliverable | Required Reference |
| --- | --- |
| Face models, multi-panel character sheets (6-panel, 3:4 4-panel, 16:9 3-panel), **5s split-screen Video Character Tapes (`VT`)**, progressive damage states, Verbal Drift-Lock Cards | [references/character-sheets-and-drift-locks.md](references/character-sheets-and-drift-locks.md) |
| Start + End chapter keyframes, clock-position empty plates (`"design reference only"`), crowd variety boards (`CR`), **4s color-coded 3D/block previz (`PV`)**, lens clips (`LN`), pre-video still cleanup & repair | [references/chapter-keyframes-and-plates.md](references/chapter-keyframes-and-plates.md) |
| Visual QA, pre-video artifact hygiene, candidate comparison, Gate 3 Risky-Asset subagent review | [references/asset-review.md](references/asset-review.md) |

## 2. Core Visual Asset Rules

1. **Choose the right reference type ("Show the look"):**
   - **Person → Multi-panel Sheet (`C`) or 5s Split-Screen Character Tape (`VT`)** (locks face, full body, gait, and voice timbre in one reference when the target model accepts video refs).
   - **Object / Place / Crowd → Clear Still Sheet (`L`, `P`, `CR`)** marked `"design reference only"` for empty plates so the model does not freeze on the establishing angle.
   - **Hard Move / Grapple → 4s Color-Coded Previz (`PV`)** (rough 3D block or smooth mannequin clip, even scripted in `three.js`) with explicit color→actor mapping and strict anti-bleed prohibition.
   - **Lens / Optical Feel → Short B&W Lens Clip (`LN`)** (optional for cinematic/anamorphic shorts).
2. **Images/tapes alone are NEVER enough.** Every character asset (`C<NN><State>` or `VT<NN><State>`) MUST be paired with a **Verbal Drift-Lock Card** (including a **one-sentence visual identity anchor** for multi-character fights) listing unbreakable face/costume traits, `NEVER` prohibitions, and exact weapon/prop placement.
3. **Neutral studio master lighting + progressive damage states.** Master sheets and tapes use clean neutral light (`~5000K`, flat light-grey studio background, zero color cast, no music). For continuous fights, create explicit progressive wound/wear states (`A` clean → `B` scuffed → `C` bloodied → `D` torn) instead of asking video prompts to track wounds from scratch.
4. **Lock Start + End Chapter Keyframes & run pre-video still cleanup first.** Chain `KF<N+1>_Start == KF<N>_End` and clean still artifacts (bad hands, melted buckles, floating hair) *before* video generation—small still defects multiply exponentially across video frames.
5. **Zero prompt leakage into video.** Strip empty fields, template placeholders, and `"same as above"` shortcuts. Always forbid grid lines, panel labels, studio grey backdrops, and flat previz clay/block colors from leaking into rendered video.

## 3. Handoff Contract to Video Skills

- **For `film-kling` (Start/End Chained or First-Frame I2V)**: deliver exact Start Frame (`KF<CH>_Start`), optional End Frame (`KF<CH>_End`), the active damage-stage character sheet (`C<NN><State>_...`), AND the full **Verbal Drift-Lock Card** text to paste verbatim into Block 2 (`CHARACTERS`) of every chapter prompt.
- **For `film-seedance` (Reference-Anchored V8 / 2.6)**: deliver exact verbatim asset names (`VT01A_...` or `C01A_...`, `L01_...`, `P01_...`, `CR01_...`, `PV04_...`, `LN01_...`, `A01_...`), permitted panel regions if multi-state, color→actor mappings for any previz clip, and the **one-sentence visual identity anchor**. Never reference an unapproved candidate or invented filename.
- **For pure Text-to-Video (T2V)**: deliver complete visual descriptors and opening-frame prose without attaching image/video references or placeholder tags.
