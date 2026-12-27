# Kling Prompt QA & Mechanical Linting (Gate 4)

Every newly written or materially revised Kling 4.5 prompt—including direct transcriptions of approved storyboards—MUST pass **Step 1 (Mechanical Linting)** and **Step 2 (Independent Subagent Prompt QA)** before delivery.

## Step 1: Run Deterministic Linter First

```bash
# Standalone or first-frame prompt
python3 scripts/lint_prompt.py --mode kling path/to/chapter-prompt.txt

# Start+End chained chapter prompt
python3 scripts/lint_prompt.py --mode kling --chained path/to/chapter-prompt.txt
```

Fix every reported `ERROR` before running subagent QA:
- Missing required block (`=== BLOCK 1: HEADER ===`, `=== BLOCK 2: CHARACTERS ===`, `=== BLOCK 3: FIXED RULES ===`, `=== BLOCK 4: SHOT BY SHOT ===`)
- Declared duration > 45s (or mismatch between header duration and final timestamp)
- Timeline gaps, overlaps, backwards intervals, or not starting at `0`
- Shot-density overflow (>25 warning, >30 hard error per 45s)
- Lazy reference shortcuts (`"same as above"`, `"same as before"`, `"as in previous prompt"`, `"TODO"`, `"[INSERT"`)
- Missing `no music` / `no BGM` or missing `no subtitles` / `no text` / `no UI` guardrails (unless `--allow-bgm` passed)
- Conflicting music cues inside shots while BGM is disabled
- Missing Start/End frame anchors when `--chained` is enabled

## Step 2: Independent Subagent Prompt QA (Blind Read + Defect Matrix)

Dispatch an isolated read-only reviewer (see [subagent-qa-gates.md](../../ai-film-director/references/subagent-qa-gates.md)) with the rubric, source storyboard, character drift-lock cards, and the exact copy-pasteable prompt.

### Blind Read Check
Without reading director notes, the reviewer confirms:
1. First 0.5s frame clarity and exact match to opening anchor (or T2V establishing frame).
2. The single beat where initiative/emotion shifts—and whether the prior beat visibly sets up why it works (*"Cover the result: can you tell why the next beat is physically possible?"*).
3. Final state left on screen (damage, positions, lighting, weapon ownership).

### Hard Reject Criteria

| Check | Reject If... |
| --- | --- |
| **Input Lock** | T2V mentions *"start image"* or `@Asset` tags; Start+End I2V fails to lock `0-0.5s` to Start Frame or fails to land cleanly on End Frame. |
| **Character Drift Risk** | Any character is omitted or summarized with *"same as above"*; missing explicit `NEVER` anti-drift constraints for helmets/faces/colors/weapons. |
| **Color & Sharpness Hygiene** | High-tint sky/aura scene lacks explicit natural skin & fire color protection; combat scene lacks sharpness/no-blur rules (unless intentionally off-model 2D). |
| **Combat Physics** | Short weapon strikes across wide gap; blows penetrate armor without resistance; light trails lack fighters at tips or clash close-ups; static background ignores hits. |
| **Audio & BGM** | Missing BGM-off constraint (when not opted in); stray musical drop words inside shots; dialogue altered, duplicated, or leaked from next chapter. |
| **Copy-Paste Cleanliness** | Contains meta notes, review chatter, unresolved placeholders, or contradictory instructions. |

Revise and re-submit until the exact final revision gets `PASS`. Never cite lint-pass alone as full artistic QA, and never claim video output succeeded before actual generation & dailies review.
