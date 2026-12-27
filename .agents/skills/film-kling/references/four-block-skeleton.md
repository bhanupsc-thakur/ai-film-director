# The 4-Block Storyboard Prompt Skeleton (Kling 4.5 Preview)

Proven across 122+ production takes for multi-chapter anime fights, dramatic dialogue, and finales. Every prompt uses the **exact same 4 blocks in this exact order**, making every generation self-contained, deterministic, and lintable by `scripts/lint_prompt.py`.

## Skeleton Overview

```text
=== BLOCK 1: HEADER ===
[Characters / Subject]. [CHAPTER X, PART Y: TITLE]. A [N]-second [medium/style: crisp 2D cel animation / photoreal cinema / 3D CG] sequence: [concrete line art, shading, lighting, quality cues]. [One-sentence summary of the exact dramatic/tactical arc]. [If I2V Start+End: "It starts exactly on the start image and ends exactly on the end image." If First-Frame: "It starts exactly on the start image." If T2V: omit image lock.] Sound effects [and N spoken line(s)] only; no music, no BGM, no subtitles, no text, no captions, no on-screen UI.

=== BLOCK 2: CHARACTERS ===
THE CHARACTERS LOOK EXACTLY AS IN [THE START AND END IMAGES / REFERENCE SHEET], IN EVERY SHOT, WIDE AND CLOSE, FROM THE FIRST FRAME TO THE LAST. Their designs never change, never simplify, and never switch to another version.

[CHARACTER 1 — FULL VERBAL DRIFT-LOCK CARD REWRITTEN VERBATIM]:
- Body & build: ...
- Head, face & helmet/hair (CRITICAL LOCK): ... (explicitly state what stays visible and NEVER changes)
- Outfit / armor / light palette: ... (explicitly ban color drift, e.g., "pale ice-blue, never neon, never purple")
- Hands & weapon/prop placement: ... (exact size, side/sheath location, draw timestamp)
- Current condition: ... (injuries, blood, scorch marks, breath, restraints)
- Prohibitions: NEVER [closed visor / bare-headed / cape / alternate outfit / different face].

[CHARACTER 2 — FULL VERBAL DRIFT-LOCK CARD REWRITTEN VERBATIM]:
...

=== BLOCK 3: FIXED RULES ===
POSITIONS, FIXED: [Character A] always on LEFT, [Character B] always on RIGHT (or explicit tracking geography). Camera stays on [side] and never crosses the 180-degree line between them.
LOOK AND LOCATION: [Landmarks, terrain, sky, time-coded lighting transitions — e.g., starts pink sunset → 4.5s collision throws black smoke dome shifting to violet dusk → 41.5s shockwave clears smoke back to sunset].
NATURAL COLORS: [Prevent tint bleed: e.g., "The pink sky must not tint skin or fire. Skin is natural warm human tone on all characters, never purple/pink/grey. Fire is white-yellow core with yellow-orange flames and dark grey smoke, never crimson/magenta."]
SHARPNESS, NO BLUR: Every frame crisp and sharp like 1080p Blu-ray; faces and armor fully detailed even in the fastest moment. No motion blur, no smears over faces, no ghosting, no out-of-focus characters. Speed is shown via crisp poses, sharp speed lines, and flying debris.
DISTANCE & CONTACT: [Short weapons strike body-to-body, shoulder pressed to opponent's chest; arms NEVER stretch; every swing aims at a body and produces resistance + contact reaction.]
LIGHT TRAILS (if high-speed combat): Every streak has its fighter at its tip; trails follow real terrain rebounds; every crossing triggers a white starburst + hit-stop + 3–6 frame real close-up of the clash; environment visibly breaks on every pass.
CAMERA & PACING: [Always moving / or deliberate stillness]; every cut changes angle (never same angle twice in a row); ~15–22 shots per 45s (one idea per beat); face close-ups <=1s in combat; rhythm as one wave (stillness → charge → held breath → release → stillness).
EFFECTS & IMPACT DISCIPLINE: Crisp hard-edged shapes; hit-stop (2–3 frames) on heavy hits; B&W ink impact frames (2–3 frames) on biggest blows; flash frames capped at 2–4 frames max; no empty white/black frames longer than 4 frames.

=== BLOCK 4: SHOT BY SHOT ===
0-0.5s SAME FRAME as the start image, matching it EXACTLY (or T2V opening establishing frame).
- CAMERA: [angle, height, initial hold/motion]
- COMPOSITION: [exact foreground/midground/background, screen-left/right]
- ACTION: movement resumes in this same shot with no cut and no redraw: [micro-motion, breath, drifting embers/flakes].
- SOUND: [ambient bed, mechanical/body cue]

0.5-1.5s [BEAT TITLE].
- CAMERA: [new angle + move, e.g., crash zoom onto weapon]
- ACTION: [Pose before: ... Pose after: ... — every physical step explicit]
- DETAIL / VFX: [tactile material glint, sparks, debris]
- SOUND: [exact synchronized SFX or verbatim dialogue]
...
[Final range, e.g., 7-9s or 43-45s] THE END FRAME.
- CAMERA: [settles cleanly into final framing]
- ACTION: [follow-through settling, dust clearing]
- COMPOSITION, matching the end image EXACTLY: [exact pose, screen sides, injuries/glowing cut, background].
- SOUND: [high ringing → silence, or clean ambient tail]
```

## Five Details That Separate Elite 4-Block Prompts From Mediocre Ones

1. **Resistance before payoff**: Never write *"he stabs through the armor."* Write `tip slams into chest plate and STOPS dead (sparks + impact frames) → grips handle with BOTH hands, drives shoulder into chest, feet sliding on stone → white cracks race like glass around tip → rips upward hip-to-shoulder`.
2. **Pose Before / Pose After**: On fast draws, slashes, and catches, state both anchor poses (`Pose before: crouched, both hands at hip. Pose after: standing tall, blade high above shoulder.`).
3. **Time-coded world evolution**: Give exact timestamps for environmental shifts (`at 4.5s smoke dome swallows sun → violet dusk; at 41.5s grapple shockwave blows smoke away → pink sunset floods back`) so the whole 45s sequence feels alive.
4. **Separate color channels**: Explicitly fence off ambient sky color, fire color, aura color, and natural skin tone so the model doesn't wash the whole frame into muddy purple or monotone red.
5. **Zero shortcuts across chapters**: Re-paste the entire Block 2 and Block 3 in Chapter 2, Chapter 3, ..., Chapter 8. Video models have zero cross-clip memory.
