"""Unit tests for scripts/lint_prompt.py and all bundled example prompts."""
from __future__ import annotations

from pathlib import Path
import sys
import unittest

REPO_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO_ROOT / "scripts"))

import lint_prompt  # noqa: E402


class TestLintPrompt(unittest.TestCase):
    def test_bundled_kling_examples_pass_cleanly(self) -> None:
        fight_text = (REPO_ROOT / "examples" / "kling-4block-anime-fight.txt").read_text(encoding="utf-8")
        fight_report = lint_prompt.lint_kling(fight_text, chained=True)
        self.assertTrue(fight_report.passed, msg=str(fight_report.issues))
        self.assertEqual(fight_report.issues, [], msg=str(fight_report.issues))
        self.assertEqual(fight_report.stats["timeline_end_s"], 18.0)

        dialogue_text = (REPO_ROOT / "examples" / "kling-4block-dialogue.txt").read_text(encoding="utf-8")
        dialogue_report = lint_prompt.lint_kling(dialogue_text, chained=False)
        self.assertTrue(dialogue_report.passed, msg=str(dialogue_report.issues))
        self.assertEqual(dialogue_report.issues, [], msg=str(dialogue_report.issues))
        self.assertEqual(dialogue_report.stats["timeline_end_s"], 10.0)

    def test_bundled_seedance_example_passes_with_exact_assets(self) -> None:
        seedance_text = (REPO_ROOT / "examples" / "seedance-v8-zone-b.txt").read_text(encoding="utf-8")
        report = lint_prompt.lint_seedance(
            seedance_text,
            expected_assets=["L01_Laundromat_Night", "C01A_Mira_GreyWorkShirt"],
        )
        self.assertTrue(report.passed, msg=str(report.issues))
        self.assertEqual(report.issues, [], msg=str(report.issues))
        self.assertEqual(report.stats["timeline_end_s"], 8.0)

    def test_catches_63_cut_overflow_and_timeline_gap_and_bgm_conflict(self) -> None:
        shots = []
        t = 0.0
        for i in range(45):
            # Intentionally create a gap at shot 10 and >32 shots in 45s
            start = t + (0.5 if i == 10 else 0.0)
            end = start + 1.0
            shots.append(f"{start:g}-{end:g}s Beat {i+1}. Action happens.")
            t = end
        shots.append("44.5-45.5s Final beat. Music explodes dramatically.")

        broken = (
            "=== BLOCK 1: HEADER ===\n"
            "A 45-second fight scene. Sound effects only; no music, no subtitles.\n"
            "=== BLOCK 2: CHARACTERS ===\n"
            "Same as above. Short text.\n"
            "=== BLOCK 3: FIXED RULES ===\n"
            "Sharp 1080p frames. Left and right fixed.\n"
            "=== BLOCK 4: SHOT BY SHOT ===\n"
            + "\n".join(shots)
        )
        report = lint_prompt.lint_kling(broken)
        codes = {i.code for i in report.issues}
        self.assertFalse(report.passed)
        self.assertIn("TIMELINE_GAP", codes)
        self.assertIn("CUT_DENSITY_OVERFLOW", codes)
        self.assertIn("LAZY_SHORTCUT", codes)
        self.assertIn("THIN_CHARACTER_BLOCK", codes)
        self.assertIn("BGM_CONFLICT", codes)
        self.assertIn("DURATION_OVER_LIMIT", codes)

    def test_seedance_catches_misspelled_and_missing_assets(self) -> None:
        bad_seedance = """[STYLE LOCK]
8s, 16:9 cinema.

[REFERENCE ANCHORS]
<<@L01_WrongName>> — Scene plate.

CLIP Test | 8s | 1 Shot
Shot 1
[0-8s] Quiet room.

[SOUND DESIGN]
Room tone only. No background music.

[NEGATIVE]
No music, no subtitles.
"""
        report = lint_prompt.lint_seedance(
            bad_seedance, expected_assets=["L01_Laundromat_Night", "C01A_Mira_GreyWorkShirt"]
        )
        codes = {i.code for i in report.issues}
        self.assertFalse(report.passed)
        self.assertIn("UNAPPROVED_ASSET", codes)
        self.assertIn("MISSING_ASSET", codes)

    def test_bundled_fountain_example_passes_cleanly(self) -> None:
        fountain_text = (REPO_ROOT / "examples" / "ash-courier-ch4.fountain").read_text(encoding="utf-8")
        report = lint_prompt.lint_fountain(fountain_text)
        self.assertTrue(report.passed, msg=str(report.issues))
        self.assertEqual(report.issues, [], msg=str(report.issues))
        self.assertEqual(report.stats["scene_headings"], 1)
        self.assertEqual(report.stats["chapter_headers"], 1)

    def test_fountain_catches_camera_leaks_interiority_and_parentheticals(self) -> None:
        bad_script = """EXT. ALLEY - NIGHT

We see KAEL standing in the rain. He realizes he made a terrible mistake.
Camera pans slowly across his face.

KAEL
(angrily masking his panic)
I told you never to come back.
"""
        report = lint_prompt.lint_fountain(bad_script)
        codes = {i.code for i in report.issues}
        self.assertFalse(report.passed)
        self.assertIn("SPEC_CAMERA_LEAK", codes)
        self.assertIn("UNFILMABLE_INTERIORITY", codes)
        self.assertIn("PARENTHETICAL_CRUTCH", codes)


if __name__ == "__main__":
    unittest.main()
