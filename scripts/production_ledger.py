#!/usr/bin/env python3
"""Track AI film generation takes, keep rates, bad timecodes, hours, USD spend, and platform credits separately."""
from __future__ import annotations

import argparse
from collections import defaultdict
import csv
from datetime import datetime, timezone
import json
from pathlib import Path
import sys

HEADERS = (
    "timestamp_utc",
    "chapter_id",
    "take_number",
    "model",
    "duration_s",
    "status",
    "cost_usd",
    "platform_credits",
    "hours",
    "bad_timecodes",
    "notes",
)
VALID_STATUSES = ("keep", "partial", "reject")


def ensure_ledger(path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    if not path.exists():
        with path.open("w", encoding="utf-8", newline="") as handle:
            csv.writer(handle).writerow(HEADERS)


def append_entry(
    path: Path,
    *,
    chapter_id: str,
    take_number: int,
    model: str,
    duration_s: float,
    status: str,
    cost_usd: float = 0.0,
    platform_credits: float = 0.0,
    hours: float = 0.0,
    bad_timecodes: str = "",
    notes: str = "",
) -> dict[str, object]:
    if status not in VALID_STATUSES:
        raise ValueError(f"Invalid status '{status}'. Expected one of {VALID_STATUSES}.")
    if take_number < 1:
        raise ValueError("take_number must be >= 1.")
    if duration_s <= 0:
        raise ValueError("duration_s must be > 0.")
    if cost_usd < 0 or platform_credits < 0 or hours < 0:
        raise ValueError("cost_usd, platform_credits, and hours cannot be negative.")

    ensure_ledger(path)
    row = {
        "timestamp_utc": datetime.now(timezone.utc).replace(microsecond=0).isoformat(),
        "chapter_id": chapter_id.strip(),
        "take_number": take_number,
        "model": model.strip(),
        "duration_s": round(duration_s, 2),
        "status": status,
        "cost_usd": round(cost_usd, 4),
        "platform_credits": round(platform_credits, 4),
        "hours": round(hours, 3),
        "bad_timecodes": bad_timecodes.strip(),
        "notes": notes.strip(),
    }
    with path.open("a", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=HEADERS)
        writer.writerow(row)
    return row


def load_rows(path: Path) -> list[dict[str, str]]:
    if not path.is_file():
        raise FileNotFoundError(f"Ledger file not found: {path}")
    with path.open("r", encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def summarize_ledger(path: Path) -> dict[str, object]:
    rows = load_rows(path)
    totals = {
        "total_takes": len(rows),
        "keeps": 0,
        "partials": 0,
        "rejects": 0,
        "keep_rate_pct": 0.0,
        "usable_rate_pct": 0.0,
        "total_cost_usd": 0.0,
        "total_platform_credits": 0.0,
        "total_hours": 0.0,
        "by_chapter": {},
    }
    chapters: dict[str, dict[str, float | int]] = defaultdict(
        lambda: {"takes": 0, "keeps": 0, "partials": 0, "rejects": 0, "cost_usd": 0.0, "platform_credits": 0.0, "hours": 0.0}
    )

    for row in rows:
        st = row.get("status", "")
        ch = row.get("chapter_id", "UNKNOWN")
        usd = float(row.get("cost_usd") or 0.0)
        creds = float(row.get("platform_credits") or 0.0)
        hrs = float(row.get("hours") or 0.0)

        chapters[ch]["takes"] += 1
        chapters[ch]["cost_usd"] = round(float(chapters[ch]["cost_usd"]) + usd, 4)
        chapters[ch]["platform_credits"] = round(float(chapters[ch]["platform_credits"]) + creds, 4)
        chapters[ch]["hours"] = round(float(chapters[ch]["hours"]) + hrs, 3)

        totals["total_cost_usd"] = round(float(totals["total_cost_usd"]) + usd, 4)
        totals["total_platform_credits"] = round(float(totals["total_platform_credits"]) + creds, 4)
        totals["total_hours"] = round(float(totals["total_hours"]) + hrs, 3)

        if st == "keep":
            totals["keeps"] += 1
            chapters[ch]["keeps"] += 1
        elif st == "partial":
            totals["partials"] += 1
            chapters[ch]["partials"] += 1
        elif st == "reject":
            totals["rejects"] += 1
            chapters[ch]["rejects"] += 1

    if rows:
        totals["keep_rate_pct"] = round(100.0 * int(totals["keeps"]) / len(rows), 1)
        totals["usable_rate_pct"] = round(100.0 * (int(totals["keeps"]) + int(totals["partials"])) / len(rows), 1)

    totals["by_chapter"] = dict(chapters)
    return totals


def list_bad_timecodes(path: Path, chapter_filter: str | None = None) -> list[dict[str, str]]:
    rows = load_rows(path)
    out = []
    for row in rows:
        if chapter_filter and row.get("chapter_id") != chapter_filter:
            continue
        tc = (row.get("bad_timecodes") or "").strip()
        if tc:
            out.append(
                {
                    "chapter_id": row.get("chapter_id", ""),
                    "take_number": row.get("take_number", ""),
                    "status": row.get("status", ""),
                    "bad_timecodes": tc,
                    "notes": row.get("notes", ""),
                }
            )
    return out


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)

    p_add = sub.add_parser("add", help="Append one generation or upscale entry.")
    p_add.add_argument("--ledger", type=Path, required=True)
    p_add.add_argument("--chapter", required=True)
    p_add.add_argument("--take", type=int, required=True)
    p_add.add_argument("--model", required=True)
    p_add.add_argument("--duration-s", type=float, required=True)
    p_add.add_argument("--status", choices=VALID_STATUSES, required=True)
    p_add.add_argument("--cost-usd", type=float, default=0.0, help="Direct USD cost (kept separate from platform credits).")
    p_add.add_argument("--platform-credits", type=float, default=0.0, help="Platform credits (e.g., ByteDance Upscale credits).")
    p_add.add_argument("--hours", type=float, default=0.0)
    p_add.add_argument("--bad-timecodes", default="", help="Bad timecode list, e.g. '0:04.0-0:05.5 helmet closed'.")
    p_add.add_argument("--notes", default="")

    p_sum = sub.add_parser("summary", help="Print production totals, keep rate, and per-chapter breakdown.")
    p_sum.add_argument("--ledger", type=Path, required=True)
    p_sum.add_argument("--json", action="store_true", dest="as_json")

    p_tc = sub.add_parser("bad-timecodes", help="List all recorded bad timecodes for surgical rework.")
    p_tc.add_argument("--ledger", type=Path, required=True)
    p_tc.add_argument("--chapter", help="Optional chapter ID filter.")

    args = parser.parse_args(argv)
    try:
        if args.command == "add":
            entry = append_entry(
                args.ledger,
                chapter_id=args.chapter,
                take_number=args.take,
                model=args.model,
                duration_s=args.duration_s,
                status=args.status,
                cost_usd=args.cost_usd,
                platform_credits=args.platform_credits,
                hours=args.hours,
                bad_timecodes=args.bad_timecodes,
                notes=args.notes,
            )
            print(f"Logged {entry['chapter_id']} take #{entry['take_number']} ({entry['status']}) -> {args.ledger}")
            return 0

        if args.command == "summary":
            summary = summarize_ledger(args.ledger)
            if args.as_json:
                print(json.dumps(summary, indent=2))
            else:
                print(
                    f"Takes: {summary['total_takes']} "
                    f"(keep={summary['keeps']}, partial={summary['partials']}, reject={summary['rejects']}) | "
                    f"Keep rate: {summary['keep_rate_pct']}% (usable: {summary['usable_rate_pct']}%)"
                )
                print(
                    f"Spend: ${summary['total_cost_usd']:.2f} USD | "
                    f"Platform credits: {summary['total_platform_credits']:.2f} | "
                    f"Hours: {summary['total_hours']:.2f}h"
                )
                for ch, data in summary["by_chapter"].items():
                    print(
                        f"  - {ch}: {data['takes']} takes "
                        f"(keep={data['keeps']}, partial={data['partials']}, reject={data['rejects']}), "
                        f"${data['cost_usd']:.2f} USD, {data['platform_credits']:.2f} credits, {data['hours']:.2f}h"
                    )
            return 0

        if args.command == "bad-timecodes":
            entries = list_bad_timecodes(args.ledger, chapter_filter=args.chapter)
            if not entries:
                print("No bad timecodes logged.")
            for item in entries:
                print(
                    f"[{item['chapter_id']} Take #{item['take_number']} | {item['status']}] "
                    f"{item['bad_timecodes']}" + (f" — {item['notes']}" if item["notes"] else "")
                )
            return 0
    except (OSError, ValueError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
