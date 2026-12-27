"""Unit tests for scripts/production_ledger.py."""
from __future__ import annotations

from pathlib import Path
import sys
import tempfile
import unittest

REPO_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO_ROOT / "scripts"))

import production_ledger  # noqa: E402


class TestProductionLedger(unittest.TestCase):
    def test_add_summary_and_separate_currency_accounting(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            ledger = Path(tmp) / "production-ledger.csv"
            production_ledger.append_entry(
                ledger,
                chapter_id="CH01",
                take_number=1,
                model="Kling 4.5 Preview",
                duration_s=45,
                status="reject",
                cost_usd=1.50,
                hours=0.25,
                bad_timecodes="0:04.5-0:06.0 helmet visor closed",
                notes="Added NEVER closed visor lock",
            )
            production_ledger.append_entry(
                ledger,
                chapter_id="CH01",
                take_number=2,
                model="Kling 4.5 Preview",
                duration_s=45,
                status="keep",
                cost_usd=1.50,
                hours=0.20,
                notes="Locked into DaVinci",
            )
            production_ledger.append_entry(
                ledger,
                chapter_id="MASTER",
                take_number=1,
                model="ByteDance Upscale 4K/30fps/AIGC",
                duration_s=263,
                status="keep",
                platform_credits=210.98,
                hours=0.50,
                notes="Final 4K pass",
            )

            summary = production_ledger.summarize_ledger(ledger)
            self.assertEqual(summary["total_takes"], 3)
            self.assertEqual(summary["keeps"], 2)
            self.assertEqual(summary["rejects"], 1)
            self.assertAlmostEqual(float(summary["total_cost_usd"]), 3.00)
            self.assertAlmostEqual(float(summary["total_platform_credits"]), 210.98)
            self.assertAlmostEqual(float(summary["total_hours"]), 0.95)
            self.assertEqual(summary["keep_rate_pct"], 66.7)

            bad = production_ledger.list_bad_timecodes(ledger, chapter_filter="CH01")
            self.assertEqual(len(bad), 1)
            self.assertIn("helmet visor closed", bad[0]["bad_timecodes"])


if __name__ == "__main__":
    unittest.main()
