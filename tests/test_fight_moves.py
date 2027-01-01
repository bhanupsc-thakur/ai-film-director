"""Unit tests for data/fight-moves.json and scripts/fight_moves.py."""
from __future__ import annotations

import io
import json
from pathlib import Path
import sys
import unittest
from unittest.mock import patch

REPO_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO_ROOT / "scripts"))

import fight_moves  # noqa: E402


class TestFightMoves(unittest.TestCase):
    def test_catalog_integrity_and_schema(self) -> None:
        catalog = fight_moves.load_catalog()
        styles = catalog["styles"]
        moves = catalog["moves"]
        self.assertIsInstance(styles, dict)
        self.assertGreaterEqual(len(styles), 12)
        self.assertGreaterEqual(len(moves), 120)

        seen_ids: set[str] = set()
        required_keys = {"id", "name", "style", "range", "role", "beat_s", "camera_angle", "visual_cue", "physical_cost"}
        for m in moves:
            self.assertTrue(required_keys.issubset(m.keys()), msg=f"Missing keys in {m}")
            self.assertNotIn(m["id"], seen_ids, msg=f"Duplicate move id {m['id']}")
            seen_ids.add(str(m["id"]))
            self.assertIn(m["style"], styles)
            self.assertIn(m["range"], fight_moves.VALID_RANGES)
            self.assertIn(m["role"], fight_moves.VALID_ROLES)
            self.assertGreater(float(m["beat_s"]), 0.0)
            self.assertLessEqual(float(m["beat_s"]), 2.5)

    def test_filter_moves_by_style_range_role_and_search(self) -> None:
        moves = fight_moves.load_catalog()["moves"]
        clinch_daggers = fight_moves.filter_moves(moves, styles=["dagger-cqc"], ranges=["clinch"])
        self.assertGreaterEqual(len(clinch_daggers), 4)
        self.assertTrue(all(m["style"] == "dagger-cqc" and m["range"] == "clinch" for m in clinch_daggers))

        elbows = fight_moves.filter_moves(moves, styles=["muay-thai"], search="elbow")
        self.assertGreaterEqual(len(elbows), 3)

    def test_build_exchange_enforces_unique_moves_and_finisher_cadence(self) -> None:
        moves = fight_moves.load_catalog()["moves"]
        ex = fight_moves.build_exchange(moves, beats=4, styles=["muay-thai", "judo-wrestling"], seed=42)
        seq = ex["sequence"]
        self.assertEqual(len(seq), 4)
        ids = [item["move"]["id"] for item in seq]
        self.assertEqual(len(set(ids)), 4)
        self.assertEqual(seq[0]["start_s"], 0.0)
        for i in range(1, len(seq)):
            self.assertAlmostEqual(seq[i]["start_s"], seq[i - 1]["end_s"], places=2)
        self.assertAlmostEqual(ex["total_duration_s"], seq[-1]["end_s"], places=2)
        self.assertIn("TA", seq[-1]["cadence"])
        self.assertEqual(seq[-1]["move"]["role"], "finisher")

    def test_cli_json_and_markdown_modes(self) -> None:
        buf = io.StringIO()
        with patch("sys.stdout", buf):
            rc = fight_moves.main(["--exchange", "4", "--styles", "dagger-cqc,judo-wrestling", "--seed", "7", "--json"])
        self.assertEqual(rc, 0)
        payload = json.loads(buf.getvalue())
        self.assertEqual(payload["beats"], 4)
        self.assertEqual(len(payload["sequence"]), 4)

        md_buf = io.StringIO()
        with patch("sys.stdout", md_buf):
            rc2 = fight_moves.main(["--style", "anime-aerial-sakuga", "--limit", "3", "--markdown"])
        self.assertEqual(rc2, 0)
        self.assertIn("| ID | Move |", md_buf.getvalue())


if __name__ == "__main__":
    unittest.main()
