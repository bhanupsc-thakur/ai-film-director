# Project State, Asset UIDs & Chapter Handoff

Keep every department working from one canonical source of truth. For one-off prompts in chat, keep a brief inline handoff—do not scaffold disk folders unless the user asks to create or track a project.

## 1. Scaffolding a Project

Run the zero-dependency scaffolding script from the repository root:

```bash
# Full production workspace (folders 00-09 + bible + manifests + ledger)
python3 scripts/init_project.py ./my-short-film --stage full

# Light text-only workspace (scripts, boards, visual plans, video prompts, ledger)
python3 scripts/init_project.py ./my-short-film --stage light

# Incremental staged creation (repeatable, never overwrites existing records)
python3 scripts/init_project.py ./my-short-film --stage script --stage boards
```

### Canonical Directory Layout

| Stage Flag | Directories Created | Contents |
| --- | --- | --- |
| `project` (always included) | `00_overview/`, `production-bible.md`, `chapters.json`, `characters.json`, `production-ledger.csv` | Brief, visual lock, chapter chain manifest, character lock cards, cost/take ledger |
| `script` | `01_script/` | Premise, arcs, worldbuilding, beat sheets, drafts, approved script checkpoints |
| `boards` | `02_storyboards/` | Director read, floorplans, shot lists, internal Shot Review logs |
| `assets` | `03_visual_dev/`, `04_characters/`, `05_scenes/`, `06_props/` | Style guides, multi-panel character sheets, scene plates, prop states, Start/End chapter keyframes |
| `video` | `07_video_prompts/` | Model-specific prompts (`kling/`, `seedance/`), lint logs, Prompt QA logs |
| `delivery` | `08_dailies/`, `09_master/` | Raw takes, timecoded audit notes, DaVinci timeline exports (1080p), 4K upscaled masters |

## 2. Canonical Asset Naming & UID System

Every visual and audio asset gets **one permanent, exact name** used identically across asset plans, image prompt titles, file naming, character lock cards, and `@AssetName` references. Never silently abbreviate or alter characters.

| Asset Type | Prefix | Naming Convention | Examples |
| --- | --- | --- | --- |
| Face Model (dev only) | `F` + char num | `F<NN>_<Name>_FaceFront` | `F01_Kael_FaceFront` |
| Character Sheet (outfit/damage state) | `C` + char num + state letter | `C<NN><A/B/C/D>_<Name>_<State>` | `C01A_Kael_Clean`, `C01B_Kael_Scuffed`, `C01C_Kael_Bloodied` |
| Video Character Tape (5s split-screen ref) | `VT` + char num + state letter | `VT<NN><A/B/C>_<Name>_<State>` | `VT01A_Kael_Clean_5s`, `VT01C_Kael_Wounded_5s` |
| Scene / Location Plate | `L` + num (+ time/state letter) | `L<NN><opt>_<Location>_<Lighting>` | `L01A_ArenaPit_Noon`, `L01B_ArenaPit_AshDusk` |
| Crowd Variety Board | `CR` + num | `CR<NN>_<Group>_<Count>` | `CR01_Spectators_BoardA` |
| Prop / Weapon | `P` + num (+ state letter) | `P<NN><opt>_<Prop>_<State>` | `P01A_CurvedBlade_Clean`, `P01B_CurvedBlade_Chipped` |
| Motion Previz Clip (3D block / mannequin) | `PV` + ch/shot + move | `PV<CH>_<Move>_<Dur>` | `PV04_ClinchThrow_4s`, `PV02_BladeDodge_4s` |
| Optical Lens Reference Clip | `LN` + num | `LN<NN>_<LensProfile>` | `LN01_AnamorphicBW_3s` |
| Creature / Mech / Vehicle | `B` / `V` + num | `B<NN>_<Name>`, `V<NN>_<Name>` | `B01_IronHound`, `V01_RailSkiff` |
| FX Look / Keyframe | `FX` / `KF` + num | `FX<NN>_<Effect>`, `KF<CH>_<Start/End>` | `FX01_CyanArcLightning`, `KF03_Start`, `KF03_End` |
| Voice / Audio Anchor | `A` + num | `A<NN>_<Speaker>_<Tone>` | `A01_Kael_CalmLow` |

### Selection & Precedence Rules

1. **Separate Development from Selection.** Track each asset's status explicitly: `text-only` → `planned` → `candidate` → `selected` → `retired`. Downloading a file or passing visual QA never automatically marks it `selected`; selection belongs to the user.
2. **Same Character = Same Number.** `F01`, `C01A`..`C01D`, and `VT01A`..`VT01D` always belong to character 01. Letters (`A`, `B`, `C`, `D`) track progressive outfits or accumulated battle damage across chapters; revisions of the same state track versions (`v1`, `v2`) separately rather than changing UIDs.
3. **Character Tape vs. Sheet vs. Face Model Precedence.**
   - When the target video model supports video references (e.g., Seedance 2.6) and a clean **5-second Video Character Tape (`VT01A_...`)** exists for the active damage stage, prefer the tape (locks body, face, gait, and voice in one slot) and do not attach a conflicting still face model.
   - Otherwise, default to the selected full **Character Sheet (`C01A_...`)** + optional voice anchor (`A01_...`).
   - **Face Models (`F01_...`) stay in Art Dev** unless the user explicitly opts in.
4. **Pre-Generation Asset Sync Check.** Before generating video for any chapter, verify every `C`/`VT`/`L`/`P`/`PV`/`LN`/`A` asset referenced in the chapter prompt exists in the project manifest as `selected` and matches the current damage/prop stage.

## 3. Chapter Chaining Manifest (`chapters.json`)

For continuous multi-minute films split into <=45s chapters:

- Every chapter records: `chapter_id`, `title`, `target_duration_s`, `target_model`, `input_mode` (`t2v`, `i2v_first`, `i2v_start_end`, `reference_v8`), `start_frame_ref`, `end_frame_ref`, `previous_chapter_end_state`, `next_chapter_handoff_state`, `lighting_timeline`, optional `character_states` (mapping character UID → active damage state `C01C`/`VT01C`), optional `prop_counters` (tracking ammo, magazines, disarms, or blade state across cuts), and `status` (`planned`, `keyframes_locked`, `storyboard_passed`, `prompt_linted`, `prompt_qa_passed`, `generating`, `cut_locked`).
- **Chain Invariant**: For consecutive chapters without an intentional scene cut, `Chapter[N+1].start_frame_ref` MUST equal `Chapter[N].end_frame_ref` (or the actual extracted final frame of Chapter N's winning take).
- **Real Take Overrides Planned End Frame**: Once Chapter N's winning take is chosen in dailies review, record its actual final frame state (pose, weapon hand, damage stage, remaining ammo, lighting, debris) so Chapter N+1 starts from reality rather than an outdated storyboard guess.

## 4. Resuming Across Sessions

1. Read `production-bible.md` and `chapters.json` first—only pull in specific draft files needed for the active chapter.
2. Verify the exact stopping point: `"continue"` resumes only the authorized active stage and never crosses a screenwriter confirmation gate or triggers paid generation.
3. Keep parallel target versions (e.g., Kling 4.5 prompt vs. Seedance V8 prompt for the same approved storyboard) in separate rows/files with independent lint and QA results.
4. When a local revision hits one shot or timecode, update only the affected range and verify the two boundary transitions (previous cut → edited beat → next cut).
