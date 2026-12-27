# Three-Pass Shot Review Protocol

Every newly designed or substantially revised storyboard passes **Gate 1 (First-Shot Gate)** before expansion and **Gate 2 (Full-Board Gate)** before handoff to Art or Video Prompting. See [subagent-qa-gates.md](../../ai-film-director/references/subagent-qa-gates.md) for dispatch mechanics.

## Step 0: Blind Read (Mandatory)

Read ONLY the shot table first—hiding director commentary and plot summary. Answer:
1. Where does your eye land in the first 0.5 seconds?
2. Which single beat changes tension or flips initiative?
3. What physical state remains on screen at the final frame?

Then compare against the locked script and run all three passes below.

## Pass 1: Script, Dialogue & Audio Clock

- **Coverage**: Every locked line, interruption, required reveal, prop handoff, and plot beat appears in a specific shot—nothing silently dropped, nothing unauthorized added.
- **Verbatim Dialogue**: Exact wording, speaker attribution, language, and cut point; each spoken line appears once.
- **Honest Runtime Math**: Spoken lines (~2.5 words/sec) + breath/reaction beats + action time fit honestly inside the declared shot duration. Sequential steps sum; overlapping actions take the longest path. Never cram dialogue by assuming sped-up delivery.
- **Clip Audio Boundary**: Audio bridges inside one generation clip are allowed; cross-clip bridges are explicitly deferred to post-production so Clip N never leaks Clip N+1's sound.

## Pass 2: Mute Visual Readability

Turn sound off mentally and verify every frame reads visually:
- **Camera Independence**: Each shot states camera position, angle, scale, and motion explicitly (no *"same as Shot 1"* shortcuts).
- **180° Axis & Geography**: Screen-left / screen-right lock holds across cuts unless a motivated on-screen turn or tracking pass crosses the line cleanly.
- **Distance & Contact Physics**: Short weapons strike body-to-body; blows show resistance and reaction; close-ups don't describe off-frame feet unless reframed or shown via shoulder shift/sound.
- **No Stagnant/Repeated Angles**: Adjacent cuts change angle or scale purposefully; no face close-up stalls >1s during high-speed combat unless intentional dramatic pause.

## Pass 3: Cut-by-Cut Continuity & Pacing Density

Check all `N - 1` cut boundaries (plus Start Frame and End Frame anchors if chained):
- **Cut-Out → Cut-In Eye Match**: Where was the viewer looking at the last frame of Shot K? Can they immediately locate the subject on frame 1 of Shot K+1 without hunting?
- **Pacing Budget**: For a 45s action chapter, flag cut density >25 shots (hard reject >30 cuts unless explicitly designed as a rapid montage) so the video model has room to complete real movement.
- **Persistent Consequences**: Damage, blood, dropped weapons, cracked terrain, and lighting transitions persist across cuts until a concrete event changes them.
- **Generation Feasibility**: Confirm no single shot mixes contradictory lighting, teleported props, or overcrowded simultaneous actions that will force endless re-rolls.

## Defect Reporting Format

Return `PASS` with concrete visual/audio evidence, or `REJECT` listing per-defect: `Shot ID / Boundary | Evidence | Viewer/Model Failure Mode | Minimal Fix`. Never approve conditionally or override a `REJECT` by majority vote.
