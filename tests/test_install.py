"""Unit tests for scripts/install.py."""
from __future__ import annotations

from pathlib import Path
import sys
import tempfile
import unittest

REPO_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO_ROOT / "scripts"))

import install  # noqa: E402


class TestInstall(unittest.TestCase):
    def test_validate_source_passes_for_repo(self) -> None:
        install.validate_source()
        self.assertEqual(len(install.SKILL_NAMES), 7)

    def test_fresh_install_check_and_idempotency(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            dest = Path(tmp) / "skills"
            res = install.install_skills(dest)
            self.assertEqual(res["status"], "installed")
            self.assertEqual(res["verified"], 7)
            self.assertIsNone(res["backup"])

            check = install.install_skills(dest, check_only=True)
            self.assertEqual(check["status"], "ok")
            self.assertEqual(check["verified"], 7)

            repeat = install.install_skills(dest)
            self.assertEqual(repeat["status"], "up_to_date")

    def test_refuses_overwrite_without_update_and_backs_up_with_update(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            dest = Path(tmp) / "skills"
            install.install_skills(dest)
            target_file = dest / "film-kling" / "SKILL.md"
            target_file.write_text("custom local edit\n", encoding="utf-8")

            with self.assertRaises(ValueError):
                install.install_skills(dest, check_only=True)

            with self.assertRaises(ValueError):
                install.install_skills(dest, update=False)

            updated = install.install_skills(dest, update=True)
            self.assertEqual(updated["status"], "installed")
            self.assertIsNotNone(updated["backup"])
            backup_file = Path(str(updated["backup"])) / "film-kling" / "SKILL.md"
            self.assertEqual(backup_file.read_text(encoding="utf-8"), "custom local edit\n")
            self.assertEqual(install.install_skills(dest, check_only=True)["status"], "ok")

    def test_subset_install_and_overlap_rejection(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            dest = Path(tmp) / "subset"
            res = install.install_skills(dest, names=("film-kling", "film-post-review"))
            self.assertEqual(res["verified"], 2)
            self.assertTrue((dest / "film-kling" / "SKILL.md").is_file())
            self.assertFalse((dest / "film-seedance").exists())

        with self.assertRaises(ValueError):
            install.install_skills(install.SOURCE_DIR / "nested")

    def test_all_provider_target_presets_resolve(self) -> None:
        expected = {"claude", "claude-project", "agents", "gemini", "gemini-project", "cursor", "project"}
        self.assertEqual(set(install.TARGET_PRESETS.keys()), expected)
        for key in expected:
            resolved = install.resolve_destination(key, None)
            self.assertTrue(resolved.name == "skills")


if __name__ == "__main__":
    unittest.main()
