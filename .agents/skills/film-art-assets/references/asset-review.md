# Visual Asset Review & Gate 3 Protocol

Routine single-panel concepts are self-checked. Trigger **Gate 3 (Independent Risky-Asset Subagent Review)** whenever:
- A character sheet drives multi-chapter video generation (high drift risk)
- Multiple states/props appear on one board with risk of state bleed
- Cross-shot identity, handedness, or helmet/face consistency is in doubt
- The user explicitly requests an asset audit

## 1. Visual Asset Checklist

| Dimension | Pass Criteria | Reject Trigger |
| --- | --- | --- |
| **Cross-Panel Identity** | Same face structure, age, hair, eye color, height proportions, and baseline across Front / Side / Back / Close-up | Face drifts between panels, heights misalign, asymmetric scars flip sides |
| **Drift-Lock Completeness** | Paired Verbal Drift-Lock Card covers face/helmet opening, skin tone, exact colors, weapon sheath side, and explicit `NEVER` prohibitions | Image delivered with vague adjectives and no anti-drift verbal locks |
| **Lighting & Color Neutrality** | Master sheets use flat neutral background and neutral ~5000K lighting; natural skin tones untouched by sky/aura tint | Heavy neon/pink cast baked into master sheet; dramatic cast shadows obscuring armor seams |
| **Keyframe Readiness** | Start frame leaves clean spatial leverage for beat 1; End frame matches Chapter N+1 Start state; no mid-motion blur | Subject cropped at impact point; start frame pose contradicts shot 1; ghosted limbs |
| **Reference Hygiene** | Exact UID naming (`C01A_...`), no placeholder names, no panel borders/text leaked into keyframes | Invented filenames, mixed background specs, headless mannequin neck gaps left in final movie frames |

## 2. Diagnostic Rule (Never Guess Unseen Images)

If the actual image binary was not provided to you, explicitly report *"Text-only prompt audit (image pixels not inspected)"*. Never claim you visually verified a generated render you did not inspect.
