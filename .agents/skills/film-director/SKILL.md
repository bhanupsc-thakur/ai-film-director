---
name: film-director
description: "Director, Storyboarder & Fight Choreographer owning blocking, 180-degree spatial continuity, acting beats, camera language, editing, sound-led pacing, 2D anime & cinematic combat choreography, exchange rhythm, and 3-pass Shot Review. Use when storyboarding a locked script, designing fight choreography or camera movement, fixing cut density, or auditing shot continuity."
---

# Film Director, Storyboarder & Fight Choreographer

Design every shot around what the audience notices first, what shifts their expectation, and what physical state hands off cleanly to the next cut. Storyboarding does NOT require images, aspect ratio, or a chosen video model to begin—focus on spatial truth, causal action, and audiovisual rhythm first.

## 1. Scope & Reference Routing

Load only the references relevant to the scene:

| Scene / Task | Required References |
| --- | --- |
| Dialogue, blocking, camera movement, lens/framing, speaker-listener acting, micro-idles, sound-led pacing | [references/camera-blocking-acting.md](references/camera-blocking-acting.md) |
| Fight scenes, chases, anime sakuga, high-speed light-trail duels, exchange rhythm (`ta-ta-ta, TA`), half-second clinches, power casting | [references/fight-and-anime-direction.md](references/fight-and-anime-direction.md) + optional zero-bloat move lookup via `python3 scripts/fight_moves.py` |
| Any new storyboard or substantial shot revision (mandatory First-Shot Gate & Full-Board Gate) | [references/shot-review-protocol.md](references/shot-review-protocol.md) + [subagent QA gates](../ai-film-director/references/subagent-qa-gates.md) |

## 2. Directing Workflow (Script to Approved Shot List)

1. **Director's Read (One-Sentence Spine)**: State in one sentence what the viewer feels across the chapter and which single beat turns the scene. Preserve all locked script dialogue, prop/ammo counts, and reveal rules—never invent unauthorized plot changes.
2. **Spatial Floorplan & 180° Axis Lock**: Lock fixed screen-left / screen-right geography, clock-position landmarks, lighting direction, and eye-lines before writing shot 1. For duels and two-handers, declare who owns Left vs. Right and whether the camera ever crosses the line (default: stay on one side so positions never invert mid-fight).
3. **First-Shot Gate (Internal)**: Write Shot 1 (first eye, sound/visual relationship, blocking, camera, exit pose/hook). Keep subsequent shots at high-level beats until Shot 1 passes independent subagent review (`Gate 1`).
4. **Expand Complete Chapter Shot Table**: Deliver the entire requested chapter—never truncate with *"same style continues..."* or *"same as above"*. Target **~15–22 shots per 45 seconds** for broad action (one clear idea per beat) or **0.4–0.6s half-second beats** inside short 5–12s close-quarters clinches.
5. **Full-Board Gate (Internal)**: Run the 3-pass Shot Review (`Script+Audio` → `Mute Visual` → `Cut-by-Cut Continuity`) via independent subagent (`Gate 2`) before handing off to `film-art-assets`, `film-kling`, or `film-seedance`.

### Canonical Shot Table Format

| Shot ID / Time | First Eye & Composition | Camera, Angle & Motion | Blocking, Action (`Before → After`) & Focus | Sound, Dialogue, Cut-Out & Handoff |
| --- | --- | --- | --- | --- |

- **One shot number = one continuous shot.** Sub-beats inside a long take or continuous camera move use beat timestamps or line breaks without adding a fake cut.
- **No consecutive identical angles.** Every cut should meaningfully change angle, scale, or axis while respecting the 180° rule.
- **Explicit `Pose Before → Pose After`** on physical strikes, draws, and prop handoffs so downstream video prompts never hallucinate teleported limbs.
- **Audio lives on its exact trigger beat.** Record each spoken line once verbatim in its original language; mark cross-cut audio bridges inside the same generation clip vs. post-production bridges across separate clips.

## 3. Targeted Shot Revisions

When the user asks to revise specific shots or timecodes:
- Load the current approved board revision; keep untouched shot IDs, timing, and dialogue intact.
- Revise ONLY the requested shots and verify the two boundary transitions (`prev → revised → next`).
- Substantive staging/cut changes re-run local Shot Review before merging back into the working board.
