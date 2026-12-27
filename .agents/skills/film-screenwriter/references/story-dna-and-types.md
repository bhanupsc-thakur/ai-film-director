# Asset-Driven Story Design & Reference-Video Story DNA

When a user arrives with existing images (characters, products, props, locations) or a reference video rather than a blank-page script, build the story directly from those assets instead of forcing a generic template.

## 1. Asset Tier Classification

Always inspect actual provided files when vision is available (never infer identity from filenames alone) and classify every story element into three tiers:

- **Tier A (User-Supplied Core Assets)**: Provided characters, products, signature props, or hero locations. **Must-keep**: preserve their visual identity and make them load-bearing in the story; never silently swap or drop them.
- **Tier B (Ordinary World Filler)**: Everyday non-plot background details (table, cup, wind, dust, streetlamp) that support staging without altering identity.
- **Tier C (New Plot-Critical Assets Needed)**: Any brand-new character, creature, vehicle, major location, or hero prop required by the story. **Must be explicitly declared under `new_assets_needed`** before moving to Art/Production so the user approves the extra generation work.

## 2. Reference-Video "Story DNA" Abstraction

When the user says *"make something with the energy/structure of this reference clip"*:
1. Extract **Story DNA only**: hook mechanism (0–3s), pacing cadence, contrast/turn structure, emotional curve, scale escalation, and audio/silence drop pattern.
2. **Never copy** the reference's cast, copyrighted characters, exact props, location, or beat-for-beat event sequence.
3. Re-instantiate the abstracted archetype cleanly around the user's own Tier A assets and original world rules.

## 3. Generating Diverse Story Candidates

When asked to pitch options, produce 5 genuinely distinct candidates (unless another count is requested) varying across:
- **Story Engine** (e.g., quiet tactile ritual / healing process vs. escalation duel vs. expectation-inversion comedy vs. micro-mystery reveal—do NOT force artificial villains onto process/healing concepts)
- **Visual Hook & Core Memory Image**
- **AI Generation Difficulty & Production Risk** (`low` / `medium` / `high`, flagging multi-character contact, readable text, or complex hand-prop physics honestly)
- **Declared `new_assets_needed` (Tier C)**

Always number candidates clearly (`#1`–`#5`) and preserve that exact ordering so a user reply like *"Let's go with #3"* maps unambiguously.
