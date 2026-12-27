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

Fix every `ERROR` before running subagent QA:
- Missing required V8 blocks (`[STYLE LOCK]`, `CLIP`, `[SOUND DESIGN]`, `[NEGATIVE]`; plus `[REFERENCE ANCHORS]` when not `--t2v`)
- Exact `@AssetName` mismatch, malformed bracket tags, missing expected assets, unexpected unapproved assets, or duplicate selection entries
- `@AssetName` tags accidentally leaked into shot body instead of staying inside `[REFERENCE ANCHORS]`
- Timecode gaps, overlaps, or duration mismatch (when timecodes are used)
- Missing BGM-off / clean-canvas restrictions (unless `--allow-bgm`) or unresolved placeholders

## Step 2: Independent Subagent Prompt QA

Send the exact copy-pasteable Zone B / V8 text + source storyboard + selected asset list to an isolated read-only reviewer ([subagent-qa-gates.md](../../ai-film-director/references/subagent-qa-gates.md)):

1. **Blind Read**: Confirm opening eye point, primary dramatic/physical turn, and exact closing state without reading Zone A notes.
2. **A → B Parity (if Production Card)**: Every Shot ID, dialogue line, and selected asset in Zone A maps cleanly to Zone B, while zero internal metadata/next-clip spoilers leak into Zone B.
3. **Anti-Leak Check**: Confirm `[NEGATIVE]` prevents character-sheet grid borders, panel labels, and studio grey backdrops from appearing in rendered shots.
4. **Action & Sound Continuity**: Verify every prop transfer, eye-line, and audio cue matches the locked storyboard with no duplicated dialogue or cross-clip audio leaks.

Revise and re-submit until the final revision passes both `lint_prompt.py` and Gate 4 Prompt QA.
