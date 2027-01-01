#!/usr/bin/env python3
"""Deterministic pre-generation linter for Kling 4-Block and Seedance V8 film prompts.

Catches costly generation failures BEFORE spending credits:
- Missing required prompt blocks
- Duration exceeding provider ceiling (default 45s for Kling 4.5)
- Half-second timeline gaps, overlaps, backwards timestamps, or duration drift
- Shot-density overflow (e.g., 63 cuts in 45s vs. target ~15-22 shots/45s)
- Lazy character re-spec shortcuts ("same as above", placeholders)
- Missing BGM-off / no-text / no-UI guardrails or conflicting music cues
- Missing Start/End frame locks in chained-chapter mode
- Exact verbatim @AssetName verification for Seedance V8 prompts
"""
from __future__ import annotations

import argparse
from collections import Counter
from dataclasses import asdict, dataclass
import json
from pathlib import Path
import re
import sys

KLING_BLOCKS = (
    ("HEADER", re.compile(r"^\s*===\s*BLOCK\s*1\s*:\s*HEADER\s*===\s*$", re.IGNORECASE)),
    ("CHARACTERS", re.compile(r"^\s*===\s*BLOCK\s*2\s*:\s*CHARACTERS\s*===\s*$", re.IGNORECASE)),
    ("FIXED RULES", re.compile(r"^\s*===\s*BLOCK\s*3\s*:\s*FIXED\s+RULES\s*===\s*$", re.IGNORECASE)),
    ("SHOT BY SHOT", re.compile(r"^\s*===\s*BLOCK\s*4\s*:\s*SHOT\s+BY\s+SHOT\s*===\s*$", re.IGNORECASE)),
)

SHOT_TIME_RE = re.compile(
    r"^\s*(?:[-*•]\s*)?(?:Shot\s+\d+\s*[|:]\s*)?(?:\[|【)?\s*"
    r"(\d+(?:\.\d+)?)\s*(?:s|sec|seconds?)?\s*(?:-|–|—|to)\s*"
    r"(\d+(?:\.\d+)?)\s*(?:s|sec|seconds?)\s*(?:\]|】)?\b",
    re.IGNORECASE,
)

DURATION_DECL_RE = re.compile(
    r"\b(\d+(?:\.\d+)?)\s*(?:-|\s)?(?:second|sec|s)\b",
    re.IGNORECASE,
)

SHORTCUT_RE = re.compile(
    r"\b(?:same\s+as\s+(?:above|before|previous|last)|as\s+described\s+(?:above|earlier|before)|ditto)\b",
    re.IGNORECASE,
)

PLACEHOLDER_RE = re.compile(
    r"\[(?:INSERT|TODO|TBD|CHARACTER|PLACEHOLDER)[^\]]*\]|\b(?:TODO|TBD)\b|【[^】]*待填[^】]*】",
    re.IGNORECASE,
)

BGM_OFF_RE = re.compile(
    r"\b(?:no\s+(?:background\s+)?music|no\s+bgm|without\s+(?:background\s+)?music|completely\s+silent|no\s+score)\b|"
    r"禁止生成背景音乐|无配乐|全程静音",
    re.IGNORECASE,
)

NO_UI_TEXT_RE = re.compile(
    r"\b(?:no\s+subtitles|no\s+text|no\s+captions|no\s+(?:on-screen\s+)?ui|no\s+watermark)\b|无字幕",
    re.IGNORECASE,
)

CONFLICTING_MUSIC_RE = re.compile(
    r"\b(?:music\s+(?:explodes|swells|drops|begins|starts|kicks\s+in|reaches\s+its\s+peak)|"
    r"orchestral\s+(?:swell|drop|hits)|bgm\s+(?:enters|starts|swells)|funk\s+music\s+bursts)\b",
    re.IGNORECASE,
)

DRIFT_LOCK_WORD_RE = re.compile(
    r"\b(?:never|always|must\s+not|no\s+cape|open-faced|exact(?:ly)?|locked)\b",
    re.IGNORECASE,
)

ASSET_TAG_SCAN_RE = re.compile(
    r"<<\s*[@＠]([^<>]+?)>>|<\s*[@＠]([^<>]+?)>|《\s*[@＠]([^《》]+?)》"
)
MALFORMED_TAG_RE = re.compile(
    r"<<\s*[@＠][^>]*$|《\s*[@＠][^》]*$|^\s*(?:[-*•]\s*)?[@＠][A-Za-z0-9_]+"
)

