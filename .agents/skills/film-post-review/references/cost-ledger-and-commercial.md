# Production Cost Ledger & Commercial Original-IP Readiness

Real productions track real economics. DeRonin's 4:23 benchmark required **122 generation takes, \$150 USD in generation credits, 25 hours of work, and 210.98 separate upscale credits**. Keep your own numbers transparent—and never mistake the first lucky 30-minute sprint for the cost of a whole finished film.

## 1. Tracking Takes, Keep Rate & Spend (`scripts/production_ledger.py`)

Use the bundled zero-dependency CLI to log every take and upscale pass cleanly inside `production-ledger.csv`:

```bash
# Log a rejected take with exact bad timecodes
python3 scripts/production_ledger.py add \
  --ledger ./my-film/production-ledger.csv \
  --chapter CH02 --take 1 --model "Kling 4.5 Preview" \
  --duration-s 45 --status reject --cost-usd 1.80 --hours 0.25 \
  --bad-timecodes "0:04.5-0:06.0 helmet closed; 0:18.0-0:20.0 arm stretched" \
  --notes "Reinforced Block 2 open-helmet lock and body-to-body rule"

# Log a winning take
python3 scripts/production_ledger.py add \
  --ledger ./my-film/production-ledger.csv \
  --chapter CH02 --take 2 --model "Kling 4.5 Preview" \
  --duration-s 45 --status keep --cost-usd 1.80 --hours 0.20 \
  --notes "Clean clash, sunset returns at 41.5s, exact end frame"

# Log final 4K upscale pass (tracked in platform credits SEPARATELY from USD!)
python3 scripts/production_ledger.py add \
  --ledger ./my-film/production-ledger.csv \
  --chapter MASTER --take 1 --model "ByteDance Upscale 4K/30fps/AIGC" \
  --duration-s 263 --status keep --platform-credits 210.98 --hours 0.5 \
  --notes "Single-pass 1080p -> 4K Standard 30 FPS AIGC"

# Print production summary (attempts, keep rate %, total hours, USD vs. credits)
python3 scripts/production_ledger.py summary --ledger ./my-film/production-ledger.csv
```

### Accounting Discipline
- **Never mix currencies/units**: Keep USD spend (`cost_usd`) and platform credit units (`platform_credits`, e.g., upscale credits) in separate columns so unit economics stay accurate.
- **Count attempts, not just final cuts**: Keep-rate (`keeps / total_takes`) shows which prompt templates and character sheets actually save money.

## 2. Commercial & Original-IP Readiness Boundary

Fan animations are outstanding technical sandboxes to master the pipeline—but **you cannot monetize someone else's copyrighted characters or official anime OSTs**. Before monetizing, pitching a studio, or taking paid client work, run this clearance audit:

| Asset / Layer | Fan Practice Project (Non-Commercial Only) | Commercial / Monetizable Project (Required) |
| --- | --- | --- |
| **Characters & World** | Existing IP for personal study; clearly labeled non-commercial fan animation with owner credits | 100% original character designs, original silhouettes/lore, or written license from IP holder |
| **Music & Score** | Reference/fan tracks only (cannot monetize) | Original composition, royalty-free commercial license, or properly cleared stems |
| **Voice & SFX** | Personal test voices/SFX | Commercially cleared voice talent/synthesized voices & licensed SFX libraries |
| **Workflow & Templates** | Fully transferable! | Transfer the **process** (story → drift locks → 4-block prompts → timecoded review → DaVinci → 4K/30fps upscale), NEVER the copyrighted assets |

### Proven Commercial Deliverable Categories
1. **Original Finished Media**: Original anime shorts/series (YouTube/TikTok/Instagram where you own 100% of IP), music videos for artists/labels, 15–30s stylized brand commercials, indie game trailers and cutscenes.
2. **Pre-Production Services**: High-clarity animated storyboards and previz reels helping studios validate scenes before committing traditional animation budgets.
3. **Knowledge & Tooling**: Original prompt packs, production playbooks, team workshops, and platform creator contests (following each contest's IP/disclosure rules).
