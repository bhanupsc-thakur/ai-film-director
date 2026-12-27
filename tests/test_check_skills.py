"""Unit tests for scripts/check_skills.py and plugin marketplace manifests."""
from __future__ import annotations

import json
from pathlib import Path
import sys
import unittest

REPO_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO_ROOT / "scripts"))

import check_skills  # noqa: E402


class TestCheckSkills(unittest.TestCase):
    def test_all_skills_pass_strict_compliance(self) -> None:
        total, errors, warnings = check_skills.run_checks(REPO_ROOT)
        self.assertEqual(total, 7)
        self.assertEqual(errors, [], msg=str(errors))
        self.assertEqual(warnings, [], msg=str(warnings))

    def test_plugin_manifests_valid_and_point_to_skills(self) -> None:
        manifest_paths = (
            REPO_ROOT / ".claude-plugin" / "marketplace.json",
            REPO_ROOT / ".claude-plugin" / "plugin.json",
            REPO_ROOT / ".agents" / "plugins" / "marketplace.json",
            REPO_ROOT / ".codex-plugin" / "plugin.json",
        )
        for path in manifest_paths:
            self.assertTrue(path.is_file(), msg=f"Missing {path}")
            data = json.loads(path.read_text(encoding="utf-8"))
            self.assertIn("name", data)

        for plugin_json in (
            REPO_ROOT / ".claude-plugin" / "plugin.json",
            REPO_ROOT / ".codex-plugin" / "plugin.json",
        ):
            data = json.loads(plugin_json.read_text(encoding="utf-8"))
            skills_dir = (REPO_ROOT / data["skills"]).resolve()
            self.assertTrue(skills_dir.is_dir(), msg=f"Invalid skills path in {plugin_json}")


if __name__ == "__main__":
    unittest.main()
