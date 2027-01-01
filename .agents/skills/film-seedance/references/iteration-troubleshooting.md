# Seedance 2.6 Take-Iteration & Troubleshooting Guide

When a Seedance take misses a beat, bleeds previz clay, swaps characters during a grapple, or freezes an actor, **do NOT rewrite the whole prompt from scratch**. Diagnose the failure symptom below and apply the targeted minimal rewrite.

## Symptom → Root Cause → Exact Rewrite

| Observed Failure in Take | Root Cause | Minimal Surgical Fix |
| --- | --- | --- |
| **Two fighters swap faces, weapons, or clothes mid-grapple** | Ambiguous pronoun chains or visually similar silhouettes in close contact | Add a **One-Sentence Visual Identity Anchor** directly under `[REFERENCE ANCHORS]` (*"Short hair, bare-handed, being thrown = Voss; high ponytail, curved blade, hooking neck = Mira"*), lock fixed screen sides (`Mira left, Voss right`), and state `"Exactly two fighters"`. |
| **Previz clay/flat colors or mannequin limbs leak into render** | Attached `PV` video ref without an explicit anti-bleed fence | On the `PV` anchor line add `"follow motion trajectory and timing ONLY"`, map every color to its real actor/prop, and add `"Zero clay texture, zero flat previz block colors, zero mannequin joints"` to `[STYLE LOCK]` and `[NEGATIVE]`. |
| **Camera freezes onto the location plate's wide establishing angle** | Scene plate (`L01`) treated as opening frame instead of spatial guide | Tag the plate line `"Design reference only — camera angle, focal length, and framing are defined per shot below"`, and specify explicit lens + camera position in Shot 1 (`28mm low handheld at knee height`). |
| **Camera stops moving when an actor is directed to hold still** | `"Still"` / `"motionless"` merged into the same clause as camera direction | Split into **two separate sentences**: *"Mira holds her torso completely still, chest rising once on a shallow breath. Separately, the 35mm camera slowly orbits 20 degrees right."* |
| **Non-speaking or waiting characters freeze like wax statues** | No physical life specified while another actor moves or speaks | Add micro-idles to passive characters: shallow breathing, single blink, subtle weight shift, wind catching hair or coat hem. |
| **Rain, ash, fog, or dust disappears right after an internal cut** | Weather mentioned only in `[STYLE LOCK]` and forgotten per shot | Re-anchor the active atmosphere briefly in **every** `Shot N` block (*"wind-whipped ash continues drifting across the foreground"*). |
| **Crowd or spectators show identical cloned faces side by side** | Text-only crowd prompt or vague `"diverse crowd"` adjective | Attach 1–3 crowd variety boards (`CR01..CR03`) and add an explicit zero-count lock: `"identical spectators side by side: zero; empty seats: zero"`. |
| **Invisibility, cloaking, or energy FX looks smeared or opaque** | Abstract VFX jargon (*"50% transparency"*, *"semi-invisible"*) | Replace with concrete physical materials: *"clear blown glass refracting the dust behind it, faint specular rim along the shoulders"*. |
| **Scale looks wrong (giant hall looks small, tiny creature looks huge)** | Bare numeric measurements (`"24 meters"`, `"35 cm"`) ignored by diffusion priors | Replace or pair with plain visual comparisons: *"walls tall as an eight-story building; fighter looks like an ant from the upper rim; creature no taller than a boot"*. |
| **Close-quarters strikes turn into blurry mush or reset to idle** | Beats too long (`2s+`) for clinch choreography, or no hit consequence | Drop to **`0.4–0.6s` half-second beats**, forbid neutral resets, state an explicit **physical cost per landed hit** (chin snap, grit spray, grip break), or attach a 4s smooth mannequin previz (`PV`). |
| **Video loses punch because everything drags in slow motion** | Multiple `1/5x` or `1/8x` speed ramps stacked inside one clip | Keep **at most ONE slow-motion beat per clip** (e.g., the decisive disarm or blade-clearance instant) and snap back crisply to `1x` real speed on the next beat. |
| **Spoken dialogue unexpectedly shifts into Mandarin** | Dense prompt written in Chinese to stay under 15,000 chars without tagging speech language | Explicitly name the spoken language on every dialogue line (*"speaks in dry, low English: 'Three on one?'"*) and verify the attached `VT` / `A` voice ref matches that language. |
| **Prompt truncated or late shots ignored by Seedance** | Prompt exceeds Seedance 2.6's ~15,000-character ceiling | Run `scripts/lint_prompt.py --mode seedance`, trim redundant visual descriptions already locked by `VT`/`C`/`L` references (*"Show the look. Write the time."*), or split into two chained clips. |

## Escalation Rule (3-Take Stop)

If the exact same spatial failure (e.g., tangled limbs in a neck-throw or blade clipping through a cheek) survives **3 targeted prompt rewrites**:
1. Stop burning text-only iterations.
2. Upgrade the reference input: switch static still `C01` → **5s Video Character Tape (`VT01`)**, or add a **4s color-coded block/mannequin previz (`PV`)** for that exact move.
3. Log the rejected takes and failing timecodes in `production-ledger.csv` via `scripts/production_ledger.py` before retrying.
