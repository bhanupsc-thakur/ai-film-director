"""Unit tests for scripts/init_project.py."""
from __future__ import annotations

import json
from pathlib import Path
import sys
import tempfile
import unittest

REPO_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO_ROOT / "scripts"))

import init_project  # noqa: E402


class TestInitProject(unittest.TestCase):
    def test_full_init_creates_folders_and_chained_chapters(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            proj = Path(tmp) / "ash-courier"
            created = init_project.init_project(proj, title="Ash Courier", target_model="kling", chapter_count=4)
            self.assertIn("production-bible.md", created)
            self.assertIn("chapters.json", created)
            self.assertIn("characters.json", created)
            self.assertIn("production-ledger.csv", created)
            self.assertTrue((proj / "09_master").is_dir())

            manifest = json.loads((proj / "chapters.json").read_text(encoding="utf-8"))
            self.assertEqual(len(manifest["chapters"]), 4)
            self.assertEqual(manifest["chapters"][0]["end_frame_ref"], "KF01_End")
            self.assertEqual(manifest["chapters"][1]["start_frame_ref"], "KF01_End")
            self.assertEqual(manifest["chapters"][3]["target_duration_s"], 45)

            # Non-destructive re-run
            bible = proj / "production-bible.md"
            bible.write_text("# Custom Lock\n", encoding="utf-8")
            again = init_project.init_project(proj, title="Ash Courier")
            self.assertEqual(again, [])
            self.assertEqual(bible.read_text(encoding="utf-8"), "# Custom Lock\n")

    def test_light_stage_init(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            proj = Path(tmp) / "light-film"
            init_project.init_project(proj, stages=["light"], target_model="seedance", chapter_count=2)
            self.assertTrue((proj / "01_script").is_dir())
            self.assertTrue((proj / "03_visual_dev").is_dir())
            self.assertTrue((proj / "07_video_prompts").is_dir())
            self.assertFalse((proj / "08_dailies").exists())


if __name__ == "__main__":
    unittest.main()
