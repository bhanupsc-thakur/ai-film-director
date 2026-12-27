# Independent Subagent QA Gates

Quality in AI filmmaking fails silently when the same reasoning pass that wrote a storyboard or prompt signs off on it. This crew uses **four mandatory independent review gates** (executed via isolated subagents when subagent tooling is available; clearly flagged as self-checked if unavailable).

## The Four QA Gates

| Gate | Trigger | Reviewer Focus | Pass Requirement |
| --- | --- | --- | --- |
| **1. First-Shot Gate** | First newly designed or substantially revised shot of a chapter | First-frame clarity, eye entry point, Start-Frame match (if I2V), causal trigger, exit hook | Explicit PASS before expanding remaining shots |
| **2. Full-Board Gate** | Complete newly designed or substantially revised chapter storyboard | Script/dialogue coverage, mute visual clarity, cut-by-cut continuity, 180° axis, pacing density (~15–22 shots/45s), sound sync | Explicit PASS across all assigned review lenses before compiling video prompts |
| **3. Risky-Asset Gate** | Multi-panel sheets with drift risk, conflicting states/props, cross-shot face/outfit inconsistencies, or user-requested audit | Identity consistency across panels, lighting neutrality, fixed side/handedness, no prompt leakage (grid borders/text in video) | Explicit PASS per asset UID |
| **4. Prompt QA Gate** | Every newly authored or materially revised full video prompt (Kling or Seedance), including direct transcriptions of approved boards | Blind-read comprehension, `lint_prompt.py` zero-error check, causal action-before-result, full character re-spec, BGM-off/no-UI compliance, Start/End lock | `lint_prompt.py` PASS + Explicit subagent PASS before delivery |

## Dispatch Protocol (For the Lead Agent)

1. **Keep reviewers isolated and read-only.** Give the reviewer: the exact review rubric path, target model & format, locked user requirements, source script/storyboard, chapter metadata, and the full draft text. Reviewers must NOT call the orchestrator, spawn further subagents, edit files, browse external sites, or submit generation jobs.
2. **Require a Blind Read first.** Instruct the reviewer to read ONLY the draft storyboard or video prompt first—hiding director explanations and plot reveals—and state: (a) what the viewer notices first, (b) which exact beat shifts expectation or delivers the turn, and (c) what state remains at the end. Only then compare against the source script/requirements.
3. **Zero majority-vote overrides.** If ANY review lens returns `REJECT`, fix the cited defect, bump the draft revision, and re-submit the full revised draft + diff summary until every lens returns `PASS` on the same revision.
4. **Never skip mechanical linting.** Before dispatching Gate 4 (Prompt QA), run:
   ```bash
   python3 scripts/lint_prompt.py --mode kling path/to/prompt.txt
   ```
   Fix all hard lint errors before spending subagent review tokens.
5. **Keep deliverables clean.** Deliver the final approved draft cleanly to the user. Only show full gate logs when the user asks for an audit or review report.
6. **Single-agent / web-chat fallback (Claude Projects, Gemini Gems, Custom GPTs, raw APIs).** If the active LLM runtime cannot spawn isolated subagents or run shell scripts, perform a dedicated second-pass **Blind Read** directly against the defect rubric (and check the lint rules manually), fix every finding before finalizing, and label the output *"Self-checked (independent subagent QA & CLI linting unavailable in current runtime)"*—never claim independent QA ran when it did not.

## Standard Reviewer Output Format

Every reviewer returns one of two verdicts:

- **PASS**: `Gate <1-4> | Rev <N> | Scope <Chapter/Shots/UIDs> | PASS — Evidence: <concrete visual/audio evidence verifying core beat and continuity>.` (Optional taste suggestions listed separately as non-blocking.)
- **REJECT**: `Gate <1-4> | Rev <N> | Scope <Chapter/Shots/UIDs> | REJECT` followed by itemized defects:
  - **Location**: exact Shot ID, timecode range, or Asset UID
  - **Evidence in draft**: exact quote or omission
  - **Viewer/model failure mode**: what the viewer misses or how the video model will hallucinate/drift
  - **Minimal fix**: smallest surgical change that preserves user-locked elements
