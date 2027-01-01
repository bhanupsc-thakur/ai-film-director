# Camera Language, Blocking, Acting & Sound Direction

## 1. Spatial Lock & 180° Axis Discipline

- **Declare fixed screen sides up front.** Example: *"Warden always on screen-LEFT; Courier always on screen-RIGHT; Courier charges right-to-left. Camera stays on Courier's side and never crosses the line."*
- **Re-compute every reverse angle.** On a reverse shot, recalculate foreground occlusion, key light side, eye-line direction, and background landmarks. Never copy a lighting direction from the previous angle if the camera rotated 180°.
- **Every shot must be readable standalone.** Cover all adjacent rows and read only one shot's camera column: can you still tell where the camera sits, which direction it points, and who fills which portion of the frame? Never write *"same angle as Shot 2"* without restating position and orientation.

## 2. Acting & Performance Beats (Speaker + Listener)

- **Always direct the listener.** Emotional turns usually land on the person *hearing* the line, not the speaker. Specify exactly which word makes the listener's hand freeze, gaze shift, or breath drop.
- **Decouple body stillness from camera motion.** Write an actor's frozen posture and the camera's movement in **separate sentences** (*"She holds completely still, chest rising once on a shallow breath. Separately, the 35mm camera slowly arcs 20 degrees right."*). Merging *"still"* and camera motion in one clause often freezes the camera into a static JPEG.
- **Script living micro-idles for non-speaking actors.** Whenever a character stands, watches, or listens for >2 seconds, include subtle organic motion (shallow breathing, blink, jaw shift, wind catching hair/fabric) so they never turn into stiff mannequins.
- **Avoid simultaneous beat overload.** In dialogue/drama shots, check clarity if a single beat stacks more than 3 simultaneous actions, >4 sequential physical steps, or >3 causal links. Stagger secondary motion so the audience reads the primary turn cleanly.
- **Prop handoff 4-step chain**: For every plot-important prop transfer, account for `Holder A → Dual Contact → Weight Transfer → Release`. Never let a prop teleport hands or vanish off-camera without explanation.

## 3. Camera Movement & Rhythm Rules

- **Motivate every move (or hold).**
  - **Stillness / Locked frame**: builds dread, exposes micro-acting, or lets the viewer compare two competing trajectories in one frame.
  - **Kinetic / Continuous camera (action)**: keep the camera in motion—racing beside a runner, whipping behind a shoulder, spinning around a clash, crash-zooming onto a decisive detail—and **never use the same angle twice in a row**.
  - **Timed Multi-Leg Camera Moves (FPV / Oner / Establishing Flythroughs)**: Break continuous camera flights into explicit timestamped legs (`0.0–0.5s whip pan left → 0.5–2.2s cliff dive → 2.2–5.2s three banking curves → 5.2–8.0s climb and alignment → 8.0–11.0s settle hold`) paired with plain-language scale anchors (*"eight-story walls"*, *"fighter looks tiny against the pit"*).
  - **Wave Rhythm**: alternate density cleanly (`Stillness → Charge → Held Breath → Release → Ringing Silence`). Constant maximum noise flattens the climax.
- **Optical vs. Graphic Framing**:
  - Cinematic / optical shots: specify lens focal length (`24mm` close distortion, `35mm` handheld combat, `50mm` natural eye-line, `85mm` intimate compression), shutter clarity (`180°` or `1/200s` crisp motion), height, and focus shifts.
  - Flat 2D / graphic animation: specify frame ratio, foreground/midground/background layers, line weight, occlusion gaps, and parallax instead of forcing irrelevant lens bokeh terminology.

## 4. Sound-Led Sequencing & Audio Boundaries

- **Sound leads the eye.** A footstep, scrape of steel, intake of breath, or sudden drop to silence 0.25–0.5s before a cut pulls the viewer seamlessly across the edit.
- **Within-clip vs. cross-clip sound:**
  - Inside one generated clip: dialogue or ambience can bridge a cut cleanly (J-cut / L-cut); write each spoken line *once* on its trigger beat.
  - Across separate generated clips: NEVER pre-generate Clip N+1's dialogue or sudden impact SFX at the end of Clip N. Leave ambient room tone/wind and reserve cross-clip audio bridges for post-production editing (DaVinci Resolve).
- **Default BGM OFF during generation.** Use diegetic sound, breath, impacts, wind, and deliberate silence to carve rhythm; mix score separately in post.