SEEDANCE_CHAR_SOFT_LIMIT = 13_500
SEEDANCE_CHAR_HARD_LIMIT = 15_000

PREVIZ_ASSET_RE = re.compile(r"^(?:PV\d|PV_)|(?:previz|mannequin|block_?ref)", re.IGNORECASE)
PREVIZ_PROSE_RE = re.compile(r"\b(?:previz|mannequin|colored[\s-]block)\b", re.IGNORECASE)
PREVIZ_ANTI_BLEED_RE = re.compile(
    r"\b(?:zero|no|never|do\s+not|without|forbid|exclude)\b[^.\n]{0,80}"
    r"\b(?:clay|mannequin|previz|flat\s+(?:block|color|red|green|previz)|block\s+color)\b|"
    r"(?:禁止|不保留|不要出现|无).{0,25}(?:白模|灰模|色块|人偶|黏土)",
    re.IGNORECASE,
)
SLOW_MO_RE = re.compile(
    r"\b(?:slow[\s-]?motion|slo[\s-]?mo|1/[2-9]x|1/1[0-6]x|0\.[1-5]x\s+speed)\b|慢动作|慢镜",
    re.IGNORECASE,
)
CJK_CHAR_RE = re.compile(r"[\u4e00-\u9fff]")
CJK_DIALOGUE_CUE_RE = re.compile(
    r'(?:说|喊|低声|道|开口|台词|对白|\bsays\b|\bspeaks\b|\bwhispers\b|\bshouts\b).{0,16}["“「]|'
    r'["“「][^"”」\n]{2,}["”」]',
    re.IGNORECASE,
)
SPOKEN_LANG_RE = re.compile(
    r"\b(?:english|japanese|korean|spanish|french|german|mandarin|cantonese|spoken\s+in)\b|"
    r"英语|英文|日语|日文|韩语|法语|西班牙语|德语|粤语|普通话|中文台词|中文对白",
    re.IGNORECASE,
)


@dataclass
class Issue:
    severity: str  # "ERROR" or "WARN"
    code: str
    message: str
    line: int | None = None


@dataclass
class LintReport:
    mode: str
    passed: bool
    stats: dict[str, object]
    issues: list[Issue]


def extract_sections(text: str, patterns: tuple[tuple[str, re.Pattern[str]], ...]) -> dict[str, tuple[int, str]]:
    """Slice prompt text into named sections with 1-indexed starting line numbers."""
    lines = text.splitlines()
    markers: list[tuple[int, str]] = []
    for idx, line in enumerate(lines, 1):
        for name, pattern in patterns:
            if pattern.match(line):
                markers.append((idx, name))
                break

    sections: dict[str, tuple[int, str]] = {}
    for pos, (start_line, name) in enumerate(markers):
        end_line = markers[pos + 1][0] - 1 if pos + 1 < len(markers) else len(lines)
        body = "\n".join(lines[start_line:end_line]).strip()
        sections[name] = (start_line, body)
    return sections


def parse_timeline_intervals(section_text: str, start_line_offset: int) -> list[tuple[int, float, float, str]]:
    """Return list of (1-indexed file line, start_s, end_s, raw_line) for timed shot entries."""
    intervals: list[tuple[int, float, float, str]] = []
    for rel_idx, line in enumerate(section_text.splitlines(), 1):
        match = SHOT_TIME_RE.match(line)
        if match:
            start_s = float(match.group(1))
            end_s = float(match.group(2))
            intervals.append((start_line_offset + rel_idx, start_s, end_s, line.strip()))
    return intervals


