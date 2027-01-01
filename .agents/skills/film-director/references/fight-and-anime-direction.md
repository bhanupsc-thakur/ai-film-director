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

## 2. Exchange Rhythm & Camera-as-Third-Fighter Rules

AI models default to metronomic `punch → reset to idle → punch → reset` trading. Break AI fight monotony with five structural rules:

1. **Fight in exchanges with NO return to neutral rest**: Chain `opener → parry/counter → off-balance reposition → accent hit` inside one continuous physical exchange; fighters only reset when physically knocked back or separated by a barrier.
2. **Break the rhythm (`ta-ta-ta, TA`)**: Group three quick probes, feints, or traps into one heavier decisive beat instead of evenly spaced 1-2-1-2 strikes.
3. **Cut ON the hit**: Place editorial cuts at the exact impact frame (or 2–3 frames after hit-stop), never after a lingering follow-through that kills kinetic transfer.
4. **Cap slow motion to ONCE per clip**: One deliberate `1/5x`–`1/8x` speed ramp (e.g., blade clearing an eye or disarm snap) amplifies weight; stacking 2–3 slow-motion beats inside one clip flattens urgency.
5. **Camera like a third fighter + hidden transitions**: Let the camera duck under swings, recoil off impacts, and hide simulated-oner cuts inside **whip pans, shoulder/body wipes, or bursting sand/debris splashes**.

### Half-Second Clinch Scripting (`0.4–0.6s` Beats) & Macro Fight Arc
- **Macro Fight Arc (Multi-Chapter Fights)**: Structure extended fights around visible momentum reversals (*Strong Opening → Protagonist Overwhelmed / Disarmed → Tactical Adaptation & Reversal → Climax / Twist*) rather than flat damage trading.
- **Clinch / Grappling Mode (5s–12s tight clips)**: When fighters are locked chest-to-chest, switch from 1.0–2.5s broad beats to **`0.4–0.6s` half-second beats** with fixed screen sides, exact actor counts (*"Exactly two fighters"*), and an explicit **cost per hit** (jaw snap, boot slip in sand, blood mist, grip break). For complex limb entanglements or throws, attach a 4s smooth mannequin previz (`PV`).
- **Consumable & Weapon State Continuity**: Track exact ammo/magazine counts, disarms, dropped blades, and progressive wound states across shots and chapters in `chapters.json` (`prop_counters` and `character_states`).

## 3. Causal Action Test ("Strip the VFX" Check)

Before approving any fight storyboard, mentally mute all camera jargon, glowing auras, and sparks, and read only the fighters' physical sequence:
1. Who holds initiative at the start?
2. What concrete action by Fighter A forces Fighter B to abandon their current plan?
3. What visible opening, leverage, or error lets the turning point happen *before* the victory pose?
4. Do the fighters have distinct movement signatures? (e.g., Agile fighter: zigzags, rebounds off pillars, shadow dives; Heavy bruiser: straight-line smashes straight through pillars.)
5. Does **every landed hit have a visible physical cost** (recoil, broken guard, blood/dust, displaced footing)?

If the sequence reduces to alternating poses followed by a sudden victory stance, redesign the causal exchange before moving to prompts.

## 4. Zero-Bloat Fight Move Lookup (`scripts/fight_moves.py`)

Rather than dumping hundreds of move names into prompt context, query the structured move catalog (`data/fight-moves.json`, 12 archetypes) on demand for the exact style, range, and exchange slot you are directing:

```bash
# List available fighting archetypes
python3 scripts/fight_moves.py --list-styles

# Pull 5 close/clinch counter moves for dagger CQC or Muay Thai
python3 scripts/fight_moves.py --style dagger-cqc --range clinch --role counter --limit 5

# Generate a ready-to-adapt 4-beat "ta-ta-ta, TA" exchange (opener -> counter -> reposition -> finisher)
python3 scripts/fight_moves.py --exchange 4 --styles "muay-thai,judo-wrestling" --markdown
```

**No-CLI fallback (web chats / Gems / Custom GPTs)**: Pick two contrasting silhouettes/archetypes from this compact matrix so fighters never share identical motion:
- *Close / Clinch*: Boxing (slips/hooks), Muay Thai (collar-tie knees/elbows), Wing Chun (trapping/centerline), Dagger CQC (body-to-body thrusts/strips), Grappling (wrist locks/standing chokes)
- *Mid / Throws*: Judo/Wrestling (hip/collar/neck throws), Capoeira (low sweeps/inverted evasions), Taekwondo (spinning/axe kicks), Sword/Katana (iaido draws/binds), Polearm/Staff (vaults/hooks)
- *Anime / Environmental*: Aerial Sakuga (wall-kicks, pillar ricochets, ground-slide brakes), Heavy Bruiser (pillar barges, wall slams, shockwave pounds)

## 5. Impact Frames, Hit-Stop & Flash Discipline

- **Hit-Stop**: freeze the exact contact frame for **2–3 frames** with a shockwave ring and suspended sparks before snapping into follow-through.
- **Impact Frames**: reserve **2–3 frames** of high-contrast black-and-white ink silhouettes or inverted-color frames for the biggest collisions only.
- **Flash Cap**: white or black flash frames last **2–4 frames max**—never allow full empty white/black/pink frames longer than that, and never rely on strobe flashing to hide missing choreography.
- **No wide shots of a short desperate run** when emotional intensity is the goal: keep a tight profile close-up racing right beside the runner's face while fires and speed lines tear past behind them and rubble bursts along the bottom edge of frame.

## 6. Medium-Specific Action Rules

- **Crisp Modern Anime / Sakuga (Default Fight Style)**: Hard-edged two-tone cel shading, varied-weight ink lines, crisp silhouettes, natural skin tones shielded from sky/aura color bleed, controlled hit-stops & B&W impact frames.
- **Experimental Off-Model 2D Animation (Optional Diko Sakuga Mode)**: Extreme forced perspective (foreground fist/foot filling 70–85% of frame while leaving an explicit visibility gap for eyes/target), elastic squash-and-stretch with delayed follow-through (cloth/hair moving along previous impulse while body reverses), animated on 2s for normal beats and 1s for explosions/impacts. Only enable when explicitly requested for the scene's style.
- **Cinematic / Grounded Action**: Grounded center of gravity, authentic weight transfer, foot traction, explicit focal lengths (`24mm`/`35mm`/`85mm`) + crisp shutter (`1/200s` or `180°`), and camera shake off-axis from the exact readability instant.
- **Temporary Style/Damage Transitions**: Always specify `Trigger Beat → Affected Object/Layer → Exit Condition → Lasting Consequence`. When an impact frame or smoke tint clears, plot damage (cracked plate, bleeding cut, chipped weapon) MUST persist.
