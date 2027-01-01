#!/usr/bin/env python3
"""Zero-bloat CLI lookup & rhythm-exchange builder for data/fight-moves.json.

Instead of stuffing hundreds of martial-arts moves into SKILL.md context, query
only the moves relevant to your current scene's fighting style, range, and role,
or build a structured "ta-ta-ta, TA" multi-beat exchange with zero neutral resets.

Usage examples:
    python3 scripts/fight_moves.py --list-styles
    python3 scripts/fight_moves.py --style dagger-cqc --range clinch --limit 5
    python3 scripts/fight_moves.py --role counter --search elbow
    python3 scripts/fight_moves.py --exchange 4 --styles "muay-thai,judo-wrestling" --markdown
    python3 scripts/fight_moves.py --exchange 4 --styles "anime-aerial-sakuga,heavy-bruiser-env" --seed 7 --json
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import random
import sys

REPO_ROOT = Path(__file__).resolve().parents[1]
DEFAULT_CATALOG = REPO_ROOT / "data" / "fight-moves.json"

VALID_RANGES = ("clinch", "close", "mid", "long", "aerial")
VALID_ROLES = ("opener", "feint", "counter", "reposition", "clinch_break", "finisher")

# Rhythmic slot templates enforcing Arena Zero 2's "ta-ta-ta, TA" cadence:
# quick probes/counters/repositions with NO neutral rest -> decisive accent finisher.
EXCHANGE_SLOT_TEMPLATES: dict[int, tuple[tuple[str, ...], ...]] = {
    2: (("opener", "feint"), ("counter", "finisher")),
    3: (("opener", "feint"), ("counter", "reposition", "clinch_break"), ("finisher",)),
    4: (
        ("opener", "feint"),
        ("counter",),
        ("reposition", "clinch_break", "feint"),
        ("finisher",),
    ),
    5: (
        ("opener",),
        ("counter",),
        ("feint", "reposition"),
        ("counter", "clinch_break"),
        ("finisher",),
    ),
    6: (
        ("opener",),
        ("counter",),
        ("reposition", "feint"),
        ("counter",),
        ("clinch_break", "reposition"),
        ("finisher",),
    ),
    7: (
        ("opener",),
        ("counter",),
        ("feint",),
        ("counter",),
        ("reposition",),
        ("clinch_break", "counter"),
        ("finisher",),
    ),
    8: (
        ("opener",),
        ("counter",),
        ("reposition",),
        ("feint",),
        ("counter",),
        ("clinch_break",),
        ("counter", "reposition"),
        ("finisher",),
    ),
}


def load_catalog(path: Path = DEFAULT_CATALOG) -> dict[str, object]:
    data = json.loads(path.read_text(encoding="utf-8"))
    if "moves" not in data or not isinstance(data["moves"], list):
        raise ValueError(f"Invalid move catalog at {path}: missing 'moves' list.")
    return data


def _parse_csv_list(raw: list[str] | None) -> list[str]:
    if not raw:
        return []
    out: list[str] = []
    for item in raw:
        for part in item.split(","):
            token = part.strip().lower()
            if token and token not in out:
                out.append(token)
    return out


def filter_moves(
    moves: list[dict[str, object]],
    *,
    styles: list[str] | None = None,
    ranges: list[str] | None = None,
    roles: list[str] | None = None,
    search: str | None = None,
    max_beat_s: float | None = None,
) -> list[dict[str, object]]:
    style_set = set(styles or [])
    range_set = set(ranges or [])
    role_set = set(roles or [])
    needle = search.strip().lower() if search else ""

    matched: list[dict[str, object]] = []
    for move in moves:
        if style_set and str(move["style"]).lower() not in style_set:
            continue
        if range_set and str(move["range"]).lower() not in range_set:
            continue
        if role_set and str(move["role"]).lower() not in role_set:
            continue
        if max_beat_s is not None and float(move["beat_s"]) > max_beat_s:
            continue
        if needle:
            haystack = " ".join(
                str(move.get(k, "")) for k in ("id", "name", "style", "visual_cue", "physical_cost", "camera_angle")
            ).lower()
            if needle not in haystack:
                continue
        matched.append(move)
    return matched


def build_exchange(
    moves: list[dict[str, object]],
    beats: int = 4,
    *,
    styles: list[str] | None = None,
    ranges: list[str] | None = None,
    seed: int | None = None,
) -> dict[str, object]:
    """Assemble a non-repeating multi-beat combat exchange following 'ta-ta-ta, TA' cadence."""
    if beats < 2 or beats > 8:
        raise ValueError("--exchange beats must be between 2 and 8.")

    pool = filter_moves(moves, styles=styles, ranges=ranges)
    if len(pool) < beats:
        raise ValueError(
            f"Only {len(pool)} moves match filters (need at least {beats} for a non-repeating exchange)."
        )

    rng = random.Random(seed)
    slots = EXCHANGE_SLOT_TEMPLATES[beats]
    chosen: list[dict[str, object]] = []
    used_ids: set[str] = set()

    # Alternate Fighter A / Fighter B styles cleanly when 2 styles are provided
    style_pair = styles if styles and len(styles) == 2 else None

    t = 0.0
    for idx, allowed_roles in enumerate(slots):
        actor = "Fighter A" if idx % 2 == 0 else "Fighter B"
        preferred_style = style_pair[idx % 2] if style_pair else None
        is_accent = idx == beats - 1

        candidates = [
            m for m in pool
            if m["id"] not in used_ids
            and m["role"] in allowed_roles
            and (preferred_style is None or m["style"] == preferred_style)
        ]
        if not candidates:
            candidates = [m for m in pool if m["id"] not in used_ids and m["role"] in allowed_roles]
        if not candidates and preferred_style is not None:
            candidates = [m for m in pool if m["id"] not in used_ids and m["style"] == preferred_style]
        if not candidates:
            candidates = [m for m in pool if m["id"] not in used_ids]

        pick = rng.choice(candidates)
        used_ids.add(str(pick["id"]))
        dur = float(pick["beat_s"])
        start_s = round(t, 2)
        end_s = round(t + dur, 2)
        t = end_s

        chosen.append(
            {
                "beat": idx + 1,
                "actor": actor,
                "cadence": "TA (Accent / Cut on hit)" if is_accent else "ta (Fast exchange — no neutral reset)",
                "start_s": start_s,
                "end_s": end_s,
                "move": pick,
            }
        )

    return {
        "beats": beats,
        "total_duration_s": round(t, 2),
        "rhythm_rule": "No return to neutral rest; break rhythm (ta-ta-ta, TA); cut ON the hit; slow-motion max once per clip.",
        "sequence": chosen,
    }


def format_moves_markdown(moves: list[dict[str, object]]) -> str:
    lines = [
        "| ID | Move | Style | Range | Role | Beat | Camera Readability | Visual Cue (`Before -> After`) | Physical Cost |",
        "| --- | --- | --- | --- | --- | --- | --- | --- | --- |",
    ]
    for m in moves:
        lines.append(
            f"| `{m['id']}` | **{m['name']}** | `{m['style']}` | {m['range']} | {m['role']} | "
            f"{m['beat_s']}s | {m['camera_angle']} | {m['visual_cue']} | {m['physical_cost']} |"
        )
    return "\n".join(lines)


def format_exchange_markdown(exchange: dict[str, object]) -> str:
    lines = [
        f"### Combat Exchange ({exchange['beats']} Beats | {exchange['total_duration_s']}s total)",
        f"> **Rhythm**: {exchange['rhythm_rule']}",
        "",
        "| Beat / Time | Actor | Cadence | Move (`ID` / Style) | Camera | Blocking (`Before -> After`) | Physical Cost |",
        "| --- | --- | --- | --- | --- | --- | --- |",
    ]
    for item in exchange["sequence"]:  # type: ignore[index]
        m = item["move"]
        lines.append(
            f"| B{item['beat']} `[{item['start_s']:g}-{item['end_s']:g}s]` | {item['actor']} | "
            f"{item['cadence']} | **{m['name']}** (`{m['id']}`, `{m['style']}`) | "
            f"{m['camera_angle']} | {m['visual_cue']} | {m['physical_cost']} |"
        )
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--catalog", type=Path, default=DEFAULT_CATALOG, help="Path to fight-moves.json catalog.")
    parser.add_argument("--list-styles", action="store_true", help="List available fighting archetypes and move counts.")
    parser.add_argument(
        "--style",
        "--styles",
        dest="styles",
        action="append",
        help="Filter by fighting style(s) (comma-separated or repeatable).",
    )
    parser.add_argument(
        "--range",
        dest="ranges",
        action="append",
        help=f"Filter by range(s): {', '.join(VALID_RANGES)}.",
    )
    parser.add_argument(
        "--role",
        dest="roles",
        action="append",
        help=f"Filter by exchange role(s): {', '.join(VALID_ROLES)}.",
    )
    parser.add_argument("--search", help="Keyword filter across name, visual cue, camera angle, and physical cost.")
    parser.add_argument("--max-beat-s", type=float, help="Only return moves with beat_s <= threshold (e.g., 0.6 for clinches).")
    parser.add_argument("--limit", type=int, default=10, help="Maximum moves to return in query mode (default: 10).")
    parser.add_argument(
        "--exchange",
        type=int,
        metavar="BEATS",
        help="Build a structured N-beat 'ta-ta-ta, TA' exchange (2..8 beats) instead of a flat query.",
    )
    parser.add_argument("--seed", type=int, help="Optional RNG seed for reproducible exchange generation.")
    parser.add_argument("--markdown", action="store_true", help="Emit storyboard-ready Markdown table.")
    parser.add_argument("--json", action="store_true", dest="as_json", help="Emit structured JSON output.")
    args = parser.parse_args(argv)

    try:
        catalog = load_catalog(args.catalog)
    except (OSError, ValueError, json.JSONDecodeError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1

    moves: list[dict[str, object]] = catalog["moves"]  # type: ignore[assignment]
    styles_meta: dict[str, str] = catalog.get("styles", {})  # type: ignore[assignment]

    if args.list_styles:
        counts: dict[str, int] = {}
        for m in moves:
            s = str(m["style"])
            counts[s] = counts.get(s, 0) + 1
        if args.as_json:
            payload = [
                {"style": s, "count": counts.get(s, 0), "summary": desc}
                for s, desc in styles_meta.items()
            ]
            print(json.dumps({"total_moves": len(moves), "styles": payload}, indent=2))
        else:
            print(f"Fight Move Catalog: {len(moves)} moves across {len(styles_meta)} archetypes\n")
            for s, desc in styles_meta.items():
                print(f"  - {s:<20} ({counts.get(s, 0):>2} moves)  {desc}")
        return 0

    req_styles = _parse_csv_list(args.styles)
    req_ranges = _parse_csv_list(args.ranges)
    req_roles = _parse_csv_list(args.roles)

    unknown_styles = [s for s in req_styles if s not in styles_meta]
    if unknown_styles:
        print(f"ERROR: Unknown style(s): {unknown_styles}. Run --list-styles to see valid slugs.", file=sys.stderr)
        return 1
    unknown_ranges = [r for r in req_ranges if r not in VALID_RANGES]
    if unknown_ranges:
        print(f"ERROR: Unknown range(s): {unknown_ranges}. Valid: {', '.join(VALID_RANGES)}.", file=sys.stderr)
        return 1
    unknown_roles = [r for r in req_roles if r not in VALID_ROLES]
    if unknown_roles:
        print(f"ERROR: Unknown role(s): {unknown_roles}. Valid: {', '.join(VALID_ROLES)}.", file=sys.stderr)
        return 1

    if args.exchange is not None:
        try:
            exchange = build_exchange(
                moves,
                beats=args.exchange,
                styles=req_styles or None,
                ranges=req_ranges or None,
                seed=args.seed,
            )
        except ValueError as exc:
            print(f"ERROR: {exc}", file=sys.stderr)
            return 1

        if args.as_json:
            print(json.dumps(exchange, indent=2))
        elif args.markdown:
            print(format_exchange_markdown(exchange))
        else:
            print(f"Combat Exchange ({exchange['beats']} beats | {exchange['total_duration_s']}s total)")
            print(f"Rule: {exchange['rhythm_rule']}\n")
            for item in exchange["sequence"]:  # type: ignore[index]
                m = item["move"]
                print(
                    f"  B{item['beat']} [{item['start_s']:g}-{item['end_s']:g}s] {item['actor']} ({item['cadence']})\n"
                    f"     Move   : {m['name']} [{m['id']} | {m['style']} | {m['range']}]\n"
                    f"     Camera : {m['camera_angle']}\n"
                    f"     Action : {m['visual_cue']}\n"
                    f"     Cost   : {m['physical_cost']}"
                )
        return 0

    matched = filter_moves(
        moves,
        styles=req_styles or None,
        ranges=req_ranges or None,
        roles=req_roles or None,
        search=args.search,
        max_beat_s=args.max_beat_s,
    )
    limited = matched[: max(args.limit, 1)]

    if args.as_json:
        print(json.dumps({"total_matched": len(matched), "returned": len(limited), "moves": limited}, indent=2))
    elif args.markdown:
        print(format_moves_markdown(limited))
    else:
        print(f"Matched {len(matched)} moves (showing {len(limited)}):\n")
        for m in limited:
            print(
                f"  [{m['id']}] {m['name']} ({m['style']} | {m['range']} | {m['role']} | {m['beat_s']}s)\n"
                f"     Camera : {m['camera_angle']}\n"
                f"     Action : {m['visual_cue']}\n"
                f"     Cost   : {m['physical_cost']}"
            )
    return 0


if __name__ == "__main__":
    sys.exit(main())