def validate_timeline(
    intervals: list[tuple[int, float, float, str]],
    declared_duration: float | None,
    max_duration: float,
    allow_fast_cuts: bool,
    issues: list[Issue],
) -> dict[str, object]:
    stats: dict[str, object] = {
        "shot_count": len(intervals),
        "declared_duration_s": declared_duration,
        "timeline_end_s": None,
        "shots_per_45s_equivalent": None,
    }
    if not intervals:
        issues.append(Issue("ERROR", "NO_TIMED_SHOTS", "No timed shot lines (e.g., '0-0.5s ...') found."))
        return stats

    first_line, first_start, _, _ = intervals[0]
    if abs(first_start) > 0.05:
        issues.append(
            Issue(
                "ERROR",
                "TIMELINE_START",
                f"Timeline starts at {first_start:g}s instead of 0s.",
                first_line,
            )
        )

    prev_end: float | None = None
    for line_no, start_s, end_s, _ in intervals:
        if end_s <= start_s:
            issues.append(
                Issue(
                    "ERROR",
                    "INVALID_INTERVAL",
                    f"Shot end ({end_s:g}s) must be strictly greater than start ({start_s:g}s).",
                    line_no,
                )
            )
        if prev_end is not None:
            delta = start_s - prev_end
            if delta > 0.05:
                issues.append(
                    Issue(
                        "ERROR",
                        "TIMELINE_GAP",
                        f"Gap of {delta:.2f}s between {prev_end:g}s and {start_s:g}s.",
                        line_no,
                    )
                )
            elif delta < -0.05:
                issues.append(
                    Issue(
                        "ERROR",
                        "TIMELINE_OVERLAP",
                        f"Overlap of {-delta:.2f}s between previous end ({prev_end:g}s) and start ({start_s:g}s).",
                        line_no,
                    )
                )
        prev_end = end_s

    total_end = intervals[-1][2]
    stats["timeline_end_s"] = total_end

    if total_end > max_duration + 0.05:
        issues.append(
            Issue(
                "ERROR",
                "DURATION_OVER_LIMIT",
                f"Timeline reaches {total_end:g}s, exceeding the {max_duration:g}s provider limit.",
                intervals[-1][0],
            )
        )

    if declared_duration is not None and abs(total_end - declared_duration) > 0.25:
        issues.append(
            Issue(
                "ERROR",
                "DURATION_MISMATCH",
                f"Header declares {declared_duration:g}s, but timeline ends at {total_end:g}s.",
                intervals[-1][0],
            )
        )

    effective_duration = max(total_end, 1.0)
    shots_per_sec = len(intervals) / effective_duration
    equiv_45 = round(shots_per_sec * 45.0, 1)
    stats["shots_per_45s_equivalent"] = equiv_45

    if not allow_fast_cuts and effective_duration >= 15.0:
        if equiv_45 > 32.0:
            issues.append(
                Issue(
                    "ERROR",
                    "CUT_DENSITY_OVERFLOW",
                    f"Cut density is too high ({len(intervals)} shots in {total_end:g}s ≈ {equiv_45} shots/45s). "
                    "Aim for ~15-22 shots per 45s (one clear idea per beat) to prevent strobing chaos.",
                )
            )
        elif equiv_45 > 25.0:
            issues.append(
                Issue(
                    "WARN",
                    "CUT_DENSITY_HIGH",
                    f"High cut density ({len(intervals)} shots in {total_end:g}s ≈ {equiv_45} shots/45s). "
                    "Consider trimming toward ~20 shots per 45s for stronger visual readability.",
                )
            )
    elif not allow_fast_cuts and effective_duration < 15.0 and shots_per_sec > 1.35:
        issues.append(
            Issue(
                "WARN",
                "CUT_DENSITY_HIGH",
                f"Dense short clip ({len(intervals)} beats in {total_end:g}s = {shots_per_sec:.2f}/s). "
                "Verify every beat has enough time to read clearly.",
            )
        )

    return stats


