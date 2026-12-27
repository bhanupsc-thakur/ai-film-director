# Seedance V8 A/B Production Card Example — Night Shift

## Zone A — Director Production Metadata (Do NOT Paste Into Generator)

- **Script / Scene / Clip**: Script Rev 2 | Scene 03 | Clip `C01` | `8s` | `16:9`
- **Visual Lock**: Grounded nocturnal live-action cinema; cool streetlamp sheen on wet glass door at frame right contrasted against soft neutral overhead fluorescent tubes inside the laundromat.
- **Start Frame Anchor**: Text preset — Mira standing behind the laminate folding counter holding two corners of a white cotton towel.

### Reference Asset Loading Matrix

| UID | Exact Asset Name | Version & Status | Role & Scope | Active Shots |
| --- | --- | --- | --- | --- |
| `L01` | `L01_Laundromat_Night` | v02 selected | Scene geometry, glass door right, row of steel washers left, night palette | All (`S03-01`, `S03-02`) |
| `C01A` | `C01A_Mira_GreyWorkShirt` | v01 selected | Multi-view identity & uniform (round face, ear-length dark hair, pale grey short-sleeve work shirt) | All (`S03-01`, `S03-02`) |

### Shot Mapping

| Master Shot ID → Local Clip | Timecode | Action, Pose & Focus | Camera & Audio |
| --- | --- | --- | --- |
| `S03-01` → Shot 1 | `0-4s` | Mira folds towel right-to-left; freezes mid-fold on knock 1 (2.0s); lifts eyes right on knock 2 (3.0s) | 35mm locked medium from outside counter; steady washer hum + two crisp glass knocks |
| `S03-02` → Shot 2 | `4-8s` | Holds gaze right one breath, lowers eyes back to counter, shoulders ease down on exhale | 85mm locked profile close-up from washer end; washer hum continues solo |

- **End Frame Handoff**: Mira looking downward at counter in profile; hands off-frame resting on half-folded towel. Next clip (`C02`) reveals visitor silhouette outside glass door (NOT generated in `C01`).
- **A → B Verification**: Both shots and both selected assets (`L01_Laundromat_Night`, `C01A_Mira_GreyWorkShirt`) match 1-to-1 in Zone B with zero leaked UIDs or spoilers.

---

## Zone B — Clean Standalone Execution Prompt (Copy-Paste Ready)

See standalone lintable file: [seedance-v8-zone-b.txt](seedance-v8-zone-b.txt)
