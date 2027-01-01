# Seedance V8 5-Block Format & Zone A/B Production Cards

## 1. V8 5-Block Format (Default Copy-Paste Execution Prompt)

Use these exact five sections for reference-anchored prompts (omit `[REFERENCE ANCHORS]` entirely for pure T2V):

```text
[STYLE LOCK]
[Duration, aspect ratio, medium, era, shared lighting direction, texture/materials, motion physics, and core identity rules shared across the entire clip. Put temporary local shifts on the specific shot, not here.]

[REFERENCE ANCHORS]
Visual Assets:
<<@L01_Laundromat_Night>> — Scene reference for the night laundromat interior: glass entrance door and row of front-loading washers flanking the folding counter; inherit night lighting and color tone. Camera angle defined per shot below.
<<@C01A_Mira_GreyWorkShirt>> — Multi-view character sheet for Mira: round face, ear-length dark hair, pale grey short-sleeve work shirt. Maintain identical face and outfit throughout.

Audio Assets:
<<@A01_Mira_CalmLow>> — Voice reference for Mira: low, dry delivery with crisp consonant endings.

[Opening spatial state: Mira stands behind the folding counter, right hand lifting one corner of a white towel, left hand pinning the opposite corner.]

CLIP Night Shift | 8s | 2 Shots

Shot 1
[0-4s] 35mm locked medium shot from outside the counter at chest height angling toward Mira, glass door visible in right background. Mira folds the right corner left. Two light knocks sound from outside the glass door at 2s. On the first knock her right hand freezes mid-fold; on the second knock she lifts her eyes toward frame right. Cut as her gaze settles.

Shot 2
[4-8s] 85mm locked close-up from the washer end of the counter at eye level on Mira's profile. She holds her gaze frame right for one steady breath, lowers her eyes back to the counter, and drops her shoulders slightly on the exhale. End on her downward profile.

[SOUND DESIGN]
Steady low hum of spinning washers bridges both shots; after the two glass knocks, only machine hum remains. No background music or score.

[NEGATIVE]
No dialogue, no background music (BGM), no subtitles, no on-screen text, no watermark. Do not render character-sheet grid lines, panel labels, or neutral studio backdrops inside the scene.
```

## 2. Zone A / Zone B Production Cards (For Full Team Production)

When the user requests a **Production Card**, split deliverables cleanly into two strictly separated zones:

### Zone A — Director Production Metadata (Do NOT Paste Into Generator)
- **Header & Anchor Control**: Script rev, Scene ID, Clip ID (`C02`), duration, aspect ratio, Start Frame anchor (actual frame or text preset).
- **Global Visual Lock**: Medium, lighting path, palette boundaries.
- **Asset Loading Matrix**: Table mapping `UID | Exact Asset Name | Version & Status | Ownership / Permitted Region / Role | Active Shots`.
- **Shot Mapping Table**: `Master Shot ID → Local Clip Shot # | Time / Beat | Objective, Start/End Pose, Focus & Env Feedback | Camera & Audio`.
- **End-Frame Preset & Next-Clip Handoff**: Exact expected end-frame visibility, off-frame known facts, pending post-production audio bridges (`source file / source IN-OUT / master IN-OUT`).
- **A → B Verification**: Confirm every shot and selected asset in Zone A maps 1-to-1 into Zone B with zero leaked UIDs or director notes.

### Zone B — Clean Standalone Execution Prompt (Copy-Paste Ready)
- Contains ONLY the clean V8 5-block prompt ready to paste directly into Seedance / Jimeng.
- Zero internal UIDs (except inside verbatim `<<@AssetName>>` tags), zero revision notes, zero `"see next clip"` reminders, zero placeholders.

## 3. Seedance 2.6 Precision Craft Rules (Multi-Fighter & Dense Clips)

Apply these battle-tested constraints inside `[STYLE LOCK]`, `[REFERENCE ANCHORS]`, and `CLIP` whenever directing dense combat, crowds, or multi-cut clips:

1. **One-Sentence Visual Identity Anchor**: Right below `[REFERENCE ANCHORS]` in any 2+ fighter clip, add a single scannable disambiguation sentence pairing silhouette, hair/gear, and role (e.g., *"Identity Lock: Short-haired, winged, bare-handed, being thrown = Voss; high ponytail, curved short blade, hooked onto opponent's neck = Mira"*). This dramatically lowers limb and identity swaps during clinches.
2. **Exact-Count & Zero-Count Locks**: Prefer verifiable counts over vague prohibitions (`"Exactly two fighters on the red sand"`, `"identical spectators side by side: zero"`, `"empty seats: zero"`, `"bystanders in the pit: zero"`).
3. **Physical Analogies Over Abstract Measurements or VFX Jargon**:
   - Use relatable scale comparisons (*"eight-story pit wall"*, *"fighter looks like an ant from the rim"*, *"orb the size of a human head"*) rather than bare meter numbers.
   - Describe optical/VFX effects through real materials (*"transparent blown glass refracting dust"* instead of *"50% transparency"*).
4. **Restate Persistent Weather & Atmosphere in EVERY Shot Segment**: Seedance drops rain, falling ash, dust haze, or volumetric shafts on internal cuts if you mention them only once in `[STYLE LOCK]`. Re-anchor the active weather briefly in every `Shot N` block.
5. **Decouple Body Stillness from Camera Motion + Script Micro-Idles**: Put *"character holds completely still (chest rising on one shallow breath, eyes blinking once)"* and *"camera glides 20 degrees right"* in separate sentences so `"still"` does not freeze the camera and waiting actors never turn into statues.
6. **15,000-Character Ceiling & Bilingual Density Rule**:
   - Seedance 2.6 enforces a ~15,000-character hard prompt ceiling (stay below 13,500 chars for comfortable margin; validated by `scripts/lint_prompt.py --mode seedance`).
   - For ultra-dense 10–30s multi-shot action where English prose exceeds 15,000 characters, authoring the action/camera prose in concise **Mandarin** packs ~2–3× more concrete timing detail per character—**provided** every spoken dialogue line explicitly declares its spoken language (e.g., `"speaks in English: '...'"`) so voices do not silently default to Mandarin.
   - Cap slow-motion ramps (`1/5x`, `1/8x`) to **once per clip** to preserve impact weight.
