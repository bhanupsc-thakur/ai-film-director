# Opt-In IP-Safe Descriptor Anonymization & Original-IP Guardrails

**Default state: OFF.** Never strip or rewrite character, ability, or world names unless the user explicitly enables this mode for a specified scope. Mentions of existing franchises, failed generations, or moderation errors do not auto-enable anonymization—ask or wait for explicit instruction.

## Why This Exists

1. **Prevent mid-production stalls.** AI models and video platforms often halt or refuse generation mid-pipeline when prompts directly name copyrighted characters or studio IPs.
2. **Protect commercial viability.** Fan animations are great technical practice, but cannot be monetized, sold to brands, or pitched to studios. Converting mechanics and choreography into original characters turns a practice workflow into ownable, commercial IP.

## Activation Tiers (Explicit User Opt-In Only)

| Trigger | Active Tier | Scope |
| --- | --- | --- |
| No explicit request | **OFF** | Keep all user-provided names verbatim. |
| "Don't use copyrighted character names in prompts" / "Enable Layer 1" | **Layer 1 (Character Descriptors)** | Replace target character names/epithets with stable visual-role handles + full appearance specs at the top of every prompt. Keep ability names, locations, and plot intact. |
| "Also replace ability/location/studio names" / "Enable Layer 2" | **Layer 2 (Full World & Style Abstraction)** | Layer 1 + convert named techniques into physical visual mechanics, named places into concrete architecture/lighting, and studio/franchise style references into pure craft terms (line weight, cel shading tiers, lens, palette). |
| "Turn this into an original commercial concept" | **Original-IP Redesign** | Route back to `film-screenwriter` and `film-art-assets` to author genuinely new silhouettes, palettes, world rules, and music briefs (never merely rename a copyrighted design). |

## Layer 1 Writing Rules (Characters)

1. Assign each character one unmistakable, consistent handle across the entire prompt (e.g., `the ash-cloaked courier`, `the silver-helmed warden`—never generic `Fighter A` / `Fighter B` or ambiguous `he`).
2. Re-write the full visual identity at the top of every standalone prompt (build, silhouette, hair, eyes, skin tone, outfit layers, color palette, fixed weapon/prop side, wear/injuries).
3. Keep internal asset UIDs (`C01A_...`) and project records untouched; keep the original-to-handle mapping strictly inside internal notes, never inside copy-pasteable video prompts.
4. Preserve all locked dialogue, timing, and action causality verbatim unless the user explicitly authorizes dialogue edits.

## Layer 2 Writing Rules (Abilities, Locations & Visual Style)

- **Abilities / Moves**: Describe the observable physical sequence (`hand gesture → eye flare → ground fracture → trajectory → impact reaction → sound`) rather than a trademarked move name.
- **Locations**: Replace proper nouns with spatial landmarks, materials, time-of-day lighting, and weather (`volcanic basalt pillars over black surf under a low pink-gold sunset`).
- **Visual Style**: Replace studio or anime titles with explicit animation/cinematography specs (`crisp 2D cel animation, bold varied-weight ink lines, hard-edged two-tone cel shading, 1080p Blu-ray sharpness, high-contrast hand-drawn sakuga key poses, dramatic rim lighting`).

## Pre-Delivery Self-Check (When Enabled)

1. Confirm the user explicitly enabled anonymization and verify exact scope (prompts only vs. storyboards/scripts).
2. Scan headers, character blocks, shot lines, speaker labels, audio descriptions, and negative rules for leaked proper names, franchise titles, or studio names.
3. Verify every standalone prompt remains unambiguous on who performs each action and who speaks each line.
4. Remind the user that descriptor replacement is a creative/drafting tool and does not confer legal rights over third-party IP; commercial projects must use original character designs and licensed/original music.
