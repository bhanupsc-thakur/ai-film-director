# Formats, Genre Anatomy, Series Engines, Fountain & <=45s Chapters

## 1. Format Scaling Matrix (Accordion Rule)

| Stage | Concept / Action Short (15s–3m) | Narrative Short (3–10m) | Feature (90–115m) | Multi-Episode Series |
| --- | --- | --- | --- | --- |
| **Premise** | Single ironic visual hook + escalation | Core dramatic turn + Story Nucleus | Full 3-layer Premise Stack + Third Rail | **Series Engine** (Process Question + Franchise) |
| **Structure** | Truby 7 Key Steps or *Kishōtenketsu* (1–4 chapters) | 3-Act / *Kishōtenketsu* split into <=45s chapters | 3-Act + Truby 22 middle-act audit + Subplots | Teaser + Act Outs + A/B/C weave + Season Tentpoles |
| **Characters** | 2–3 razor-sharp contrasting silhouettes | Want / Misbelief / Arc (<=5 characters) | Full 3D cast + Four-Corner Opposition | Sustainable conflict web (nobody politely agrees) |
| **Deliverable** | `.fountain` script + <=45s Chapter Table | `.fountain` script + <=45s Chapter Table | Step Outline → Treatment → `.fountain` (95–115 pp) | Series Bible → Pilot `.fountain` → Episode Outlines |

---

## 2. Continuous <=45s Chapter Splitting (Sketch-First AI Production)

AI video models enforce hard per-generation clip caps (e.g., **45 seconds for Kling 4.5 Preview**; shorter caps on other providers). Never draft a 4-minute film as one monolithic block or disconnected clips:

1. **Lock the complete conflict, climax, and ending BEFORE generating characters or video.**
2. **Split at natural tactical or dramatic pivots** (e.g., 8 chapters of 9s–45s for a 4-minute battle). Treat 45s as a *ceiling*, never a padding quota—a decisive finishing blow can be 9s while a high-speed pursuit runs 45s.
3. **Chain Start & End States explicitly:**
   - Every chapter specifies `Chapter ID | Target Duration (<=45s) | Start Frame State | Core Turn | Lighting/Env Delta | End Frame State`.
   - **Continuity Invariant**: `Chapter N+1 Start State` MUST equal `Chapter N End State` (positions, damage, weapon hand, lighting, weather) unless an intentional scene cut is declared.
4. **Sketch continuity first, polish second**: lock Start/End keyframes across all chapters first, then upgrade camera energy, choreography, and VFX.

---

## 3. Genre Anatomy Quick-Matrix (Truby's 3 Rules of Play)

1. **Hit every obligatory beat** of your primary genre (tropes are sprinkles; genre beats are the cake).
2. **Mix 2–3 cross-family genres** for freshness (e.g., Action + Crime + Sci-Fi; Horror + Coming-of-Age).
3. **Transcend the primary genre** by twisting beat execution (not deleting beats) and embedding its underlying philosophy into theme.

