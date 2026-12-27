#!/usr/bin/env python3
"""Install, update, or verify the 7 AI Film Director skills locally without network access."""
from __future__ import annotations

import argparse
from pathlib import Path
import shutil
import sys
import tempfile

SOURCE_DIR = Path(__file__).resolve().parents[1] / ".agents" / "skills"

SKILL_NAMES = (
    "ai-film-director",
    "film-screenwriter",
    "film-director",
    "film-art-assets",
    "film-kling",
    "film-seedance",
    "film-post-review",
)

TARGET_PRESETS = {
    "claude": Path.home() / ".claude" / "skills",
    "claude-project": Path.cwd() / ".claude" / "skills",
    "agents": Path.home() / ".agents" / "skills",
    "gemini": Path.home() / ".gemini" / "skills",
    "gemini-project": Path.cwd() / ".gemini" / "skills",
    "cursor": Path.home() / ".cursor" / "skills",
    "project": Path.cwd() / ".agents" / "skills",
}


def validate_source(names: tuple[str, ...] = SKILL_NAMES, source_dir: Path = SOURCE_DIR) -> None:
    """Ensure every selected skill directory in the repository is complete and symlink-free."""
    for name in names:
        root = source_dir / name
        if not root.is_dir():
            raise ValueError(f"Missing skill directory in source repo: {root}")
        if root.is_symlink() or any(p.is_symlink() for p in root.rglob("*")):
            raise ValueError(f"Source directory contains symlinks (refusing to install): {root}")
        skill_md = root / "SKILL.md"
        if not skill_md.is_file():
            raise ValueError(f"Missing SKILL.md in module: {root}")
        lines = skill_md.read_text(encoding="utf-8").splitlines()
        if f"name: {name}" not in lines:
            raise ValueError(f"SKILL.md frontmatter missing 'name: {name}' in {skill_md}")
        if not (root / "agents" / "openai.yaml").is_file():
            raise ValueError(f"Missing agents/openai.yaml in module: {root}")
        refs_dir = root / "references"
        if not refs_dir.is_dir() or not any(refs_dir.glob("*.md")):
            raise ValueError(f"Missing references/*.md in module: {root}")


def dirs_match(src: Path, dst: Path) -> bool:
    """Return True if dst matches src file-for-file with identical byte contents and no extra files."""
    if dst.is_symlink() or not dst.is_dir():
        return False
    src_items = {p.name: p for p in src.iterdir()}
    dst_items = {p.name: p for p in dst.iterdir()}
    if src_items.keys() != dst_items.keys():
        return False
    for name, src_item in src_items.items():
        dst_item = dst_items[name]
        if dst_item.is_symlink():
            return False
        if src_item.is_dir():
            if not dirs_match(src_item, dst_item):
                return False
        else:
            if not dst_item.is_file() or src_item.read_bytes() != dst_item.read_bytes():
                return False
    return True


def install_skills(
    dest: Path,
    names: tuple[str, ...] = SKILL_NAMES,
    *,
    update: bool = False,
    check_only: bool = False,
    source_dir: Path = SOURCE_DIR,
) -> dict[str, object]:
    """Install, update, or verify skills at dest with atomic staging and rollback."""
    dest = dest.expanduser().resolve()
    source_resolved = source_dir.resolve()
    validate_source(names, source_resolved)

    changed = [n for n in names if not dirs_match(source_resolved / n, dest / n)]
    if check_only:
        if changed:
            raise ValueError("Missing or modified skills: " + ", ".join(changed))
        return {
            "status": "ok",
            "verified": len(names),
            "total": len(names),
            "dest": str(dest),
            "installed": [],
            "backup": None,
        }

    if not changed:
        return {
            "status": "up_to_date",
            "verified": len(names),
            "total": len(names),
            "dest": str(dest),
            "installed": [],
            "backup": None,
        }

    if (
        dest == source_resolved
        or source_resolved in dest.parents
        or any(dest / n == source_resolved or dest / n in source_resolved.parents for n in names)
    ):
        raise ValueError("Destination overlaps the source repository; pick a separate directory.")

    if any((dest / n).is_symlink() for n in changed):
        raise ValueError("One or more destination skill paths are symlinks; inspect them first.")

    existing = [n for n in changed if (dest / n).exists()]
    if existing and not update:
        raise ValueError(
            "Destination already has differing version(s): "
            + ", ".join(existing)
            + ". Re-run with --update to back them up before replacing."
        )

    dest.mkdir(parents=True, exist_ok=True)
    backup_dir: Path | None = None
    with tempfile.TemporaryDirectory(prefix=".ai-film-stage-", dir=dest.parent) as tmp:
        stage = Path(tmp)
        for name in changed:
            shutil.copytree(source_resolved / name, stage / name)
        if existing:
            backup_dir = Path(tempfile.mkdtemp(prefix="ai-film-director-backup-", dir=dest.parent))
        moved: list[str] = []
        added: list[str] = []
        try:
            for name in changed:
                if name in existing and backup_dir is not None:
                    (dest / name).rename(backup_dir / name)
                    moved.append(name)
                (stage / name).rename(dest / name)
                added.append(name)
            if not all(dirs_match(source_resolved / n, dest / n) for n in names):
                raise ValueError("Post-install verification failed.")
        except BaseException:
            for name in reversed(added):
                if (dest / name).exists():
                    (dest / name).rename(stage / name)
            for name in reversed(moved):
                if backup_dir is not None and (backup_dir / name).exists():
                    (backup_dir / name).rename(dest / name)
            raise

    return {
        "status": "installed",
        "verified": len(names),
        "total": len(names),
        "dest": str(dest),
        "installed": changed,
        "backup": str(backup_dir) if backup_dir else None,
    }


def resolve_destination(target: str | None, dest: Path | None) -> Path:
    if target and dest:
        raise ValueError("Pass either --target or --dest, not both.")
    if dest:
        return dest
    if target:
        return TARGET_PRESETS[target]
    raise ValueError(
        "Specify --target <claude|claude-project|agents|gemini|gemini-project|cursor|project> or --dest <path>."
    )


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Install, upgrade, or verify the 7 AI Film Director agent skills."
    )
    parser.add_argument(
        "--target",
        choices=sorted(TARGET_PRESETS),
        help=(
            "Preset skill directory: claude (~/.claude/skills), claude-project (./.claude/skills), "
            "agents (~/.agents/skills), gemini (~/.gemini/skills), gemini-project (./.gemini/skills), "
            "cursor (~/.cursor/skills), or project (./.agents/skills)."
        ),
    )
    parser.add_argument("--dest", type=Path, help="Custom parent directory for the skill folders.")
    parser.add_argument(
        "--skills",
        nargs="+",
        choices=SKILL_NAMES,
        help="Optional subset of skills to install/check (defaults to all 7).",
    )
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--check", action="store_true", help="Read-only verification without writing.")
    mode.add_argument(
        "--update",
        action="store_true",
        help="Back up differing installed modules before replacing them.",
    )
    args = parser.parse_args(argv)

    selected = tuple(args.skills) if args.skills else SKILL_NAMES
    try:
        dest = resolve_destination(args.target, args.dest)
        result = install_skills(dest, selected, update=args.update, check_only=args.check)
    except (OSError, ValueError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1

    if result["backup"]:
        print(f"Backup saved to: {result['backup']}")
    print(f"Verified {result['verified']}/{result['total']} skills at: {result['dest']}")
    print(", ".join(selected))
    return 0


if __name__ == "__main__":
    sys.exit(main())
