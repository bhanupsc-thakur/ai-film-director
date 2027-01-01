# Character Reference Sheets & Verbal Drift-Lock Cards

## 1. Choosing the Right Sheet Layout

Pick ONE layout per character sheet—never mix background colors, foot-shadow rules, or cropping conventions inside one prompt:

| Layout | Aspect Ratio | Panels | Best For |
| --- | --- | --- | --- |
| **Production 6-Panel Action Sheet (Nano Banana 3 / GPT Image — Default for Action/Anime)** | `16:9` or `3:2` | Numbered panels: **(1) Front full-body**, **(2) 90° Side profile**, **(3) Back full-body**, **(4) High-detail Face / Helmet Close-up**, **(5) Armor / Outfit detail callout**, **(6) Weapon / Key Prop detail** | Anime fights, complex armor/gear, multi-chapter Kling 4.5 / Higgsfield consistency |
| **Standard 4-Panel Turnaround (Diko 3:4 Grid)** | `3:4` vertical | `2x2` equal panels: **FACE FRONT**, **FACE SIDE (strict 90°)**, **BODY FRONT (headless costume from collar to soles)**, **BACK (full body with head)** | Photoreal drama, costume swaps, clean face + silhouette verification on neutral `#808080` |
| **Wide 3-Panel Turnaround** | `16:9` | Left: HD Face close-up to upper chest (~37%); Center: Headless front costume (~31.5%); Right: Full back with head (~31.5%) | Live-action / Seedance identity anchoring when side gear is minimal |
| **5-Second Split-Screen Character Tape (`VT<NN><State>_...`)** | `16:9` video (`5s`) | **Left half**: full-body neutral walk + slow 360° turn; **Right half**: close-up facial expressions + one spoken line on clean light-grey studio backdrop, soft even light, zero music | Seedance 2.6 & video-ref models — locks face, silhouette, gait, and voice timbre in ONE slot |
| **Standalone Face Model (`F<NN>_...`)** | `1:1` or `3:4` | Single eye-level neutral portrait (head & shoulders) | Locking facial identity first before assembling body/costume into sheets (`C01A`..`C01D`) |

## 2. Production 6-Panel Action Sheet Prompt Template (Nano Banana 3 / GPT Image)

```text
Character design reference sheet of [CHARACTER HANDLE / NAME] in [EXACT VISUAL STYLE: e.g., crisp 2D cel animation, bold varied-weight ink lines, hard-edged two-tone cel shading, 1080p Blu-ray anime sharpness]. Single clean studio sheet on flat uniform neutral light-grey background (#D9D9D9), even neutral 5000K lighting, zero color tint, zero dramatic cast shadows, zero vignette. All 6 numbered panels depict the EXACT SAME person with identical height scale, baseline alignment, proportions, colors, and markings:

- Panel 1 (FRONT): Full-body standing front view, relaxed neutral heroic stance, feet firmly aligned on baseline, full outfit/armor and silhouette clearly visible from head to soles.
- Panel 2 (SIDE): Strict 90-degree side profile full-body view at identical scale and baseline, showing nose bridge, jaw/helmet profile, posture, armor depth, and side-mounted gear/sheath on [LEFT/RIGHT] side.
- Panel 3 (BACK): Full-body pure rear view at identical scale and baseline, showing back hair/helmet silhouette, cape/no-cape status, back armor plates, and rear sheath/strap rigging.
- Panel 4 (FACE CLOSE-UP): High-detail front head-and-shoulders close-up showing exact eyes, brows, hair strands, skin tone, scars/markings, and helmet opening (e.g., open-faced visor revealing cheeks, mouth, and goatee cleanly).
- Panel 5 (ARMOR / OUTFIT DETAIL): Close callout of chest/shoulder construction, surface texture, glowing cracks/trim colors, and gauntlets/hands.
- Panel 6 (WEAPON / PROP): Isolated crisp orthogonal view of [WEAPON/PROP] showing exact length relative to a hand, blade material, wear scratches, handle wrap, and sheath.

Consistent visual specification: [PASTE COMPLETE CHARACTER VISUAL SPEC]. No background scenery, no extra characters, no action motion blur, no watermark.
```

