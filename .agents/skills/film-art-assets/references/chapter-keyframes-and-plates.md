# Chapter Keyframes, Scene Plates & Single-Frame Repair

## 1. Start + End Frame Chapter Chaining (Sketch-First Production)

Before running expensive multi-take video generation, generate **Start Frame (`KF<CH>_Start`)** and **End Frame (`KF<CH>_End`)** stills for every chapter in your script:

1. **Build the visual skeleton across the entire film first**:
   - Chapter 1: `KF01_Start` → `KF01_End`
   - Chapter 2: `KF02_Start` (= `KF01_End`) → `KF02_End`
   - Chapter N: `KF<N>_Start` (= `KF<N-1>_End`) → `KF<N>_End`
2. **Verify continuity across still pairs** before touching video credits:
   - Do screen-left / screen-right character positions respect the 180° rule?
   - Does weapon hand, armor damage, blood/scorch state, and lighting match across every seam?
   - Does the Start Frame give clear physical leverage for the first 0.5s movement (weight, grip, eye-line, clearance around edges)?
3. **Rule of One Exact Moment**: Each keyframe depicts ONE frozen instant—never stack before-and-after motion into a single still image. Leave motion release, impact flash, and off-frame arrival for the video prompt.
4. **Handoff Rule for Single-First-Frame Mode vs. Start+End Mode**:
   - When using **Start+End Frame I2V** (e.g., Kling 4.5 Start + End slots): verify both frames match character sheets and specify exact start-frame match at `0-0.5s` and exact end-frame landing on the final beat.
   - When using **Single-First-Frame I2V**: supply ONLY `KF<CH>_Start` as the input image; extract `KF<CH>_End`'s pose and composition into prose on the final beat without falsely claiming a second image slot is attached.

## 2. Scene Plates (`L<NN>`), Clock-Position Maps & Crowd Boards (`CR<NN>`)

- **Master Scene Plate (`"design reference only"`)**: Default to one `16:9` (or `21:9` scope) **empty location plate** establishing architecture, horizon, light direction, and palette—zero characters inside the plate so character refs don't fight background silhouettes. Explicitly label attached plates `"design reference only — camera angle defined per shot below"` so the video model does not freeze on the establishing framing.
- **Clock-Position Arena Geometry**: For recurring arenas, courtyards, or fight stages, specify fixed landmarks on a clock face (`12:00` high balcony/gate, `4:30` fighters' tunnel, `9:00` shattered pillar) plus plain-language scale anchors (*"eight-story walls"*, *"fighter looks tiny against the pit"*).
- **Lighting State Variants**: If a battle shifts the sky (e.g., `L01A_BasaltIsland_PinkSunset` → `L01B_BasaltIsland_VioletAshDusk`), create separate state plates with shared landmark geometry so spatial orientation never breaks when lighting shifts.
- **9-Grid Multi-Angle Board**: Use when one location hosts many camera angles (wide establishing, overhead pit, low hero angle, wall edge, tunnel entrance, reverse angles). If only one reverse angle is missing, generate just that single angle.
- **Crowd Variety Boards (`CR<NN>`)**: Never rely on text alone for packed stadiums, marketplaces, or spectator walls—video models stamp clones side-by-side. Build 1–3 dedicated line-up boards (~25–40 varied silhouettes/costumes per board) and enforce explicit zero-clone checks in downstream prompts (`"identical spectators side by side: zero"`).

## 3. Motion Previz Clips (`PV`) & Optical Lens Clips (`LN`)

When text descriptions cannot lock spatial timing—especially close-quarters grapples, dodges under sweeping blades, neck-locks, or complex 3D camera orbits—attach a **4-second Motion Previz Clip (`PV<CH>_<Move>_4s`)**:
1. **Colored-Block Previz (Fast Impact / Weapon Clearance)**: Simple flat-shaded color blocks built in a 3D tool or scripted directly in `three.js` (e.g., red block = Protagonist, dark-grey slab = Opponent's blade, purple block = Opponent). Ideal for weapon paths, jumps, and camera whip-pans.
2. **Smooth Mannequin Previz (Grappling & Clinch Geometry)**: Use articulated color-coded mannequins (e.g., red mannequin vs. green mannequin) whenever limbs wrap around necks, wrists, or torsos—blocks are too coarse for throws and locks.
3. **Mandatory Color-Mapping & Anti-Bleed Contract**: Whenever a `PV` clip is referenced in video generation, `[REFERENCE ANCHORS]` MUST map every block/mannequin color to its character/prop AND `[STYLE LOCK]` / `[NEGATIVE]` MUST explicitly forbid clay textures, mannequin seams, or flat previz colors from bleeding into the rendered frames.
4. **Optical Lens Reference (`LN<NN>`, Optional)**: For cinematic/anamorphic shorts, a 2–4s high-contrast B&W lens clip locks oval bokeh, flare streaks, and edge falloff far more reliably than stacking camera buzzwords.

## 4. Props & Multi-State Objects (`P<NN>`)

Only create standalone prop sheets for **plot-critical, frequently handled, or text-bearing objects** (a scratched curved blade, a cracked brass compass, a pistol whose magazine count matters). Ordinary background props (generic cups, rubble) belong in text descriptions.
- Keep separate state letters (`P01A_Blade_Sheathed`, `P01B_Blade_DrawnBloodied`) and track countable states (magazines/rounds, disarms, broken edge) in `chapters.json` (`prop_counters`).

## 5. Pre-Video Still Cleanup ("Deslop") & Single-Frame Repair

**Run a cleanup pass on every hero still (`C`, `L`, `KF`) BEFORE feeding it into video generation.** Even subtle still artifacts (extra finger crease, melted armor buckle, muddied sclera, weird text-like scribble) get amplified and propagated across every downstream video frame.

When a generated keyframe or character panel has a localized defect:
1. **Specify exact region, goal, and protected elements**:
   - *"Edit ONLY the right hand and dagger handle in the lower-right quadrant. Close the fingers cleanly around the worn brown wooden grip with natural thumb wrap and narrow contact shadow. Keep the face, helmet, left arm, lighting, and volcanic sunset background completely unchanged."*
2. **Distinguish Reference Error from Render Error**:
   - Same face/helmet error repeating across 3+ keyframes → fix the **master character sheet / tape** or **Verbal Drift-Lock Card** first.
   - Correct identity but noisy texture, AI sheen, or muddied sky tint → run a dedicated surface/lighting cleanup pass while locking composition and poses.
   - Broken perspective/landmark layout → regenerate the plate from the approved clock-position geometry rather than patching broken anatomy.