def lint_kling(
    text: str,
    *,
    max_duration: float = 45.0,
    chained: bool = False,
    allow_bgm: bool = False,
    allow_fast_cuts: bool = False,
) -> LintReport:
    issues: list[Issue] = []
    sections = extract_sections(text, KLING_BLOCKS)

    for block_name, _ in KLING_BLOCKS:
        if block_name not in sections:
            issues.append(
                Issue(
                    "ERROR",
                    "MISSING_BLOCK",
                    f"Missing required 4-Block header: '=== BLOCK ...: {block_name} ==='.",
                )
            )

    # Check placeholders & lazy shortcuts globally
    for idx, line in enumerate(text.splitlines(), 1):
        if PLACEHOLDER_RE.search(line):
            issues.append(
                Issue("ERROR", "UNRESOLVED_PLACEHOLDER", f"Unresolved template placeholder found: {line.strip()[:80]}", idx)
            )
        if SHORTCUT_RE.search(line):
            issues.append(
                Issue(
                    "ERROR",
                    "LAZY_SHORTCUT",
                    "Avoid shortcuts like 'same as above' / 'same as previous'; re-write full specs verbatim.",
                    idx,
                )
            )

    declared_duration: float | None = None
    header_text = sections.get("HEADER", (0, ""))[1]
    if header_text:
        dur_match = DURATION_DECL_RE.search(header_text)
        if dur_match:
            declared_duration = float(dur_match.group(1))
            if declared_duration > max_duration + 0.05:
                issues.append(
                    Issue(
                        "ERROR",
                        "HEADER_DURATION_OVER_LIMIT",
                        f"Header declares {declared_duration:g}s, exceeding the {max_duration:g}s limit.",
                        sections["HEADER"][0],
                    )
                )
        else:
            issues.append(
                Issue(
                    "WARN",
                    "NO_HEADER_DURATION",
                    "Block 1 HEADER does not state explicit sequence duration (e.g., '15-second' or '45-second').",
                    sections["HEADER"][0],
                )
            )

    # BGM & Clean-Canvas checks
    if not allow_bgm:
        if not BGM_OFF_RE.search(text):
            issues.append(
                Issue(
                    "ERROR",
                    "MISSING_BGM_OFF",
                    "Missing explicit BGM-off constraint (e.g., 'no music, no BGM'). Pass --allow-bgm if score generation is intentional.",
                )
            )
        if not NO_UI_TEXT_RE.search(text):
            issues.append(
                Issue(
                    "WARN",
                    "MISSING_NO_TEXT_UI",
                    "Add explicit clean-canvas guardrail ('no subtitles, no text, no captions, no on-screen UI').",
                )
            )
        shots_entry = sections.get("SHOT BY SHOT")
        if shots_entry:
            base_line, shots_body = shots_entry
            for rel_idx, line in enumerate(shots_body.splitlines(), 1):
                if CONFLICTING_MUSIC_RE.search(line):
                    issues.append(
                        Issue(
                            "ERROR",
                            "BGM_CONFLICT",
                            f"Shot line requests music while BGM is disabled: {line.strip()[:80]}",
                            base_line + rel_idx,
                        )
                    )

    # Character Drift-Lock completeness
    chars_entry = sections.get("CHARACTERS")
    if chars_entry:
        char_line, char_body = chars_entry
        if len(char_body) < 120:
            issues.append(
                Issue(
                    "ERROR",
                    "THIN_CHARACTER_BLOCK",
                    "Block 2 CHARACTERS is too brief (<120 chars). Paste full Verbal Drift-Lock Cards verbatim in every prompt.",
                    char_line,
                )
            )
        elif not DRIFT_LOCK_WORD_RE.search(char_body):
            issues.append(
                Issue(
                    "WARN",
                    "NO_ANTI_DRIFT_LOCK",
                    "Block 2 CHARACTERS lacks explicit anti-drift locks (e.g., 'NEVER closed visor', 'ALWAYS visible').",
                    char_line,
                )
            )

    # Fixed Rules hygiene
    rules_entry = sections.get("FIXED RULES")
    if rules_entry:
        rules_line, rules_body = rules_entry
        if not re.search(r"\b(?:sharp|blur|crisp|1080p|blu-ray|off-model|smear)\b", rules_body, re.IGNORECASE):
            issues.append(
                Issue(
                    "WARN",
                    "NO_SHARPNESS_RULE",
                    "Block 3 FIXED RULES does not declare sharpness/blur rules.",
                    rules_line,
                )
            )
        if not re.search(r"\b(?:left|right|axis|line|camera|position|side)\b", rules_body, re.IGNORECASE):
            issues.append(
                Issue(
                    "WARN",
                    "NO_SPATIAL_LOCK",
                    "Block 3 FIXED RULES does not specify fixed screen positions or 180-degree camera axis rules.",
                    rules_line,
                )
            )

    # Timeline validation in Block 4
    stats: dict[str, object] = {"shot_count": 0, "declared_duration_s": declared_duration}
    shots_entry = sections.get("SHOT BY SHOT")
    if shots_entry:
        shots_line, shots_body = shots_entry
        intervals = parse_timeline_intervals(shots_body, shots_line)
        stats = validate_timeline(intervals, declared_duration, max_duration, allow_fast_cuts, issues)

        check_slow_motion_cap(shots_body, shots_line, issues)

        if chained and intervals:
            first_chunk = "\n".join(shots_body.splitlines()[:6])
            last_chunk = "\n".join(shots_body.splitlines()[-10:])
            if not re.search(r"\b(?:start\s+image|same\s+frame|first\s+frame)\b", header_text + "\n" + first_chunk, re.IGNORECASE):
                issues.append(
                    Issue(
                        "ERROR",
                        "MISSING_START_FRAME_LOCK",
                        "Chained mode (--chained) requires explicit Start Frame lock on beat 0-0.5s ('SAME FRAME as the start image').",
                        intervals[0][0],
                    )
                )
            if not re.search(r"\b(?:end\s+image|end\s+frame)\b", header_text + "\n" + last_chunk, re.IGNORECASE):
                issues.append(
                    Issue(
                        "ERROR",
                        "MISSING_END_FRAME_LOCK",
                        "Chained mode (--chained) requires explicit End Frame lock on the final beat ('matching the end image EXACTLY').",
                        intervals[-1][0],
                    )
                )

    passed = not any(i.severity == "ERROR" for i in issues)
    return LintReport(mode="kling", passed=passed, stats=stats, issues=issues)


