---
name: film-seedance
description: "Seedance / Jimeng video prompt specialist authoring V8 5-block prompts and Zone A/B Production Cards with verbatim @AssetName reference anchoring, timecode vs. action-beat pacing, automated asset tag verification, and Gate 4 QA. Use when writing, transcribing, validating, or repairing Seedance or Jimeng video prompts."
---

# Film Seedance — Seedance / Jimeng Prompt Specialist

Convert approved storyboards and selected visual/voice assets into clean Seedance / Jimeng prompts using the **V8 5-Block Format** and optional **Zone A / Zone B Production Cards**. Keep Zone A director metadata strictly separated from Zone B copy-pasteable execution text.

Follow the crew's [manual-generation boundary](../ai-film-director/SKILL.md#1-creative-vs-execution-boundary). For Kling 4.5 Preview prompts, route to [film-kling](../film-kling/SKILL.md).

## 1. Reference Routing

| Task | Required References |
| --- | --- |
| Writing V8 5-block prompts or Zone A/B Production Cards | [references/v8-and-ab-cards.md](references/v8-and-ab-cards.md) |
| Binding `@AssetName` visual/voice references, handling face models vs. character sheets, choosing timecode vs. action-beat timelines | [references/asset-anchoring-and-sound.md](references/asset-anchoring-and-sound.md) |
| Auditing, linting, and Gate 4 Prompt QA | [references/prompt-qa.md](references/prompt-qa.md) + run `python3 scripts/lint_prompt.py --mode seedance --assets ... <file>` |

## 2. Core Seedance Rules

1. **Pure Text-to-Video (T2V) omits all reference blocks.** When T2V is requested, describe opening composition, lighting, character appearance, and spatial landmarks directly in prose—do NOT include `[REFERENCE ANCHORS]`, `@AssetName` tags, or image requests.
2. **Verbatim `@AssetName` Binding (Reference Mode).** Every visual or voice reference MUST appear in `[REFERENCE ANCHORS]` as `<<@ExactAssetName>>` (or `<@ExactAssetName>` / `《@ExactAssetName》`, matching one consistent bracket style per project) with the EXACT selected asset name—zero added/dropped numbers, underscores, or extensions. Validate mechanically with `scripts/lint_prompt.py --mode seedance`.
3. **Keep `@AssetName` tags inside `[REFERENCE ANCHORS]` only.** Inside shot descriptions (`CLIP`), refer to characters and props cleanly by their established role/character handles so prose reads naturally without repeating asset tag noise.
4. **Character Sheet first; Face Model opt-in only.** Default to the selected multi-view Character Sheet (`C01A_...`) for both face and outfit consistency. Only bind an independent Face Model (`F01_...`) when explicitly specified by the user—never bind two conflicting face sources for the same character.
5. **Choose Timeline Mode by Scene Need:**
   - **Timecode Mode (`[0-2s]`, `[2-4.5s]`)**: use for tight audio sync, dialogue hits, multi-character parallel motion, or strict cut lengths.
   - **Action-Beat Mode**: use for organic acting performances, single-shot scenes, or total-runtime-only briefs where gaze, breath, and physical triggers govern timing.
6. **Clean Copy-Paste Delivery & Gate 4 QA.** When the user asks only for a prompt, return clean V8 text (or Zone B alone). Always run `scripts/lint_prompt.py --mode seedance` and Gate 4 Prompt QA before delivery.
