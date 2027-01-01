# Asset Anchoring, Continuity & Audio Timing (Seedance)

## 1. Reference Tagging Syntax & Strict Verbatim Rule

Every referenced asset inside `[REFERENCE ANCHORS]` must use one consistent bracket wrapper—`<<@ExactAssetName>>` (ASCII default, also supports `《@ExactAssetName》` for bilingual workflows)—with the **exact verbatim asset name**, one asset per line, grouped under `Visual Assets:` and `Audio Assets:`.

- **Never modify an asset name**: preserve digits, underscores, state letters, and spelling character-for-character.
- **Only bind selected assets used in THIS clip**: omit planned, candidate, or future-chapter assets.
- **Scope restricted assets**: if an asset applies only to specific shots or a specific panel region (e.g., `"use lower-right rain-soaked coat panel only; active in Shot 2"`), state the scope on its reference line.

## 2. Role-Specific Anchoring Templates (4 Reference Types)

Group attached references cleanly inside `[REFERENCE ANCHORS]` under `Visual Assets:` (stills + video refs) and `Audio Assets:` (standalone voice anchors when not using a video tape):

- **5-Second Video Character Tape (`VT<NN><State>_...`, Preferred for Seedance 2.6)**: State *"5s split-screen video reference for the exact same person (body, gait, face, and voice timbre); match active damage stage only—ignore studio grey background and split-screen divider."* Do not simultaneously bind a conflicting still face model (`F<NN>`).
- **Character Sheet (`C<NN><State>_...`)**: State *"multi-view reference for the same single person"* + 2–3 unmistakable anchors (face shape, hair, outfit, damage stage) + state that framing/expression follow shot text (so neutral studio lighting or grid dividers never leak into shots).
- **Independent Face Model (`F<NN>_...`, opt-in only)**: Only bind when user explicitly requests face-model lock in video; clarify that `F<NN>` governs face/hair while `C<NN>` governs body/costume so the model does not blend two competing faces.
- **Scene Plate (`L<NN>_...`)**: Name fixed clock-position landmarks, relative scale, and lighting tone. End the line with: **`"Design reference only — camera position and framing are defined per shot below."`** (Prevents the model from freezing on the plate's establishing angle.)
- **Crowd Variety Board (`CR<NN>_...`)**: State *"spectator/crowd design pool only; vary silhouettes and spacing across every row — identical figures side by side: zero."*
- **Motion Previz Clip (`PV<CH>_<Move>_...`)**: Attach 4s colored-block or smooth-mannequin video for hard moves/grapples. **Mandatory two-part binding**:
  1. Explicit color→subject map (*"red mannequin = Mira, green mannequin = Voss, dark-grey slab = curved blade; follow motion trajectory and timing ONLY"*).
  2. Explicit anti-bleed lock (*"Zero clay texture, zero flat block colors, zero smooth mannequin limbs in rendered video — render real skin, cloth, steel, and lighting"*).
- **Optical Lens Clip (`LN<NN>_...`, optional)**: State *"black-and-white optical lens behavior reference ONLY (oval anamorphic bokeh, flare falloff, edge breathing); inherit color palette from scene plate and character references."*
- **Prop (`P<NN>_...`)**: Declare ownership, active hand, state (closed/open/cracked/rounds remaining), and exact shot where it enters or changes state. Binding a prop reference never forces it into Shot 1 if it enters in Shot 2.
- **Voice Anchor (`A<NN>_...`)**: One line per speaker specifying vocal timbre, pace, and articulation (omit if already locked via a `VT` character tape). Keep exact spoken dialogue inside the shot where the character speaks (each line written ONCE, with spoken language explicitly named if prompt prose is bilingual/Mandarin).

## 3. Timecode vs. Action-Beat Pacing

| Mode | When to Use | Rules |
| --- | --- | --- |
| **Half-Second Clinch Timecode (`[0-0.5s]`, `[0.5-1.1s]`)** | Ultra-dense 5–12s close-quarters grapples, counters, or weapon disarms | Script `0.4–0.6s` beats with explicit physical cost per hit, fixed screen sides, exact fighter count, and optional smooth-mannequin previz (`PV`). |
| **Standard Timecode (`[0-2s]`, `[2-5s]`)** | Tight beat sync, multi-leg FPV flythroughs, exact dialogue drops, simultaneous multi-actor events, hard cut lengths | Every clip starts at `0s`, adjacent intervals touch seamlessly with zero gaps/overlaps, final end matches declared clip duration. |
| **Action-Beat** | Intimate acting, natural dialogue pace, single-shot dramatic beats | Sequence beats via observable triggers (`after the knock`, `as her eyes drop`, `before his hand lifts`); keep total clip runtime in `CLIP` header. |

## 4. Audio Boundaries & Post-Production Bridges

- Keep **BGM OFF by default** (`No background music (BGM)` in `[SOUND DESIGN]` and `[NEGATIVE]`) unless the user explicitly asks to generate music.
- Sync diegetic sound cues to exact impact timestamps (stereo Doppler whoosh on whip pans, crunching grit, metallic blade ring, close-miked voice matching the character tape).
- Cross-clip voiceovers, J-cuts, and final score live in **Zone A** (or DaVinci Resolve post notes), NEVER inside Zone B of the preceding clip.