def check_slow_motion_cap(shot_body: str, base_line: int, issues: list[Issue]) -> None:
    """Warn if a single clip schedules more than one slow-motion beat."""
    slow_lines: list[int] = []
    for rel_idx, line in enumerate(shot_body.splitlines(), 1):
        if SLOW_MO_RE.search(line):
            slow_lines.append(base_line + rel_idx)
    if len(slow_lines) > 1:
        issues.append(
            Issue(
                "WARN",
                "MULTIPLE_SLOW_MOTION",
                f"Found {len(slow_lines)} slow-motion beats inside one clip; cap slow motion to at most once per clip to preserve impact weight.",
                slow_lines[1],
            )
        )


SEEDANCE_BLOCKS = (
    ("STYLE LOCK", re.compile(r"^\s*\[STYLE\s+LOCK\]\s*$", re.IGNORECASE)),
    ("REFERENCE ANCHORS", re.compile(r"^\s*\[(?:REFERENCE\s+ANCHORS|参考图锚定)\]\s*$", re.IGNORECASE)),
    ("CLIP", re.compile(r"^\s*CLIP\b.*$", re.IGNORECASE)),
    ("SOUND DESIGN", re.compile(r"^\s*\[(?:SOUND\s+DESIGN|BGM\s*&\s*声音设计)\]\s*$", re.IGNORECASE)),
    ("NEGATIVE", re.compile(r"^\s*\[NEGATIVE\]\s*$", re.IGNORECASE)),
)


