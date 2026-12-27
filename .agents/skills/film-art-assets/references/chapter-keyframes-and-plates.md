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

## 2. Scene Plates (`L<NN>`) & Multi-Angle 9-Grids

- **Master Scene Plate**: Default to one `16:9` **empty location plate** establishing architecture, horizon, landmarks, light source direction, and base palette—zero characters inside the plate so character sheets don't fight background silhouettes.
- **Lighting State Variants**: If a battle shifts the sky (e.g., `L01A_BasaltIsland_PinkSunset` → `L01B_BasaltIsland_VioletAshDusk`), create separate state plates with shared landmark geometry so spatial orientation never breaks when lighting shifts.
- **9-Grid Multi-Angle Board**: Use only when one location hosts many camera angles (wide establishing, high overhead, low hero angle, cliff edge, water channel, reverse angles). If only one reverse angle is missing, generate just that single angle.

## 3. Props & Multi-State Objects (`P<NN>`)

Only create standalone prop sheets for **plot-critical, frequently handled, or text-bearing objects** (a scratched family dagger, a cracked brass pocket watch, a branded product). Ordinary background props (generic cups, debris) belong in text descriptions.
- Keep separate state letters (`P01A_Blade_Sheathed`, `P01B_Blade_DrawnBloodied`) and never alter user-locked prop proportions or markings.

## 4. Single-Frame Repair & Relighting Discipline

When a generated keyframe or character panel has a localized defect:
1. **Specify exact region, goal, and protected elements**:
   - *"Edit ONLY the right hand and dagger handle in the lower-right quadrant. Close the fingers cleanly around the worn brown wooden grip with natural thumb wrap and narrow contact shadow. Keep the face, helmet, left arm, lighting, and volcanic sunset background completely unchanged."*
2. **Distinguish Reference Error from Render Error**:
   - Same face/helmet error repeating across 3+ keyframes → fix the **master character sheet** or **Verbal Drift-Lock Card** first.
   - Correct identity but noisy texture or muddied sky tint → rewrite material/lighting cleanliness while keeping composition and poses locked.
   - Broken perspective/landmark layout → regenerate the plate from the approved location geometry rather than patching broken anatomy.
