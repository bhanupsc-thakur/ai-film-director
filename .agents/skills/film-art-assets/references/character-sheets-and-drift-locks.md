# Character Reference Sheets & Verbal Drift-Lock Cards

## 1. Choosing the Right Sheet Layout

Pick ONE layout per character sheet—never mix background colors, foot-shadow rules, or cropping conventions inside one prompt:

| Layout | Aspect Ratio | Panels | Best For |
| --- | --- | --- | --- |
| **Production 6-Panel Action Sheet (Nano Banana 3 / GPT Image — Default for Action/Anime)** | `16:9` or `3:2` | Numbered panels: **(1) Front full-body**, **(2) 90° Side profile**, **(3) Back full-body**, **(4) High-detail Face / Helmet Close-up**, **(5) Armor / Outfit detail callout**, **(6) Weapon / Key Prop detail** | Anime fights, complex armor/gear, multi-chapter Kling 4.5 / Higgsfield consistency |
| **Standard 4-Panel Turnaround (Diko 3:4 Grid)** | `3:4` vertical | `2x2` equal panels: **FACE FRONT**, **FACE SIDE (strict 90°)**, **BODY FRONT (headless costume from collar to soles)**, **BACK (full body with head)** | Photoreal drama, costume swaps, clean face + silhouette verification on neutral `#808080` |
| **Wide 3-Panel Turnaround** | `16:9` | Left: HD Face close-up to upper chest (~37%); Center: Headless front costume (~31.5%); Right: Full back with head (~31.5%) | Live-action / Seedance identity anchoring when side gear is minimal |
| **Standalone Face Model (`F<NN>_...`)** | `1:1` or `3:4` | Single eye-level neutral portrait (head & shoulders) | Locking facial identity first before generating multiple outfit sheets (`C01A`, `C01B`) |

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

## 3. Verbal Drift-Lock Card (Mandatory Companion to Every Sheet)

Video models frequently drop subtle constraints from a reference image across clips (closing an open-faced helmet, turning pale ice-blue into purple, elongating a small dagger into a broadsword, adding a cape, or turning a humanoid antagonist into a monster). Write one **Verbal Drift-Lock Card** per character and copy it **verbatim into Block 2 (`CHARACTERS`) of every chapter prompt**:

```markdown
### DRIFT-LOCK CARD: C01A_<Name>_<State>
- **Visual Sheet**: `C01A_<Name>_<State>.png` (panels 1–6)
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

## 4. Creatures, Animals & Asymmetric Markings

Lock left/right markings strictly in **character-local coordinates** (*"character's own left shoulder scar"*, *"dog's own left ear black, right ear white"*—never ambiguous *"on the left"*). Verify in every reverse angle that near-side markings never mirror onto the far side.
