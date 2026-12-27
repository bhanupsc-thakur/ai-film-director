#!/usr/bin/env python3
"""Validate all agent skills against agentskills.io, Claude Code, and Codex structural rules.

Usage:
    python3 scripts/check_skills.py            # fail on errors only
    python3 scripts/check_skills.py --strict   # also fail on warnings

Checks per .agents/skills/<dir>/SKILL.md:
  - YAML frontmatter present with `name` and `description`
  - `name` matches directory name (kebab-case)
  - `description` <= 1024 code points (agentskills.io / Codex hard limit; soft warn > 950)
  - `description` contains a "Use when" trigger clause
  - `SKILL.md` <= 40 KB (keeps skill prompts focused; details live in references/)
  - `agents/openai.yaml` present and non-empty
  - `references/*.md` present
  - Every relative markdown link across root docs, SKILL.md, and references/*.md resolves on disk
"""
from __future__ import annotations

import argparse
from pathlib import Path
import re
import sys

REPO_ROOT = Path(__file__).resolve().parents[1]
SKILLS_ROOT = REPO_ROOT / ".agents" / "skills"
DESC_HARD_LIMIT = 1024
DESC_SOFT_LIMIT = 950
SKILL_BYTES_SOFT_LIMIT = 40_000

LINK_RE = re.compile(r"\]\(([^)#\s]+)(?:#[^)]*)?\)")
FM_RE = re.compile(r"^---\n(.*?)\n---\n", re.DOTALL)


def _strip_quotes(raw: str) -> str:
    raw = raw.strip()
    if len(raw) >= 2 and raw[0] == raw[-1] and raw[0] in ("'", '"'):
        return raw[1:-1]
    return raw


def check_links(md_path: Path, repo_root: Path, errors: list[str]) -> None:
    text = md_path.read_text(encoding="utf-8")
    rel_md = md_path.relative_to(repo_root).as_posix()
    for target in LINK_RE.findall(text):
        if re.match(r"^[a-zA-Z][a-zA-Z0-9+.-]*:", target):
            continue
        resolved = (md_path.parent / target).resolve()
        if not resolved.exists():
            errors.append(f"{rel_md}: dead relative link -> {target}")


def run_checks(repo_root: Path = REPO_ROOT) -> tuple[int, list[str], list[str]]:
    errors: list[str] = []
    warnings: list[str] = []
    skills_root = repo_root / ".agents" / "skills"

    skill_mds = sorted(skills_root.glob("*/SKILL.md"))
    if not skill_mds:
        errors.append(f"No skills found under {skills_root}")
        return 0, errors, warnings

    for skill_md in skill_mds:
        skill_dir = skill_md.parent
        dirname = skill_dir.name
        rel_skill = skill_md.relative_to(repo_root).as_posix()
        text = skill_md.read_text(encoding="utf-8")

        if len(text.encode("utf-8")) > SKILL_BYTES_SOFT_LIMIT:
            warnings.append(
                f"{dirname}: SKILL.md is {len(text.encode('utf-8'))} bytes (soft limit {SKILL_BYTES_SOFT_LIMIT})"
            )

        fm_match = FM_RE.match(text)
        if not fm_match:
            errors.append(f"{rel_skill}: missing YAML frontmatter")
            continue

        fm = fm_match.group(1)
        name_match = re.search(r"^name:\s*(.+)$", fm, re.MULTILINE)
        desc_match = re.search(r"^description:\s*(.+)$", fm, re.MULTILINE)
        if not name_match:
            errors.append(f"{rel_skill}: frontmatter missing 'name'")
        if not desc_match:
            errors.append(f"{rel_skill}: frontmatter missing 'description'")
        if name_match and desc_match:
            name = _strip_quotes(name_match.group(1))
            desc = _strip_quotes(desc_match.group(1))
            if name != dirname:
                errors.append(f"{rel_skill}: name '{name}' != directory '{dirname}'")
            if len(desc) > DESC_HARD_LIMIT:
                errors.append(f"{dirname}: description is {len(desc)} chars (hard limit {DESC_HARD_LIMIT})")
            elif len(desc) > DESC_SOFT_LIMIT:
                warnings.append(f"{dirname}: description is {len(desc)} chars (soft limit {DESC_SOFT_LIMIT})")
            if "Use when" not in desc:
                warnings.append(f"{dirname}: description missing 'Use when' trigger clause")

        openai_yaml = skill_dir / "agents" / "openai.yaml"
        if not openai_yaml.is_file() or not openai_yaml.read_text(encoding="utf-8").strip():
            errors.append(f"{dirname}: missing or empty agents/openai.yaml")

        refs = sorted((skill_dir / "references").glob("*.md"))
        if not refs:
            errors.append(f"{dirname}: missing references/*.md")

        check_links(skill_md, repo_root, errors)
        for ref in refs:
            check_links(ref, repo_root, errors)

    for root_md in (
        "README.md",
        "AGENTS.md",
        "CLAUDE.md",
        "GEMINI.md",
        "SKILL.md",
        "THIRD_PARTY_NOTICES.md",
        "llms.txt",
        ".github/copilot-instructions.md",
    ):
        candidate = repo_root / root_md
        if candidate.is_file():
            check_links(candidate, repo_root, errors)

    return len(skill_mds), errors, warnings


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--strict", action="store_true", help="Treat warnings as failures.")
    args = parser.parse_args(argv)

    total, errors, warnings = run_checks()
    for w in warnings:
        print(f"WARN  {w}")
    for e in errors:
        print(f"ERROR {e}")
    print(f"\n{total} skills checked: {len(errors)} errors, {len(warnings)} warnings")
    return 1 if errors or (args.strict and warnings) else 0


if __name__ == "__main__":
    sys.exit(main())
