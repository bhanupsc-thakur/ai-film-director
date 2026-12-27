# Fight Choreography & Anime Action Direction

Synthesizes battle-tested AI anime combat principles (DeRonin's 122-take production fixes) with classical causal action and sakuga craft (Diko Director).

## 1. The Seven Combat Fixes (Preventing AI Fight Slop)

| Beginner Trap | Production Fix |
| --- | --- |
| **63 cuts in 45 seconds** (unreadable strobing chaos) | **~15–22 shots per 45 seconds**, **one tactical idea per beat** (1.0–2.5s real action, 1.0–1.5s light-trail bursts, <=1.0s face close-ups). |
| **Swinging at thin air** (characters trade disconnected poses) | **Every strike aims at a body target and lands** (or triggers an explicit parry/dodge with visible counter-reaction). |
| **Rubber-arm short weapons** (dagger hits from 6 feet away) | **Lock physical distance**: short blade strikes require **body-to-body contact** (shoulder driven into opponent's chest) with explicit resistance before penetration (`tip hits armor and STOPS → both hands drive weight → armor cracks like glass → slash upward`). |
| **Disembodied light streaks on empty sky** | **Light trails ARE the fight**: every streak has a small sharp fighter at its tip; trails bounce off real landmarks, carve water/rock, and every trail crossing triggers a starburst + **3–6 frame real clash close-up** (claw on blade, knee to helmet). |
| **Static, unreactive arena** | **The world reacts on a timeline**: pillars crack and explode on impact, dust clouds swallow the sunset at a declared timestamp (shifting palette from pink sunset to violet dusk), and a late shockwave clears the smoke back to sunset. |
| **Instant unexplained power flashes** | **Cast powers step-by-step**: `hand/stance → eye ignition → ground/air reaction → trajectory → impact result`. |
| **Blurry speed smears hiding bad faces** | **Crisp 1080p sharpness** (unless explicitly directing experimental off-model 2D smear frames): show speed via crisp key poses, sharp radial/horizontal speed lines, and bursting debris—never out-of-focus faces. |

## 2. Causal Action Test ("Strip the VFX" Check)

Before approving any fight storyboard, mentally mute all camera jargon, glowing auras, and sparks, and read only the fighters' physical sequence:
1. Who holds initiative at the start?
2. What concrete action by Fighter A forces Fighter B to abandon their current plan?
3. What visible opening, leverage, or error lets the turning point happen *before* the victory pose?
4. Do the fighters have distinct movement signatures? (e.g., Agile fighter: zigzags, rebounds off pillars, shadow dives; Heavy bruiser: straight-line smashes straight through pillars.)

If the sequence reduces to alternating poses followed by a sudden victory stance, redesign the causal exchange before moving to prompts.

## 3. Impact Frames, Hit-Stop & Flash Discipline

- **Hit-Stop**: freeze the exact contact frame for **2–3 frames** with a shockwave ring and suspended sparks before snapping into follow-through.
- **Impact Frames**: reserve **2–3 frames** of high-contrast black-and-white ink silhouettes or inverted-color frames for the biggest collisions only.
- **Flash Cap**: white or black flash frames last **2–4 frames max**—never allow full empty white/black/pink frames longer than that, and never rely on strobe flashing to hide missing choreography.
- **No wide shots of a short desperate run** when emotional intensity is the goal: keep a tight profile close-up racing right beside the runner's face while fires and speed lines tear past behind them and rubble bursts along the bottom edge of frame.

## 4. Medium-Specific Action Rules

- **Crisp Modern Anime / Sakuga (Default Fight Style)**: Hard-edged two-tone cel shading, varied-weight ink lines, crisp silhouettes, natural skin tones shielded from sky/aura color bleed, controlled hit-stops & B&W impact frames.
- **Experimental Off-Model 2D Animation (Optional Diko Sakuga Mode)**: Extreme forced perspective (foreground fist/foot filling 70–85% of frame while leaving an explicit visibility gap for eyes/target), elastic squash-and-stretch with delayed follow-through (cloth/hair moving along previous impulse while body reverses), animated on 2s for normal beats and 1s for explosions/impacts. Only enable when explicitly requested for the scene's style.
- **Live-Action / Photoreal CG**: Grounded center of gravity, authentic weight transfer, foot traction, lens physics, and camera shake off-axis from the exact readability instant.
- **Temporary Style/Damage Transitions**: Always specify `Trigger Beat → Affected Object/Layer → Exit Condition → Lasting Consequence`. When an impact frame or smoke tint clears, plot damage (cracked plate, bleeding cut, chipped weapon) MUST persist.
