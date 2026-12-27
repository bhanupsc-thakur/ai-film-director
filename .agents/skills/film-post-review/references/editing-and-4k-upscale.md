# Editing, Sound Mixing & Single-Pass 4K Upscaling

Finishing an edit is only half of delivery—how you assemble, mix audio, export, and upscale determines whether your final film looks theatrical or visibly AI-warped.

## 1. DaVinci Resolve Incremental Assembly Workflow

1. **Cut as keepers land.** Don't pile up 100 unreviewed MP4s. Import winning takes immediately into bins organized by chapter (`CH01`–`CH08`).
2. **Trim seam fat.** Cut cleanly on action peaks, breath drops, or impact frames—even if a 9s take has 0.3s of settle drift at the start or end, trim it to the tightest kinetic cut.
3. **Sync and mix audio separately from video generation:**
   - **Track A1 (Dialogue / Vocal)**: clean voice takes, normalized and EQ-matched across chapters.
   - **Track A2 (Diegetic SFX)**: keep clean Kling-generated impacts/clangs/wind; duck or sweeten muddy hits with clean foley layers.
   - **Track A3 (Score / Music)**: lay continuous original or properly licensed music across chapter seams so rhythm carries seamlessly across every 45s boundary (this is why BGM stays OFF during video generation!).
   - **Silence as an instrument**: cut score cleanly to high ringing or near-silence right after the climactic blow so the finale lands emotionally.
4. **Export ONE locked 1080p master first**:
   - Export the complete edited timeline at **1080p** (native frame rate, e.g., **24 fps** or **30 fps** matching your edit; high-bitrate ProRes or high-bitrate H.264/H.265 master).
   - Watch the entire 1080p cut start-to-finish to verify pacing, audio levels, and continuity BEFORE spending upscale credits.

## 2. Single-Pass 4K Upscale Recipe (ByteDance Upscale)

**Always upscale the final locked 1080p master in ONE unified pass** rather than upscaling raw individual clips before editing (saves credits, prevents mismatched sharpness across cuts, and handles films up to **10 minutes** in one job):

- **Pipeline Entry**: Video Editor → Upscale (e.g., Higgsfield → Video → Edit Video → Upscale)
- **Model**: **ByteDance Upscale**
- **Model Version**: **Standard**
- **Target Resolution**: **4K**
- **Target Frame Rate**: **30 FPS**
- **Preset**: **AIGC** (specifically tuned for AI-generated video artifacts and line work)

### Critical Guardrail: NEVER Interpolate Anime to 60 FPS
- Hand-drawn anime is animated at **12–24 unique drawings per second** (on 2s and on 1s).
- Forcing optical-flow / AI frame interpolation to **60 FPS** fabricates mushy in-between frames that destroy crisp impact holds, smear timing, hit-stops, and anime weight ("soap-opera warping").
- Stick to **24 FPS or 30 FPS** (30 FPS Standard AIGC for ByteDance Upscale) and verify high-speed clashes after upscaling to ensure line art and impact frames stayed sharp.

## 3. Final Master QA Checklist

- [ ] No unintended text, watermarks, subtitles, or UI remnants anywhere in the 4K master.
- [ ] Chapter seams flow smoothly without jarring luminance/saturation jumps.
- [ ] Audio mix stays balanced (dialogue audible over SFX and score; zero clipping at 0 dBFS).
- [ ] Motion integrity verified on fastest action beats and impact frames post-upscale.
- [ ] Final master, 1080p intermediate, DaVinci project file, and `production-ledger.csv` archived in `09_master/`.