## 3. 5-Second Split-Screen Character Tape (`VT<NN><State>`) & Progressive Damage States

When targeting video-reference models (such as Seedance 2.6), upgrade high-frequency Tier A characters from static stills to a **5-second split-screen character tape**:
1. **Build voice first**: isolate **15 seconds of clean studio speech** (zero music, zero room reverb, zero overlapping noise) before generating the character tape so vocal timbre stays locked across scenes.
2. **Assemble face → body → tape**: lock neutral portrait (`F01`) and body/costume sheet (`C01A`) first, clean still artifacts, then render a clean 5s split-screen video (`VT01A_Name_Clean_5s`):
   - **Left half**: full-body character walking two calm steps and executing a smooth turnaround so front, side, and back silhouette move naturally.
   - **Right half**: tight face close-up cycling neutral → tense → spoken reference line with natural lip sync.
   - **Lighting & audio**: flat neutral light-grey backdrop, soft even 5000K lighting, **no music, no background SFX**.
3. **Create state-specific tapes/sheets for continuous fights**: Do NOT expect video models to remember scratches or torn armor across 5 chapters from prose alone. Author progressive states as distinct assets sharing the same character number (`01`):
   - `C01A` / `VT01A` — Clean pre-fight
   - `C01B` / `VT01B` — Dust, grazed cheek, scuffed gauntlets
   - `C01C` / `VT01C` — Deep shoulder cut, torn sleeve, bloodied knuckles
   - `C01D` / `VT01D` — Post-climax exhausted / broken gear
   Record which state is active per chapter inside `chapters.json` (`character_states`).

## 4. Verbal Drift-Lock Card (Mandatory Companion to Every Sheet or Tape)

Video models frequently drop subtle constraints from a reference image across clips (closing an open-faced helmet, turning pale ice-blue into purple, elongating a small dagger into a broadsword, adding a cape, or swapping two grappling fighters). Write one **Verbal Drift-Lock Card** per character and copy it **verbatim into Block 2 (`CHARACTERS`) or `[REFERENCE ANCHORS]`**:

```markdown
### DRIFT-LOCK CARD: C01A_<Name>_<State> (or VT01A_<Name>_<State>_5s)
- **Visual Reference**: `C01A_<Name>_<State>.png` (or `VT01A_<Name>_<State>_5s.mp4`)
- **Damage Stage**: `A — Clean` (update per chapter: A → B → C → D)
- **One-Sentence Visual Identity Anchor** (for 2+ fighter scenes): [e.g., "High ponytail, scarred left cheek, curved short blade, charcoal sleeveless vest = Mira"]
- **Body & Silhouette**: [height relative to co-star, build, armor bulk/cloth drape]
- **Head & Face (CRITICAL LOCK)**: [hair, eyes, skin tone, scars; e.g., "OPEN-FACED helmet covering ONLY forehead, eyes, and nose—cheeks, natural warm skin, mouth, and short goatee ALWAYS visible"]
- **Outfit / Armor / Light**: [exact palette & materials; e.g., "pale ice-blue glowing cracks with white cores—NEVER neon, NEVER purple"]
- **Hands & Weapon Placement**: [exact weapon size, handedness, sheath location & draw timestamp]
- **Condition**: [fatigue, blood, scorch marks, restraints]
- **HARD ANTI-DRIFT PROHIBITIONS**:
  - NEVER [e.g., closed visor / mask down to chin / bare-headed]
  - NEVER [e.g., cape / jacket / different outfit]
  - NEVER [e.g., monster/dragon form / different face / simplified armor]
  - NEVER [e.g., stretched arm or oversized dagger]
```

## 5. Creatures, Animals & Asymmetric Markings

Lock left/right markings strictly in **character-local coordinates** (*"character's own left shoulder scar"*, *"dog's own left ear black, right ear white"*—never ambiguous *"on the left"*). Verify in every reverse angle that near-side markings never mirror onto the far side.
