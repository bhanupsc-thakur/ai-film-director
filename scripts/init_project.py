#!/usr/bin/env python3
"""Scaffold a staged AI Film Director project workspace without overwriting existing records."""
from __future__ import annotations

import argparse
import csv
from datetime import datetime, timezone
import json
from pathlib import Path
import sys

STAGES: dict[str, tuple[str, ...]] = {
    "project": ("00_overview",),
    "script": ("01_script",),
    "boards": ("02_storyboards",),
    "assets": ("03_visual_dev", "04_characters", "05_scenes", "06_props"),
    "video": ("07_video_prompts",),
    "delivery": ("08_dailies", "09_master"),
}

ALL_FOLDERS = tuple(folder for names in STAGES.values() for folder in names)
LIGHT_STAGES = {"project", "script", "boards", "video"}

LEDGER_HEADERS = (
    "timestamp_utc",
    "chapter_id",
    "take_number",
    "model",
    "duration_s",
    "status",
    "cost_usd",
    "platform_credits",
    "hours",
    "bad_timecodes",
    "notes",
)


def build_bible_markdown(title: str, target_model: str, stages: set[str]) -> str:
    sections = [
        f"""# {title} — Production Bible

## Active Checkpoint
- **Target Video Model**: `{target_model}`
- **Current Stage**: `initialized`
- **Approved Lock Points**: _(none yet — lock Story & Chapter Plan before generating assets or video)_
- **Next Authorized Action**: _(awaiting user confirmation)_

## Global Visual & Audio Lock
- **Medium & Art Style**: _(e.g., crisp 2D cel animation, bold varied ink lines, hard-edged two-tone cel shading, 1080p Blu-ray sharpness)_
- **Aspect Ratio & Master FPS**: `16:9` | `24 fps` edit → single-pass `4K / 30 FPS / AIGC` upscale
- **BGM Default**: **OFF during video generation** (mix licensed/original score in DaVinci Resolve)
- **IP & Commercial Status**: _(Original Commercial IP / Non-Commercial Practice Study)_
"""
    ]
    if "script" in stages:
        sections.append(
            """
## Script & Chapter Plan
| Chapter ID | Title | Target (s) | Start State | Core Turn | End State | Status |
| --- | --- | --- | --- | --- | --- | --- |
"""
        )
    if stages & {"assets", "video", "delivery"}:
        sections.append(
            """
## Asset Bible & Drift Locks
Use canonical UIDs (`F01_...`, `C01A_...`, `VT01A_...`, `L01A_...`, `CR01_...`, `P01A_...`, `PV01_...`, `LN01_...`, `A01_...`). Keep Verbal Drift-Lock Cards inside `characters.json`.

| UID | Exact Asset Name | Tier (A/B/C) | Version | Status | Active Chapters / Shots |
| --- | --- | --- | --- | --- | --- |
"""
        )
    if stages & {"boards", "video", "delivery"}:
        sections.append(
            """
## QA Gate Log
| Gate | Target (Chapter / UID) | Revision | Linter Result | Subagent QA Verdict | Key Evidence / Notes |
| --- | --- | --- | --- | --- | --- |
"""
        )
    if stages & {"delivery", "video"}:
        sections.append(
            """
## Post-Production & Upscale Notes
- **NLE Timeline**: DaVinci Resolve (cut keepers incrementally; 1080p master export first)
- **Upscale Recipe**: ByteDance Upscale — `4K` / `Standard` / `30 FPS` / `AIGC` preset (never 60 FPS for anime)
- **Cost & Take Ledger**: `production-ledger.csv` (USD spend and platform credits tracked separately)
"""
        )
    return "".join(sections)


def build_chapters_manifest(title: str, target_model: str, chapter_count: int) -> dict[str, object]:
    now = datetime.now(timezone.utc).replace(microsecond=0).isoformat()
    max_cap = 45 if target_model == "kling" else 15
    chapters = []
    for idx in range(1, chapter_count + 1):
        ch_id = f"CH{idx:02d}"
        prev_end = f"KF{idx - 1:02d}_End" if idx > 1 else ""
        chapters.append(
            {
                "chapter_id": ch_id,
                "title": f"Chapter {idx}",
                "target_duration_s": max_cap,
                "target_model": target_model,
                "input_mode": "i2v_start_end" if target_model == "kling" else "reference_v8",
                "start_frame_ref": prev_end or f"KF{idx:02d}_Start",
                "end_frame_ref": f"KF{idx:02d}_End",
                "previous_chapter_end_state": "" if idx == 1 else f"Matches {prev_end}",
                "next_chapter_handoff_state": "",
                "lighting_timeline": [],
                "character_states": {},
                "previz_refs": [],
                "prop_counters": {},
                "status": "planned",
            }
        )
    return {
        "schema_version": "1.0.0",
        "project_title": title,
        "default_model": target_model,
        "created_at": now,
        "updated_at": now,
        "chapters": chapters,
    }