| Primary Genre | Core Question / Philosophy | Hero Weakness | Opponent | Plot Shape & Hard Rule |
| --- | --- | --- | --- | --- |
| **Action** | *Fight or flee?* Doing well under lethal stakes | Lone-wolf pride; cannot trust community | **Nemesis** (2nd-best fighter targeting hero's flaw) | Linear, fastest. **Hard Rule**: avoid repetitive brawls via Four-Corner Opposition + one mid-story **improvisation** where the plan breaks + final 1v1 won by wits, not just muscle. |
| **Horror** | *What is human vs. inhuman?* Face past ghosts | Enslaved mind, buried guilt/fear | **Monster** (the hero's dark double) | Linear pressure cooker. **Hard Rule**: Ghost links directly to monster; each survival step costs more; pressure rises without letting hero dominate Act 1. |
| **Sci-Fi** | *How do we build a better society?* | Unevolved sense of what makes us human | **System / Authorities** | Branching toward vortex climax. **Hard Rule**: build world in 3 layers (`Universe Rules → Society/Culture → Tech`), never tech-first. |
| **Detective / Thriller** | *Find truth & assign guilt despite danger* | Limited blind spot (+ vulnerability in Thriller) | Hidden culprit inside suspect web | Spiral / Chinese boxes. **Hard Rule**: every reveal re-contextualizes prior clues cleanly without cheating. |
| **Fantasy / Myth** | *Discover inner magic / destiny* | Repressed / unawakened self | Authoritarian system or successive strangers | Meander/branching. **Hard Rule**: define character value oppositions *before* drawing maps; keep magic rules bounded so tension stays high. |
| **Drama / Coming-of-Age** | *Create your true self* | Bad faith, family wound, self-deception | Family / community love-hate bond | Storyteller / rising moral crucible. **Hard Rule**: climax demands a concrete moral choice (forgive, break free, or pay the price). |

---

## 4. Series Engine & Multi-Episode Bible (When Building a Series)

A series is NOT a 10-hour movie—movies close one irreversible arc; series build a repeatable **Story Engine** generating endless fresh episodes:

- **Franchise Formula (Rabkin)**: `Concept + Conflict + Debatable Theme Proposition + Story Pattern` (never a one-word theme—write an unresolvable tension, e.g., *"How much evil can a good person commit while fighting evil before becoming it?"*).
- **Process Question (Not One-Off Mystery)**: frame the pilot around `"How will X keep doing Y inside a world that Z?"` rather than a mystery that dies once answered.
- **Proof-of-Legs Test (Pick ONE by Format)**:
  - *Ongoing / Renewable Series*: **100-Episode / 6-Episode Test**—if you cannot pitch 5–6 distinct follow-up episodes after the pilot, the character conflict web is broken (not the concept).
  - *Limited Series / Closed Multi-Part Arc*: **Engine Depressurization Test**—calculate the exact episode where the material plot engine runs out of pressure; that episode IS your finale.
- **Ledger-Style Episodes (Hybrid Episodic + Serial)**: each episode resolves its immediate A-story conflict while posting a concrete **debt** payable in a later named episode (`Ep 2 secret deal → Ep 6 whistleblower collects`). Aim for 6–10 ledger entries per season.
- **Story Landmines**: plant one unspoken character contradiction in the pilot's subtext per lead, scheduled to detonate in a specific later episode.
- **Act Outs**: every act break poses a sharp new question (`A` or `B` story closes acts—never close an act on a minor `C` runner).

---

## 5. Screenplay Output Contract: Fountain (`.fountain`)

Deliver finished scripts by default in **Fountain plain text (`.fountain`)**—version-controllable, zero lock-in, directly exportable to industry PDF or Final Draft (`.fdx`) via `afterwriting`, Beat, Highland, or Fade In.

### Core Fountain Rules
- **Title Page** (top key-value block, blank line before scene 1): `Title:`, `Credit:`, `Author:`, `Draft date:`
- **Scene Headings**: `INT.`, `EXT.`, `INT./EXT.` in ALL CAPS (`EXT. VOLCANIC HEADLAND - SUNSET`). Force non-English headings with leading `.` (e.g., `.EXT. BASALT RIDGE - DUSK`).
- **Action Lines**: present tense, active transitive verbs, concrete nouns, 1–4 lines per paragraph ("no walls of text"). Capitalize newly introduced characters (with age) and critical off-screen SFX. **Zero `we see`, `we hear`, camera lenses, or unfilmable thoughts.**
- **Dialogue**: `CHARACTER` in ALL CAPS (force non-Latin names with `@Name`) + optional `(V.O.)` / `(O.S.)` / `(CONT'D)`, rare <=3-word blocking parenthetical only when required, followed immediately by spoken lines. Dual dialogue uses `^` on the second speaker.
- **Chapter Markers for AI Production**: use Fountain section headers (`# CHAPTER 4: THE SHORT BLADE [18s]`) and synopsis lines (`= Start Frame: ... | End Frame: ...`) so the script stays 100% valid Fountain while mapping cleanly into `chapters.json` and `film-kling` / `film-seedance`!
- **Automated Check**: lint every finished `.fountain` script with:
  ```bash
  python3 scripts/lint_prompt.py --mode fountain path/to/script.fountain
  ```
