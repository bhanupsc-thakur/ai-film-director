"""Unit tests for scripts/export_bundle.py."""
from __future__ import annotations

from pathlib import Path
import sys
import tempfile
import unittest

REPO_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO_ROOT / "scripts"))

import export_bundle  # noqa: E402


class TestExportBundle(unittest.TestCase):
    def test_writer_preset_includes_orchestrator_and_screenwriter_refs(self) -> None:
        content, stats = export_bundle.build_bundle(export_bundle.PRESETS["writer"], include_refs=True)
        self.assertGreaterEqual(int(stats["files_included"]), 10)
        self.assertIn("SOURCE: .agents/skills/film-screenwriter/SKILL.md", content)
        self.assertIn("SOURCE: .agents/skills/film-screenwriter/references/story-structure-and-truby.md", content)
        self.assertNotIn("\nname: film-screenwriter\n", content)

    def test_no_refs_produces_compact_core_pack(self) -> None:
        full_content, full_stats = export_bundle.build_bundle(export_bundle.PRESETS["full"], include_refs=True)
        core_content, core_stats = export_bundle.build_bundle(export_bundle.PRESETS["full"], include_refs=False)
        self.assertEqual(core_stats["files_included"], 7)
        self.assertLess(int(core_stats["chars"]), int(full_stats["chars"]))
        self.assertIn("# Film Kling", core_content)
        self.assertIn("SOURCE: .agents/skills/film-post-review/references/editing-and-4k-upscale.md", full_content)

    def test_cli_writes_output_file(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            out_path = Path(tmp) / "kling-bundle.md"
            rc = export_bundle.main(["--preset", "kling", "--out", str(out_path)])
            self.assertEqual(rc, 0)
            self.assertTrue(out_path.is_file())
            text = out_path.read_text(encoding="utf-8")
            self.assertIn("SOURCE: .agents/skills/film-kling/references/four-block-skeleton.md", text)

    def test_include_moves_opt_in_does_not_bloat_default_bundle(self) -> None:
        base_content, base_stats = export_bundle.build_bundle(export_bundle.PRESETS["director"], include_refs=True)
        moves_content, moves_stats = export_bundle.build_bundle(
            export_bundle.PRESETS["director"], include_refs=True, include_moves=True
        )
        self.assertNotIn("SOURCE: data/fight-moves.json", base_content)
        self.assertIn("SOURCE: data/fight-moves.json", moves_content)
        self.assertIn("Windmill Neck-Lock Throw", moves_content)
        self.assertEqual(int(moves_stats["files_included"]), int(base_stats["files_included"]) + 1)


if __name__ == "__main__":
    unittest.main()
