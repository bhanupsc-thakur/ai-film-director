# Seedance Prompt QA & Asset Verification (Gate 4)

Every newly authored or materially revised Seedance prompt (V8 or Zone B of an A/B Card) MUST pass mechanical linting AND independent subagent QA before delivery.

## Step 1: Run Deterministic Linter & Asset Checker

```bash
# Reference-anchored Seedance V8 prompt
python3 scripts/lint_prompt.py --mode seedance \
  --assets "L01_Laundromat_Night,C01A_Mira_GreyWorkShirt,A01_Mira_CalmLow" \
  path/to/seedance-prompt.txt

# Pure Text-to-Video Seedance prompt (expects zero @Asset tags)
python3 scripts/lint_prompt.py --mode seedance --t2v path/to/seedance-t2v.txt
```

Fix every `ERROR` (and review every `WARN`) before running subagent QA:
- Missing required V8 blocks (`[STYLE LOCK]`, `CLIP`, `[SOUND DESIGN]`, `[NEGATIVE]`; plus `[REFERENCE ANCHORS]` when not `--t2v`)
- Exact `@AssetName` mismatch, malformed bracket tags, missing expected assets, unexpected unapproved assets, or duplicate selection entries
- `@AssetName` tags accidentally leaked into shot body instead of staying inside `[REFERENCE ANCHORS]`
- **Seedance 15,000-character ceiling**: `WARN` > 13,500 chars, `ERROR` > 15,000 chars
- **Previz anti-bleed fence**: if a `PV` / previz / mannequin / block clip is referenced, prompt MUST forbid clay/mannequin/flat-color bleed-through
- **Slow-motion cap**: `WARN` if >1 slow-motion ramp appears in a single clip
- **Bilingual / CJK dialogue language lock**: `WARN` if CJK prose contains spoken dialogue without naming the spoken language
- Timecode gaps, overlaps, or duration mismatch (when timecodes are used)
- Missing BGM-off / clean-canvas restrictions (unless `--allow-bgm`) or unresolved placeholders

## Step 2: Independent Subagent Prompt QA

Send the exact copy-pasteable Zone B / V8 text + source storyboard + selected asset list to an isolated read-only reviewer ([subagent-qa-gates.md](../../ai-film-director/references/subagent-qa-gates.md)):

1. **Blind Read**: Confirm opening eye point, primary dramatic/physical turn, and exact closing state without reading Zone A notes.
2. **A → B Parity (if Production Card)**: Every Shot ID, dialogue line, and selected asset in Zone A maps cleanly to Zone B, while zero internal metadata/next-clip spoilers leak into Zone B.
3. **Anti-Leak & Identity Check**: Confirm `[NEGATIVE]` prevents character-sheet grid borders, panel labels, studio backdrops, and previz clay/block colors from leaking; confirm 2+ fighter clips include a One-Sentence Visual Identity Anchor and exact/zero-count locks.
4. **Action, Weather & Sound Continuity**: Verify every prop transfer, eye-line, persistent weather cue (restated per shot), decoupled camera/stillness phrasing, and audio cue matches the locked storyboard with no duplicated dialogue or cross-clip audio leaks.

Revise and re-submit until the final revision passes both `lint_prompt.py` and Gate 4 Prompt QA.
