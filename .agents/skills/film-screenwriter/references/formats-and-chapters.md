# Formats & Continuous Chapter Splitting (The Sketch-First Method)

## 1. Format Scaling Matrix

| Stage | Concept / Action Ultrashort (15s–3m) | Narrative Short (3–10m) | Feature (90m) | Multi-Episode Series |
| --- | --- | --- | --- | --- |
| **Premise** | Single visual hook + twist or escalation | Core dramatic turn | Dramatic action + thematic argument | Season premise + episode engine |
| **Characters** | Clear functional silhouettes + contrast | Want / Need / Arc | Ghost + Lie + Flaw + full ensemble | Season arc budget across episodes |
| **Structure** | 1–4 continuous chapters (wave rhythm: stillness → charge → release → stillness) | 4-part arc split into <=45s chapters | Sequence method (8 sequences) + subplot weave | Dual-layer (episode arc + season arc + cliffhangers) |
| **Writing Mode** | Complete script after premise sign-off | Scene-by-scene or chapter-by-chapter | Sequence-by-sequence with checkpoints | Season outline → episode-by-episode |

## 2. Continuous Chapter Splitting (For Multi-Minute AI Films)

AI video models enforce strict single-generation duration caps (e.g., **45 seconds for Kling 4.5 Preview**; shorter caps on other providers). Never design a 4-minute film as one monolithic prompt or as disconnected random clips.

### The Sketch-First Chapter Rule
1. **Write the entire conflict, escalation, and ending BEFORE generating any shots.**
2. **Split into chapters at natural dramatic or physical pivots** (e.g., 8 chapters of 9s–45s each for a 4-minute anime battle). A chapter limit of 45s is a *ceiling*, not a quota—a decisive finishing blow can be 9 seconds while a high-speed clash is 45 seconds.
3. **Chain Start & End States mathematically:**
   - Every chapter entry defines: `Chapter ID`, `Title`, `Duration (<= cap)`, `Start Frame State`, `Core Dramatic / Tactical Turn`, `Lighting / Environment Shift`, and `End Frame State`.
   - **Invariant**: `Chapter N+1 Start Frame State` MUST match `Chapter N End Frame State` (exact character positions, injuries, weapon hand, lighting, weather/smoke, and camera side) unless an intentional scene cut or time jump is declared.
4. **Sketch Continuity First, Polish Second:**
   - Stage A (Rough Continuity): lock Start/End keyframes across all chapters and verify the whole film flows without visual jumps.
   - Stage B (Execution Upgrade): only after continuity holds across all chapters, upgrade camera energy, choreography density, VFX layers, and frame quality.

### Chapter Split Table Template

| Chapter | Target Runtime | Start State (Exact Frame Anchor) | Core Turn / Escalation | Lighting / Env Delta | End State (Next Chapter Anchor) |
| --- | --- | --- | --- | --- | --- |
| CH01 | 30s | Hero on basalt ridge right; Warden left; pink sunset | Opening clash tests defenses; Hero's blade chips | Sunset clear → dust kicks up | Both locked mid-ridge, Hero sliding back |
| CH02 | 45s | Exact CH01 End Frame | High-speed pillar pursuit & clash; smoke swallows sun at 4.5s | Pink sunset → violet dusk (4.5s) → sunset returns (41.5s) | Close grapple, Hero grinning low with blade drawn |
| CH03 | 9s | Exact CH02 End Frame | Short-blade body-to-body finishing cut | Low sunset rim light, dust settling | Warden standing bound with glowing slash; Hero arm raised right |
