# Timecoded Dailies Review & Surgical Re-Roll Protocol

Never rewrite an entire working chapter prompt when only 3 seconds broke. Follow DeRonin's surgical audit loop: **"Check action continuity and sound. List ONLY the bad timecodes."**

## 1. Strict Dailies Output Format

When reviewing a generated take (video frames, clip description, or user notes), return ONLY failing segments + the verdict—preserve passing ranges untouched:

```markdown
### Dailies Audit — CH07_P3 | Take #04 | Verdict: PARTIAL KEEP (Keep 0:00.0–0:03.8 & 0:06.1–0:09.0; Fix 0:04.0–0:06.0)

| Bad Timecode | Defect Class | Observed Failure | Minimal Surgical Fix |
| --- | --- | --- | --- |
| 0:04.0–0:04.5 | Distance / Contact | Blade pierces chest from arm's length with stretched forearm | Add explicit body-to-body distance lock in Block 3 + write `tip slams plate and STOPS dead` on 4-4.5s |
| 0:04.5–0:05.25 | Identity Drift | Antagonist helmet closes over mouth & beard | Reinforce Block 2: `OPEN-FACED helmet—mouth, moustache, and goatee ALWAYS visible; NEVER closed visor` |
| 0:05.5–0:06.0 | Audio Sync | Metal crack sounds 0.5s early before blade bites | Move `sharp ice-crack SFX` explicitly into 5.25-6s after `white cracks race outward` |
```

## 2. Failure Taxonomy & Root-Cause Fixes

| Defect Class | Typical Symptom | Root Fix (Change ONE Cause First) |
| --- | --- | --- |
| **Identity Drift** | Helmet closes, face morphs, hair/armor recolors, cape spawns | Add explicit positive + `NEVER` lock in Block 2; check character sheet neutrality if recurring across 3+ takes |
| **Color Bleed** | Pink sunset turns skin purple or turns orange fire crimson | Add explicit `NATURAL COLORS` channel fence in Block 3 separating skin, fire, sky, and aura |
| **Cut-Density Chaos** | Unreadable strobing, half-finished swings, teleported poses | Reduce shot count toward ~15–22 per 45s; give each beat ONE clear tactical idea |
| **Distance / Rubber-Arm** | Short weapon lands from wide gap; limbs stretch unnaturally | Lock body-to-body contact (`shoulder pressed to chest`) and write `Pose before → Pose after` |
| **Ghost Trails / Empty Sky** | Glowing lines swirl on blank void with no visible fighters | Anchor every trail tip to a sharp dark fighter figure + mandate 3–6f real clash close-ups + breaking terrain |
| **Face Blur / Smear** | Fast movement smears faces or softens line art | Strengthen `SHARPNESS, NO BLUR` rule: crisp 1080p Blu-ray frames, speed via speed lines & debris only |
| **180° Axis Flip** | Fighters suddenly swap screen-left and screen-right | Lock `POSITIONS, FIXED` in Block 3 and state camera never crosses the line |
| **Start/End Seam Break** | First 0.5s redraws/jumps or final frame misses next chapter | Enforce `0-0.5s SAME FRAME as start image, no cut/no redraw`; or harvest actual winning end frame to seed Chapter N+1 |
| **Audio / BGM Contamination** | Unwanted music swells or stray text/subtitles appear | Verify explicit `no music, no BGM, no subtitles, no text, no UI` in Block 1 and strip musical metaphors from shots |

## 3. Salvaging Partial Takes (Cutting Costs)

A 45-second take with 38 killer seconds and one 7-second glitch is often a **PARTIAL KEEP**, not trash:
- Cut the clean 38s straight into DaVinci Resolve.
- Extract the exact clean frame right before the break (`0:38.0`) and right after (`0:45.0`) and run a tight **7-second bridge re-roll** instead of re-rolling all 45 seconds!

## 4. Honest Inspection Rule

If you have NOT directly viewed the actual generated video frames or audio, clearly mark the review as *"Based on user notes / prompt text only (rendered clip not inspected)"*. Never invent observed visual glitches.