def lint_seedance(
    text: str,
    *,
    expected_assets: list[str] | None = None,
    t2v: bool = False,
    allow_bgm: bool = False,
    max_duration: float = 45.0,
) -> LintReport:
    issues: list[Issue] = []
    sections = extract_sections(text, SEEDANCE_BLOCKS)
    char_count = len(text)

    if char_count > SEEDANCE_CHAR_HARD_LIMIT:
        issues.append(
            Issue(
                "ERROR",
                "SEEDANCE_CHAR_OVER_LIMIT",
                f"Prompt is {char_count:,} chars, exceeding Seedance 2.6's {SEEDANCE_CHAR_HARD_LIMIT:,}-char ceiling. Trim visual prose covered by references or split into two clips.",
            )
        )
    elif char_count > SEEDANCE_CHAR_SOFT_LIMIT:
        issues.append(
            Issue(
                "WARN",
                "SEEDANCE_CHAR_NEAR_LIMIT",
                f"Prompt is {char_count:,} chars (approaching Seedance 2.6's {SEEDANCE_CHAR_HARD_LIMIT:,}-char ceiling). Leave margin for platform wrapper overhead.",
            )
        )

    required = ["STYLE LOCK", "CLIP", "SOUND DESIGN", "NEGATIVE"]
    if not t2v:
        required.insert(1, "REFERENCE ANCHORS")
    for block in required:
        if block not in sections:
            issues.append(Issue("ERROR", "MISSING_BLOCK", f"Missing required Seedance V8 section: '{block}'."))

    if t2v and "REFERENCE ANCHORS" in sections:
        issues.append(
            Issue(
                "ERROR",
                "T2V_HAS_REFERENCES",
                "Pure Text-to-Video (--t2v) prompt must omit [REFERENCE ANCHORS].",
                sections["REFERENCE ANCHORS"][0],
            )
        )

    for idx, line in enumerate(text.splitlines(), 1):
        if PLACEHOLDER_RE.search(line):
            issues.append(
                Issue("ERROR", "UNRESOLVED_PLACEHOLDER", f"Unresolved placeholder: {line.strip()[:80]}", idx)
            )
        if SHORTCUT_RE.search(line):
            issues.append(Issue("ERROR", "LAZY_SHORTCUT", "Avoid 'same as above' shortcuts in standalone prompts.", idx))
        if MALFORMED_TAG_RE.search(line):
            issues.append(
                Issue("ERROR", "MALFORMED_ASSET_TAG", f"Malformed or unbracketed @Asset tag: {line.strip()[:80]}", idx)
            )

    # Extract all @Asset tags and check placement
    found_tags: list[tuple[int, str]] = []
    anchor_bounds: tuple[int, int] | None = None
    if "REFERENCE ANCHORS" in sections:
        start_l = sections["REFERENCE ANCHORS"][0]
        body_lines = len(sections["REFERENCE ANCHORS"][1].splitlines())
        anchor_bounds = (start_l, start_l + body_lines + 1)

    for idx, line in enumerate(text.splitlines(), 1):
        for match in ASSET_TAG_SCAN_RE.finditer(line):
            name = (match.group(1) or match.group(2) or match.group(3) or "").strip()
            if not name:
                issues.append(Issue("ERROR", "EMPTY_ASSET_TAG", "Empty @Asset tag.", idx))
                continue
            found_tags.append((idx, name))
            if t2v:
                issues.append(
                    Issue("ERROR", "T2V_HAS_ASSET_TAG", f"Pure T2V prompt must not contain '@{name}'.", idx)
                )
            elif anchor_bounds and not (anchor_bounds[0] <= idx <= anchor_bounds[1]):
                issues.append(
                    Issue(
                        "WARN",
                        "ASSET_TAG_IN_BODY",
                        f"Asset tag '@{name}' appears outside [REFERENCE ANCHORS]; prefer character handles inside shot prose.",
                        idx,
                    )
                )

    if expected_assets is not None and not t2v:
        counts = Counter(a.strip() for a in expected_assets if a.strip())
        for name, count in counts.items():
            if count > 1:
                issues.append(Issue("ERROR", "DUPLICATE_EXPECTED_ASSET", f"Duplicate asset in --assets list: '{name}'."))
        found_names = {name for _, name in found_tags}
        for line_no, name in found_tags:
            if name not in counts:
                issues.append(
                    Issue("ERROR", "UNAPPROVED_ASSET", f"Prompt references unapproved/misspelled asset '@{name}'.", line_no)
                )
        for name in counts:
            if name not in found_names:
                issues.append(Issue("ERROR", "MISSING_ASSET", f"Expected selected asset '@{name}' is missing from prompt."))

    # Previz anti-bleed check: if a PV/previz/mannequin reference is attached, forbid clay/block bleed-through
    anchors_body = sections.get("REFERENCE ANCHORS", (0, ""))[1]
    has_previz = any(PREVIZ_ASSET_RE.search(name) for _, name in found_tags) or bool(PREVIZ_PROSE_RE.search(anchors_body))
    if has_previz and not PREVIZ_ANTI_BLEED_RE.search(text):
        issues.append(
            Issue(
                "ERROR",
                "MISSING_PREVIZ_ANTI_BLEED",
                "Motion previz/mannequin reference attached without an explicit anti-bleed rule forbidding clay, mannequin limbs, or flat previz colors in output.",
                sections["REFERENCE ANCHORS"][0] if "REFERENCE ANCHORS" in sections else None,
            )
        )

    if not allow_bgm and not BGM_OFF_RE.search(text):
        issues.append(
            Issue(
                "ERROR",
                "MISSING_BGM_OFF",
                "Missing explicit BGM-off restriction in [SOUND DESIGN] or [NEGATIVE]. Pass --allow-bgm if score is intended.",
            )
        )

    # Validate optional timecodes, slow-mo cap, and CJK spoken-language lock inside CLIP
    stats: dict[str, object] = {
        "char_count": char_count,
        "asset_tags_found": [name for _, name in found_tags],
        "timed_shots": 0,
    }
    if "CLIP" in sections:
        clip_line, clip_body = sections["CLIP"]
        clip_header_line = text.splitlines()[clip_line - 1]
        dur_match = DURATION_DECL_RE.search(clip_header_line)
        declared_dur = float(dur_match.group(1)) if dur_match else None
        intervals = parse_timeline_intervals(clip_body, clip_line)
        if intervals:
            timeline_stats = validate_timeline(intervals, declared_dur, max_duration, allow_fast_cuts=False, issues=issues)
            stats.update(timeline_stats)
            stats["timed_shots"] = len(intervals)
        check_slow_motion_cap(clip_body, clip_line, issues)

        if len(CJK_CHAR_RE.findall(text)) >= 40 and CJK_DIALOGUE_CUE_RE.search(clip_body) and not SPOKEN_LANG_RE.search(text):
            issues.append(
                Issue(
                    "WARN",
                    "CJK_DIALOGUE_LANGUAGE_UNSPECIFIED",
                    "Mandarin/CJK prompt contains spoken dialogue without naming the spoken language; declare it explicitly (e.g., 'speaks in English') so voices do not silently default to Chinese.",
                    clip_line,
                )
            )

    passed = not any(i.severity == "ERROR" for i in issues)
    return LintReport(mode="seedance", passed=passed, stats=stats, issues=issues)