def build_characters_manifest(title: str) -> dict[str, object]:
    now = datetime.now(timezone.utc).replace(microsecond=0).isoformat()
    return {
        "schema_version": "1.0.0",
        "project_title": title,
        "updated_at": now,
        "characters": [],
    }


def init_project(
    root: Path,
    stages: list[str] | None = None,
    *,
    title: str | None = None,
    target_model: str = "kling",
    chapter_count: int = 3,
) -> list[str]:
    """Create requested project directories and canonical starter files without clobbering existing files."""
    if chapter_count < 1 or chapter_count > 50:
        raise ValueError("chapter_count must be between 1 and 50.")

    requested = set(stages or ["full"])
    unknown = requested - STAGES.keys() - {"full", "light"}
    if unknown:
        raise ValueError(f"Unsupported stage(s): {sorted(unknown)}")

    selected = set(STAGES) if "full" in requested else requested | {"project"}
    if "light" in selected:
        selected.remove("light")
        selected.update(LIGHT_STAGES)

    root = root.expanduser().resolve()
    project_title = title or root.name

    needed_folders = {folder for key in selected for folder in STAGES[key]}
    if "light" in requested:
        needed_folders.add("03_visual_dev")

    folder_paths = [root / name for name in ALL_FOLDERS if name in needed_folders]
    bible_path = root / "production-bible.md"
    chapters_path = root / "chapters.json"
    characters_path = root / "characters.json"
    ledger_path = root / "production-ledger.csv"

    canonical_files = [bible_path, chapters_path, characters_path, ledger_path]
    for path in folder_paths:
        if path.is_symlink() or (path.exists() and not path.is_dir()):
            raise FileExistsError(f"Path conflict (expected directory): {path}")
    for path in canonical_files:
        if path.is_symlink() or (path.exists() and not path.is_file()):
            raise FileExistsError(f"Path conflict (expected file): {path}")

    root.mkdir(parents=True, exist_ok=True)
    created: list[str] = []

    for folder in folder_paths:
        if not folder.exists():
            folder.mkdir(parents=True, exist_ok=True)
            created.append(folder.name + "/")

    if not bible_path.exists():
        bible_path.write_text(
            build_bible_markdown(project_title, target_model, selected), encoding="utf-8"
        )
        created.append(bible_path.name)

    if not chapters_path.exists():
        chapters_path.write_text(
            json.dumps(
                build_chapters_manifest(project_title, target_model, chapter_count),
                indent=2,
            )
            + "\n",
            encoding="utf-8",
        )
        created.append(chapters_path.name)

    if not characters_path.exists():
        characters_path.write_text(
            json.dumps(build_characters_manifest(project_title), indent=2) + "\n",
            encoding="utf-8",
        )
        created.append(characters_path.name)

    if not ledger_path.exists():
        with ledger_path.open("w", encoding="utf-8", newline="") as handle:
            writer = csv.writer(handle)
            writer.writerow(LEDGER_HEADERS)
        created.append(ledger_path.name)

    return created


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("project", type=Path, help="Target directory for the film project.")
    parser.add_argument("--title", help="Human-readable project title (defaults to folder name).")
    parser.add_argument(
        "--model",
        choices=("kling", "seedance"),
        default="kling",
        help="Default video generation model (default: kling).",
    )
    parser.add_argument(
        "--chapters",
        type=int,
        default=3,
        help="Initial number of chained chapter stubs in chapters.json (default: 3).",
    )
    parser.add_argument(
        "--stage",
        action="append",
        choices=[*STAGES, "light", "full"],
        help="Repeatable stage selector. Omit for 'full'. Never overwrites existing files.",
    )
    args = parser.parse_args(argv)
    try:
        created = init_project(
            args.project,
            args.stage,
            title=args.title,
            target_model=args.model,
            chapter_count=args.chapters,
        )
    except (OSError, ValueError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1

    if created:
        print(f"Initialized project at {args.project.expanduser().resolve()}:")
        for item in created:
            print(f"  + {item}")
    else:
        print(f"Project already initialized at {args.project.expanduser().resolve()} (no changes).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
