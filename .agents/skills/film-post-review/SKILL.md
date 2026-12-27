---
name: film-post-review
description: "Dailies Reviewer, Editor & Post-Production Specialist running surgical timecode-only audits ('list only the bad timecodes'), targeted re-roll fixes, DaVinci Resolve assembly, single-pass ByteDance 4K/30fps/AIGC upscaling, cost ledger tracking, and commercial IP checks. Use when reviewing generated takes, diagnosing bad timecodes, editing/upscaling a film, or tracking takes and spend."
---

# Film Post-Review — Dailies, Editing, 4K Upscale & Ledger

One generation attempt is NOT one finished shot. Real AI filmmaking wins in the **generate → timecoded audit → targeted fix → cut keepers → master upscale** loop. Stop guessing with vague re-prompts like *"make it more hype"*—pinpoint the exact failing second, fix one verifiable cause, and lock keepers into your edit timeline as they land.

## 1. Reference Routing

| Task | Required Reference |
| --- | --- |
| Auditing generated video takes/frames, listing ONLY bad timecodes, diagnosing root cause, writing surgical re-roll edits | [references/timecoded-dailies-review.md](references/timecoded-dailies-review.md) |
| Cutting keepers in DaVinci Resolve, separate music/SFX mixing, 1080p master export, single-pass 4K / 30 FPS / AIGC upscaling | [references/editing-and-4k-upscale.md](references/editing-and-4k-upscale.md) |
| Tracking takes, keep rate, USD spend vs. platform credits, hours (`production_ledger.py`), and Original-IP commercial readiness | [references/cost-ledger-and-commercial.md](references/cost-ledger-and-commercial.md) |

## 2. Core Post-Production Workflow

1. **Timecode-Only Dailies Audit**: When reviewing a generated clip or frame strip, **list ONLY the bad timecodes** (`MM:SS.s–MM:SS.s`), classify the defect (`identity drift`, `axis flip`, `distance/contact`, `color bleed`, `blur/morph`, `audio sync`, `end-frame miss`), and preserve every passing second intact.
2. **One Surgical Fix Per Re-Roll**: Keep confirmed characters, locked shots, and passing timestamps untouched. Change only the failing beat's physical constraint (or strengthen the character Verbal Drift-Lock Card if identity broke across multiple takes).
3. **Cut Keepers Immediately Into DaVinci Resolve**: Never wait until all 120+ takes finish before assembling. Drop winning takes (or winning sub-ranges from partial takes) into the timeline as they land, extract the actual final frame of Chapter N if needed to seed Chapter N+1, and build the complete edit at **1080p**.
4. **Mix Music & Master Audio Separately**: Keep video generations BGM-free, then layer licensed/original score, impact sweetening, and cross-clip audio bridges in DaVinci Resolve.
5. **Single-Pass 4K / 30 FPS / AIGC Upscale**: Export the finished, locked cut at 1080p FIRST, then upscale the entire finished film in ONE pass (max 10 min) at **4K / Standard / 30 FPS / AIGC preset**. **Never interpolate anime to 60 FPS**—it warps 12–24fps hand-drawn motion.
6. **Log Every Take Honestly**: Track attempts, keep rate, hours, USD spend, and upscale credits separately with `python3 scripts/production_ledger.py`. Never conflate USD generation spend with platform upscale credits.
7. **Verify Commercial & IP Boundaries Before Monetizing**: Separate non-commercial fan studies from commercial originals; verify original characters, world, and cleared/original music before client delivery or monetization.
