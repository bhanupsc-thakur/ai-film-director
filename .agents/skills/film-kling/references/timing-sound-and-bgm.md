# Timing, Audio & BGM-Off Rules (Kling 4.5 Preview)

## 1. Local Duration & Budget Reference

- **Single-clip ceiling**: **45 seconds** (Kling 4.5 Preview reference benchmark; ~16,000-token prompt reference budget). Treat 45s as a ceiling, not a target to pad—a crisp finishing blow may be 9 seconds while a full chase chapter runs 45 seconds.
- **Splitting >45s scenes**: Divide at natural dramatic beats, impact landings, breath pauses, or scene turns so every chapter can be generated independently and chained via Start/End frames.
- **Locked >45s one-take exception**: If the user explicitly locks a single >45s uncut sequence, preserve the creative draft and note outside the prompt body that it exceeds the 45s single-generation benchmark, offering clean split options.
- **Timeline Continuity Math**:
  - Every chapter clock starts at `0s` (`0-0.5s`) and ends exactly at the declared chapter duration (`43-45s` for 45s; `7-9s` for 9s).
  - Adjacent shot intervals MUST touch seamlessly (`0-0.5s` → `0.5-1.5s` → `1.5-2.25s`) with **zero gaps** and **zero overlaps**.
  - Target **~15–22 shots per 45 seconds** (<=0.55 shots/sec average); warn above 25 shots and reject above 30 cuts unless explicitly requesting rapid flash montage.

## 2. Mandatory BGM-Off & Clean-Canvas Default

**Always disable generated background music, subtitles, and UI by default** so clips cut together cleanly in DaVinci Resolve without jarring score restarts every 15–45 seconds:

- Include explicitly in Block 1 (`HEADER`):
  `Sound effects [and dialogue] only; no music, no BGM, no subtitles, no text, no captions, no on-screen UI.`
- **Strip conflicting musical cues**: Never leave stray lines like *"epic orchestral drop"* or *"funk music explodes"* inside shot beats when BGM is disabled! Translate rhythmic energy into diegetic sound and silence:
  - Instead of *"drums stop, strings swell"* → *"ambient wind cuts out for half a beat, then steel screams on armor."*
- **Opt-in BGM exception**: Only include music generation instructions when the user explicitly requests generated BGM, and specify exact start/end ranges so it never contradicts a global BGM ban.
- **Full-mute exception**: When the user asks for total silence, write *"Completely silent throughout; generate no audio track, no SFX, and no BGM."*

## 3. Dialogue, Voice & Cross-Clip Audio Boundaries

- **Each spoken line appears ONCE** on its exact trigger beat with speaker identity, tone, volume, and verbatim wording in the original language.
- **Never attach translations** inline next to foreign-language dialogue (models may read both aloud).
- **Lip-sync & off-screen audio**: Specify when mouth movement is visible vs. off-screen voice so characters on screen do not accidentally mouth off-screen lines.
- **Cross-clip audio bridges belong in post**: Never generate Chapter N+1's first line or incoming impact SFX at the tail of Chapter N. End Chapter N with clean ambient tail or ringing silence (`a high ringing, then silence`).