FOUNTAIN_HEADING_RE = re.compile(
    r"^\s*(?:\.(?=\S)|(?:INT|EXT|EST|INT\.?/EXT|I/E)\b)",
    re.IGNORECASE,
)

CAMERA_LEAK_RE = re.compile(
    r"\b(?:we\s+(?:see|hear|watch|pan|cut\s+to)|camera\s+(?:pans|zooms|tracks|dollies|pushes|pulls)|"
    r"close[\s-]up\s+on|angle\s+on|cut\s+to:)\b",
    re.IGNORECASE,
)

UNFILMABLE_RE = re.compile(
    r"\b(?:realizes|secretly\s+(?:thinks|feels|remembers|wishes|knows)|thinks\s+to\s+(?:himself|herself|themselves)|"
    r"feels\s+a\s+(?:wave|rush|pang|surge)\s+of|deep\s+down\s+(?:he|she|they)\s+know)\b",
    re.IGNORECASE,
)

PAREN_LINE_RE = re.compile(r"^\s*\(([^)]{2,})\)\s*$")
EMOTION_PAREN_RE = re.compile(
    r"\b(?:angrily|sadly|happily|nervously|sarcastically|hiding|masking|secretly|bitterly|coldly|warmly|fearfully)\b",
    re.IGNORECASE,
)


