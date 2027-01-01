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

    def test_bundled_seedance_previz_clinch_example_passes_cleanly(self) -> None:
        text = (REPO_ROOT / "examples" / "seedance-v8-previz-clinch.txt").read_text(encoding="utf-8")
        report = lint_prompt.lint_seedance(
            text,
            expected_assets=[
                "L01A_RedPit_Midday",
                "VT01B_Sera_Scuffed_5s",
                "VT02A_Voss_Armored_5s",
                "PV04_ClinchThrow_4s",
            ],
        )
        self.assertTrue(report.passed, msg=str(report.issues))
        self.assertEqual(report.issues, [], msg=str(report.issues))
        self.assertEqual(report.stats["timeline_end_s"], 6.0)

    def test_seedance_catches_previz_without_anti_bleed_and_multi_slow_mo_and_char_limit(self) -> None:
        filler = "Detailed dust particles drift across red arena stones. " * 290
        bad_previz = f"""[STYLE LOCK]
6s, 21:9 action. {filler}

[REFERENCE ANCHORS]
<<@PV04_ClinchThrow_4s>> — Smooth red and green mannequin previz clip.

CLIP Test | 6s | 2 Shots
Shot 1
[0-3s] 1/5x slow motion jab lands hard.
Shot 2
[3-6s] 1/8x slow motion counter elbow connects.

[SOUND DESIGN]
Impacts only. No background music.

[NEGATIVE]
No music, no subtitles.
"""
        report = lint_prompt.lint_seedance(bad_previz, expected_assets=["PV04_ClinchThrow_4s"])
        codes = {i.code for i in report.issues}
        self.assertFalse(report.passed)
        self.assertIn("SEEDANCE_CHAR_OVER_LIMIT", codes)
        self.assertIn("MISSING_PREVIZ_ANTI_BLEED", codes)
        self.assertIn("MULTIPLE_SLOW_MOTION", codes)

    def test_seedance_warns_cjk_dialogue_without_spoken_language(self) -> None:
        cjk_prompt = """[STYLE LOCK]
8秒，21:9宽银幕，写实动作电影质感，正午硬光，红沙扬尘持续飘浮。

[REFERENCE ANCHORS]
《@VT01A_Sera_5s》 — 角色视频参考，固定脸型身材与声线，忽略灰底。

CLIP Arena Line | 8s | 1 Shot
Shot 1
[0-8s] 35mm中近景缓慢推进，红沙在镜头前飘动。塞拉低声说："Three on one?" 随后微微抬头。

[SOUND DESIGN]
风声与沙粒摩擦声，禁止生成背景音乐。

[NEGATIVE]
无配乐，无字幕，禁止灰底背景。
"""
        report = lint_prompt.lint_seedance(cjk_prompt, expected_assets=["VT01A_Sera_5s"])
        codes = {i.code for i in report.issues}
        self.assertTrue(report.passed)
        self.assertIn("CJK_DIALOGUE_LANGUAGE_UNSPECIFIED", codes)

        fixed = cjk_prompt.replace('塞拉低声说："Three on one?"', '塞拉用英语低声说："Three on one?"')
        fixed_report = lint_prompt.lint_seedance(fixed, expected_assets=["VT01A_Sera_5s"])
        self.assertEqual(fixed_report.issues, [], msg=str(fixed_report.issues))


if __name__ == "__main__":
    unittest.main()
