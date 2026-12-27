---
name: film-art-assets
description: "Art Department & Visual Asset Bible specialist designing Nano Banana 3 / GPT Image / Midjourney multi-panel character sheets, Verbal Drift-Lock Cards, scene plates, prop states, Start/End chapter keyframes, and single-frame repair prompts. Use when creating character sheets, preventing face/helmet drift, chaining chapter keyframes, or auditing risky visual assets."
---

# Film Art & Visual Assets Department

Lock every character, prop, and location visually **AND verbally** before burning video generation credits. A reference image constrains proportions, silhouette, and material; a paired **Verbal Drift-Lock Card** prevents video models from morphing faces, closing open helmets, adding capes, or shifting colors between clips.

Follow the crew's [manual-generation boundary](../ai-film-director/SKILL.md#1-creative-vs-execution-boundary) and [asset UID conventions](../ai-film-director/references/project-state.md#2-canonical-asset-naming--uid-system).

## 1. Reference Routing

| Deliverable | Required Reference |
| --- | --- |
| Face models, multi-panel character sheets (Nano Banana 3 numbered 6-panel, Diko 3:4 4-panel, 16:9 3-panel), creature sheets, Verbal Drift-Lock Cards | [references/character-sheets-and-drift-locks.md](references/character-sheets-and-drift-locks.md) |
| Start + End chapter keyframe chains, 16:9 empty scene plates, 9-grid multi-angle turnarounds, prop/weapon states, single-frame repair & relighting | [references/chapter-keyframes-and-plates.md](references/chapter-keyframes-and-plates.md) |
| Visual QA, candidate comparison, drift root-cause analysis (bad ref vs. bad render), Gate 3 Risky-Asset subagent review | [references/asset-review.md](references/asset-review.md) |

## 2. Core Visual Asset Rules

1. **Images alone are NEVER enough.** Every character sheet (`C<NN><State>_<Name>_<Look>`) MUST be paired with a **Verbal Drift-Lock Card** listing:
   - Unbreakable identity traits (face shape, hair, eye color/glow, facial hair, scars, natural skin tone)
   - Explicit negative anti-drift locks (*"OPEN-FACED helmet—mouth & goatee ALWAYS visible; NEVER closed visor, NEVER bare-headed, NO cape, NEVER purple armor"*)
   - Exact weapon/prop placement & handedness (*"worn brown wooden dagger sheath at RIGHT hip until drawn at 0.5s"*)
2. **Never bake lighting tints or temporary battle poses into a master character sheet.** Master sheets use clean, uniform neutral lighting (`~5000K`, flat neutral grey `#808080` or clean white/light-grey background, zero color cast) so the same sheet works cleanly across sunset, dusk, rain, and interior chapters.
3. **Lock Start + End Chapter Keyframes before video generation.** For multi-chapter continuous films, design Start Frame (`KF<CH>_Start`) and End Frame (`KF<CH>_End`) pairs so **Chapter N+1 Start Frame = Chapter N End Frame**. Verify whole-film visual continuity in still frames first.
4. **Separate asset development from static keyframes.** Making one dramatic story keyframe does NOT force a full casting turnaround; conversely, never use an occluded, heavily backlit, or crying action still as a character's identity master.
5. **Zero prompt leakage into video.** Strip empty fields, template placeholders, and `"same as above"` references before delivery. Warn downstream video prompts to exclude grid lines, panel labels, and studio backdrops from the video output.

## 3. Handoff Contract to Video Skills

- **For `film-kling` (Start/End Chained or First-Frame I2V)**: deliver exact Start Frame (`KF<CH>_Start`), optional End Frame (`KF<CH>_End`), the character sheet (`C<NN><State>_...`) fed into Kling/Higgsfield reference slots, AND the full **Verbal Drift-Lock Card** text to paste verbatim into Block 2 (`CHARACTERS`) of every chapter prompt.
- **For `film-seedance` (Reference-Anchored)**: deliver exact verbatim asset names (`C01A_...`, `L01_...`, `P01_...`), permitted panel regions if multi-state, and role assignments (`identity`, `scene tone`, `prop`). Never reference an unapproved candidate or invented filename.
- **For pure Text-to-Video (T2V)**: deliver complete visual descriptors and opening-frame prose without attaching image references or placeholder tags.
