---
name: film-seedance
description: "Seedance 2.6 / Jimeng video prompt specialist authoring V8 5-block prompts and Zone A/B Production Cards with verbatim @AssetName anchoring (stills, 5s video character tapes, 3D/block previz, lens clips), 15k-char density rules, take-iteration troubleshooting, and Gate 4 QA. Use when writing, transcribing, validating, or repairing Seedance or Jimeng video prompts."
---

# Film Seedance — Seedance 2.6 / Jimeng Prompt Specialist

**"Show the look. Write the time."** Convert approved storyboards and selected visual/video/voice assets into clean Seedance 2.6 / Jimeng prompts using the **V8 5-Block Format** and optional **Zone A / Zone B Production Cards**. Keep Zone A director metadata strictly separated from Zone B copy-pasteable execution text.

Follow the crew's [manual-generation boundary](../ai-film-director/SKILL.md#1-creative-vs-execution-boundary). For Kling 4.5 Preview prompts, route to [film-kling](../film-kling/SKILL.md).

## 1. Reference Routing

| Task | Required References |
| --- | --- |
| Writing V8 5-block prompts, Zone A/B Production Cards, One-Sentence Identity Anchors, exact/zero-count locks, 15k-char density rules | [references/v8-and-ab-cards.md](references/v8-and-ab-cards.md) |
| Binding `@AssetName` stills, **5s Video Character Tapes (`VT`)**, **4s Color-Coded Previz (`PV`)**, lens clips (`LN`), crowd boards (`CR`), and choosing timecode vs. action-beat pacing | [references/asset-anchoring-and-sound.md](references/asset-anchoring-and-sound.md) |
| Fixing failed Seedance takes (previz bleed, grapple swaps, weather drop-off, frozen idles, camera freeze, invisibility/scale failures) | [references/iteration-troubleshooting.md](references/iteration-troubleshooting.md) |
| Auditing, linting, and Gate 4 Prompt QA | [references/prompt-qa.md](references/prompt-qa.md) + run `python3 scripts/lint_prompt.py --mode seedance --assets ... <file>` |

## 2. Core Seedance 2.6 Rules

1. **Pure Text-to-Video (T2V) omits all reference blocks.** When T2V is requested, describe opening composition, lighting, character appearance, and spatial landmarks directly in prose—do NOT include `[REFERENCE ANCHORS]`, `@AssetName` tags, or image/video requests.
2. **Verbatim `@AssetName` Binding (Reference Mode).** Every visual, video-tape, previz, or voice reference MUST appear in `[REFERENCE ANCHORS]` as `<<@ExactAssetName>>` (or `<@ExactAssetName>` / `《@ExactAssetName》`, one consistent bracket style per project) with the EXACT selected asset name—zero added/dropped digits, underscores, or extensions. Keep `@AssetName` tags inside `[REFERENCE ANCHORS]` only; use clean character handles in `CLIP` prose.
3. **Reference Precedence & Previz Anti-Bleed.** Prefer a **5s Video Character Tape (`VT01A_...`)** when available for the active damage stage, otherwise the multi-view Character Sheet (`C01A_...`); bind Face Models (`F01_...`) only on explicit user opt-in. Whenever a color-coded **Motion Previz (`PV`)** is attached, map every block/mannequin color to its actor/prop AND forbid clay/mannequin/flat-color bleed-through in `[STYLE LOCK]` and `[NEGATIVE]`.
4. **Prevent Identity Swaps & Hallucinated Extras.** For 2+ fighter scenes, include a **One-Sentence Visual Identity Anchor** plus explicit exact/zero-count locks (`"Exactly two fighters"`, `"identical spectators side by side: zero"`).
5. **Respect Seedance's 15,000-Character Ceiling & Dialogue Language Lock.** Stay under 15,000 characters (warn >13,500). If writing dense multi-shot prompts in Mandarin to pack more timing detail under 15k chars, explicitly declare the spoken dialogue language on every dialogue beat so speech does not silently switch to Chinese.
6. **Choose Timeline Mode & Pass Gate 4 QA.** Use **Timecode Mode (`[0-0.5s]`, `[0.5-1.1s]`)** for clinches, tight audio sync, and hard cuts; use **Action-Beat Mode** for organic dramatic acting. Always run `scripts/lint_prompt.py --mode seedance` and Gate 4 Prompt QA before delivery.