def lint_fountain(text: str) -> LintReport:
    """Validate Fountain (.fountain) screenplay format and visual-only writing red lines."""
    issues: list[Issue] = []
    lines = text.splitlines()
    scene_headings = 0
    chapter_headers = 0
    non_empty_lines = 0
    in_title_page = True
    title_kv_re = re.compile(r"^[A-Za-z][A-Za-z0-9 _-]+:\s*")

    for idx, line in enumerate(lines, 1):
        stripped = line.strip()
        if not stripped:
            in_title_page = False
            continue

        if in_title_page and title_kv_re.match(stripped):
            continue
        in_title_page = False
        non_empty_lines += 1

        if stripped.startswith("#"):
            chapter_headers += 1
            continue
        if stripped.startswith("="):
            continue

        if PLACEHOLDER_RE.search(line):
            issues.append(Issue("ERROR", "UNRESOLVED_PLACEHOLDER", f"Unresolved placeholder: {stripped[:80]}", idx))
        if SHORTCUT_RE.search(line):
            issues.append(Issue("ERROR", "LAZY_SHORTCUT", "Avoid 'same as above' shortcuts in scripts.", idx))

        if FOUNTAIN_HEADING_RE.match(stripped):
            scene_headings += 1
            continue

        if CAMERA_LEAK_RE.search(stripped):
            issues.append(
                Issue(
                    "ERROR",
                    "SPEC_CAMERA_LEAK",
                    f"Camera/directing phrase inside spec script (leave shot design to film-director): {stripped[:80]}",
                    idx,
                )
            )
        if UNFILMABLE_RE.search(stripped):
            issues.append(
                Issue(
                    "ERROR",
                    "UNFILMABLE_INTERIORITY",
                    f"Unfilmable internal thought/emotion (translate into visible behavior): {stripped[:80]}",
                    idx,
                )
            )

        paren_match = PAREN_LINE_RE.match(stripped)
        if paren_match:
            inner = paren_match.group(1).strip()
            words = inner.split()
            if EMOTION_PAREN_RE.search(inner) or len(words) > 3:
                issues.append(
                    Issue(
                        "WARN",
                        "PARENTHETICAL_CRUTCH",
                        f"Avoid emotional or long parentheticals ('({inner})'); keep rare blocking cues <=3 words.",
                        idx,
                    )
                )

    if scene_headings == 0:
        issues.append(
            Issue(
                "ERROR",
                "NO_SCENE_HEADING",
                "No Fountain scene heading found (expected INT./EXT. or forced '.Heading').",
            )
        )

    est_pages = round(max(non_empty_lines / 35.0, 0.25), 2) if non_empty_lines else 0.0
    stats: dict[str, object] = {
        "scene_headings": scene_headings,
        "chapter_headers": chapter_headers,
        "non_empty_lines": non_empty_lines,
        "estimated_pages": est_pages,
    }
    passed = not any(i.severity == "ERROR" for i in issues)
    return LintReport(mode="fountain", passed=passed, stats=stats, issues=issues)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("prompt_file", type=Path, help="Path to prompt or .fountain script (or '-' to read stdin).")
    parser.add_argument(
        "--mode",
        choices=("kling", "seedance", "fountain"),
        default="kling",
        help="Target format: kling (4-Block), seedance (V8), or fountain (.fountain spec script).",
    )
    parser.add_argument("--max-duration", type=float, default=45.0, help="Provider clip ceiling in seconds (default: 45).")
    parser.add_argument("--chained", action="store_true", help="Kling: enforce Start Frame & End Frame anchor locks.")
    parser.add_argument("--allow-bgm", action="store_true", help="Allow generated BGM instead of enforcing BGM-off default.")
    parser.add_argument("--allow-fast-cuts", action="store_true", help="Skip cut-density pacing checks (for rapid montage).")
    parser.add_argument("--t2v", action="store_true", help="Seedance: pure Text-to-Video mode (forbids @Asset tags).")
    parser.add_argument(
        "--assets",
        help="Seedance: comma-separated list of exact selected asset names expected verbatim in [REFERENCE ANCHORS].",
    )
    parser.add_argument("--json", action="store_true", dest="as_json", help="Emit structured JSON report.")
    args = parser.parse_args(argv)

    try:
        text = sys.stdin.read() if str(args.prompt_file) == "-" else args.prompt_file.read_text(encoding="utf-8")
    except OSError as exc:
        print(f"ERROR: Cannot read input: {exc}", file=sys.stderr)
        return 1

    if args.mode == "kling":
        report = lint_kling(
            text,
            max_duration=args.max_duration,
            chained=args.chained,
            allow_bgm=args.allow_bgm,
            allow_fast_cuts=args.allow_fast_cuts,
        )
    elif args.mode == "fountain":
        report = lint_fountain(text)
    else:
        asset_list = [a.strip() for a in args.assets.split(",") if a.strip()] if args.assets else None
        report = lint_seedance(
            text,
            expected_assets=asset_list,
            t2v=args.t2v,
            allow_bgm=args.allow_bgm,
            max_duration=args.max_duration,
        )

    if args.as_json:
        print(
            json.dumps(
                {
                    "mode": report.mode,
                    "passed": report.passed,
                    "stats": report.stats,
                    "issues": [asdict(i) for i in report.issues],
                },
                indent=2,
            )
        )
    else:
        status = "PASS" if report.passed else "FAIL"
        print(f"[{status}] {report.mode.upper()} lint — stats: {report.stats}")
        for issue in report.issues:
            loc = f" (line {issue.line})" if issue.line else ""
            print(f"  {issue.severity} [{issue.code}]{loc}: {issue.message}")

    return 0 if report.passed else 1


if __name__ == "__main__":
    sys.exit(main())
