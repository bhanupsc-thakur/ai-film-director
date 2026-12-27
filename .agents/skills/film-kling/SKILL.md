---
name: film-kling
description: "Kling 4.5 Preview video prompt specialist authoring Text-to-Video, First-Frame I2V, and Start+End Chained I2V prompts via the 4-Block Storyboard Skeleton (0.5s shot lists) or Diko 11-Section Sakuga format, enforcing <=45s limits, BGM-off defaults, drift-locks, and Gate 4 QA. Use when writing, transcribing, linting, or repairing Kling 4.5 video prompts."
---

# Film Kling — Kling 4.5 Preview Prompt Specialist

Translate approved storyboards and locked character sheets into clean, self-contained, copy-pasteable Kling 4.5 Preview prompts (up to **45 seconds / ~16,000-token reference budget**). Never drop into vague adjective soup—write every prompt like a director's shooting sheet.

Follow the crew's [manual-generation boundary](../ai-film-director/SKILL.md#1-creative-vs-execution-boundary). For Seedance/Jimeng prompts, route to [film-seedance](../film-seedance/SKILL.md).

## 1. Choose Prompt Format & Input Mode

### Prompt Format Selection
- **Default — The 4-Block Storyboard Skeleton** (`HEADER → CHARACTERS → FIXED RULES → SHOT BY SHOT`): Use for anime fights, dialogue scenes, commercials, trailers, finales, and multi-chapter Start+End chained productions. Read [references/four-block-skeleton.md](references/four-block-skeleton.md).
- **Optional — Causal Action / 11-Section Sakuga Format**: Use when directing hyper-expressive off-model 2D hand-drawn animation (extreme foreshortening, elastic squash-and-stretch, frame-by-frame object transfers) or when explicitly requested. Read [references/sakuga-and-causal-method.md](references/sakuga-and-causal-method.md).

### Input Mode Selection
1. **Start + End Frame Chained I2V (Recommended for multi-chapter films)**: Feed both `KF<CH>_Start` and `KF<CH>_End` plus Character Sheet references. Block 1 declares exact Start & End frame lock; `0-0.5s` starts on `SAME FRAME as the start image` with zero cut/redraw; final beat eases cleanly into `END FRAME, matching the end image EXACTLY`.
2. **Single First-Frame I2V**: Feed ONLY `KF<CH>_Start`. Start from its visible posture/grip/framing without resetting motion; describe the ending pose in prose without claiming an attached end image.
3. **Pure Text-to-Video (T2V)**: No image references, no `"matching the start image"` phrases, no `@Asset` tags. Describe the full opening composition, lighting, character state, and spatial layout directly in text on `0-0.5s`.

## 2. Reference Routing

| Task | Required References |
| --- | --- |
| Writing any 4-Block Kling 4.5 prompt (action, drama, dialogue, finale) | [references/four-block-skeleton.md](references/four-block-skeleton.md) + [references/timing-sound-and-bgm.md](references/timing-sound-and-bgm.md) |
| Learning or writing Causal Action / extreme 2D Sakuga 11-Section prompts | [references/sakuga-and-causal-method.md](references/sakuga-and-causal-method.md) + [references/timing-sound-and-bgm.md](references/timing-sound-and-bgm.md) |
| Auditing, linting, or verifying any newly written or materially revised Kling prompt | [references/prompt-qa.md](references/prompt-qa.md) + run `python3 scripts/lint_prompt.py --mode kling <file>` |

## 3. Non-Negotiable Kling 4.5 Rules

1. **Re-write EVERY character's full visual spec in EVERY prompt.** Never write `"same as Chapter 1"` or `"same as above"`. Paste the full Verbal Drift-Lock Card (including `NEVER` anti-drift prohibitions) into Block 2 every single time.
2. **Default BGM OFF, Text OFF, UI OFF.** Every standalone prompt MUST explicitly state *"Sound effects [and dialogue] only; no music, no BGM, no subtitles, no text, no captions, no on-screen UI"* unless the user explicitly asks for generated music in a declared range. Score is mixed cleanly in DaVinci Resolve after cutting keepers.
3. **Respect the Pacing Ceiling (~15–22 shots per 45s).** One clear tactical or emotional idea per beat. Never cram 50–63 micro-cuts into 45 seconds.
4. **Lock Screen Geography, Natural Colors & Sharpness.** Specify left/right 180° side lock, shield natural skin & fire tones from sky/aura tint bleed, and enforce crisp 1080p sharpness (speed via crisp poses, speed lines, and flying debris—no face blur unless explicitly requesting experimental 2D smears).
5. **Mandatory Pre-Delivery Verification.** Run `python3 scripts/lint_prompt.py --mode kling [--chained] <prompt_file>` AND pass independent Gate 4 Prompt QA before delivering the copy-pasteable prompt.
6. **Clean Copy-Paste Output.** When the user asks only for the prompt, output ONLY the clean copy-pasteable prompt text inside a code block—no internal review chatter, placeholders, or notes mixed inside the prompt body.
