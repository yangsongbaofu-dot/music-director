#!/usr/bin/env python3
"""Deterministic song timing, lyric craft, copyright-safety, and prompt-trap auditor for Music Director v2.1.

Usage:
    python3 scripts/song_audit.py --bpm 100 --time-signature 4/4 \
        --sections "Intro:4,Verse1:8,PreChorus1:4,Chorus1:8,Verse2:8,PreChorus2:4,Chorus2:8,Bridge:8,FinalChorus:12,Outro:4"
    python3 scripts/song_audit.py --lyrics-file song.txt --style-prompt "Warm Mandopop R&B, 100 BPM..." --engine suno-v5
    python3 scripts/song_audit.py --lyrics-file song.txt --json
    python3 scripts/song_audit.py --self-test
"""

import argparse
import json
import re
import sys
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Dict, List, Optional, Tuple

VERSION = "2.1.0"

CHINESE_CLICHES = [
    "霓虹闪烁",
    "撕心裂肺",
    "繁星点点",
    "岁月静好",
    "孤独的灵魂",
    "命运的齿轮",
    "破碎的心",
    "在黑夜中迷失",
    "化作尘埃",
    "永不褪色",
    "漫天飞舞的雪花",
    "星辰大海",
]

ENGLISH_CLICHES = [
    "neon lights",
    "shadows dancing",
    "whispers in the night",
    "echoes in the dark",
    "chasing ghosts",
    "shattered glass",
    "burning bright",
    "symphony of scars",
    "tangled web",
    "rise from the ashes",
    "painted skies",
    "velvet night",
]

CHINESE_WEAK_PARTICLES = ("的", "了", "着", "呢", "吗")

COPYRIGHT_PROMPT_PATTERNS = [
    (re.compile(r"\bin\s+the\s+style\s+of\b", re.IGNORECASE), "in the style of"),
    (re.compile(r"\bsounds?\s+like\b", re.IGNORECASE), "sounds like"),
    (re.compile(r"\btype\s+beat\b", re.IGNORECASE), "type beat"),
    (re.compile(r"\bstyle\s+of\s+[A-Z]", re.IGNORECASE), "style of <Artist>"),
    (re.compile(r"模仿.{1,12}(唱腔|风格|声音)"), "模仿艺人唱腔/风格"),
    (re.compile(r"(类似|像).{1,12}(的歌|风格|唱腔)"), "类似艺人风格"),
]

ALLOWED_CAPS_WORDS = {
    "BPM",
    "EDM",
    "LOFI",
    "MIDI",
    "ASMR",
    "BGVS",
    "BGV",
    "DAW",
    "DAWS",
    "OST",
    "SFX",
    "TRAP",
    "JAZZ",
    "SOUL",
    "FOLK",
    "ROCK",
    "PUNK",
    "FUNK",
    "KPOP",
    "CPOP",
    "JPOP",
    "HIFI",
    "LIVE",
    "MONO",
    "SYNTH",
    "BASS",
    "DRUM",
    "DRUMS",
    "STEREO",
    "REVERB",
    "CHILL",
}

ENGINE_CHAR_LIMITS = {
    "suno-v5": 1000,
    "suno-v4": 200,
    "ace-step": 500,
    "udio": 500,
    "mureka": 500,
}

CJK_RE = re.compile(r"[\u4e00-\u9fff]")
PAREN_ADLIB_RE = re.compile(r"(\([^)]*\)|（[^）]*）)")
TRAILING_PUNCT_RE = re.compile(r"[\s，。！？、；：,.!?;:~～—\-…\"'“”‘’]+$")
SECTION_HEADER_RE = re.compile(r"^\s*\[([^\]]+)\]\s*$")


@dataclass
class Finding:
    severity: str  # "CRITICAL" or "SUGGESTED"
    category: str  # "timing", "lyrics", "style_prompt"
    message: str

    def format_line(self) -> str:
        return f"[{self.severity}] ({self.category}) {self.message}"


def parse_time_signature(ts: str) -> Tuple[int, int, float]:
    """Parse a meter string like '4/4', '3/4', '6/8' into (num, den, quarter_beats_per_bar)."""
    match = re.fullmatch(r"\s*(\d+)\s*/\s*(\d+)\s*", ts)
    if not match:
        raise ValueError(f"Invalid time signature '{ts}'. Expected format like 4/4, 3/4, or 6/8.")
    num = int(match.group(1))
    den = int(match.group(2))
    if num <= 0 or den not in {2, 4, 8, 16}:
        raise ValueError(f"Unsupported time signature '{ts}'. Denominator must be 2, 4, 8, or 16.")
    quarter_beats_per_bar = num * (4.0 / den)
    return num, den, quarter_beats_per_bar


def parse_sections(spec: str) -> List[Tuple[str, int]]:
    sections: List[Tuple[str, int]] = []
    for item in spec.split(","):
        item = item.strip()
        if not item:
            continue
        if ":" not in item:
            raise ValueError(f"Invalid section entry '{item}'. Expected Name:Bars.")
        name, bars_str = item.split(":", 1)
        name = name.strip()
        if not name:
            raise ValueError(f"Empty section name in '{item}'.")
        bars = int(bars_str.strip())
        if bars <= 0:
            raise ValueError(f"Bars must be positive for section '{name}'.")
        sections.append((name, bars))
    if not sections:
        raise ValueError("Sections specification cannot be empty.")
    return sections


def audit_timing(
    bpm: float,
    sections: List[Tuple[str, int]],
    time_signature: str = "4/4",
    quiet: bool = False,
) -> Tuple[List[Finding], Dict[str, object]]:
    if bpm <= 0:
        raise ValueError(f"BPM must be positive, got {bpm}.")
    _, _, quarter_beats_per_bar = parse_time_signature(time_signature)
    sec_per_bar = quarter_beats_per_bar * 60.0 / bpm

    findings: List[Finding] = []
    elapsed = 0.0
    intro_sec: Optional[float] = None
    first_chorus_start: Optional[float] = None
    chorus_durations: List[Tuple[str, float]] = []
    timeline: List[Dict[str, object]] = []

    if not quiet:
        print(f"=== Timing Audit ({bpm:.1f} BPM, {time_signature}, {sec_per_bar:.2f}s/bar) ===")

    for name, bars in sections:
        dur = bars * sec_per_bar
        start = elapsed
        end = elapsed + dur
        timeline.append(
            {
                "name": name,
                "bars": bars,
                "start_sec": round(start, 2),
                "end_sec": round(end, 2),
                "duration_sec": round(dur, 2),
            }
        )
        if not quiet:
            print(f"  {name:<16} | {bars:>2} bars | {start:5.1f}s - {end:5.1f}s ({dur:4.1f}s)")
        lower = name.lower()
        if intro_sec is None and "intro" in lower:
            intro_sec = dur
        if "chorus" in lower and "pre" not in lower:
            if first_chorus_start is None:
                first_chorus_start = start
            chorus_durations.append((name, dur))
        elapsed = end

    mins = int(elapsed // 60)
    secs = elapsed % 60
    if not quiet:
        print(f"Total Duration: {mins}:{secs:04.1f} ({elapsed:.1f}s)")

    if intro_sec is not None and intro_sec > 12.0:
        findings.append(
            Finding(
                "SUGGESTED",
                "timing",
                f"Intro is {intro_sec:.1f}s (>10-12s). Trim to 2-4 bars for streaming/short-video retention.",
            )
        )
    if first_chorus_start is not None and first_chorus_start > 60.0:
        findings.append(
            Finding(
                "CRITICAL",
                "timing",
                f"First Chorus arrives at {first_chorus_start:.1f}s (>60s). Tighten Verse/Pre-Chorus.",
            )
        )
    if chorus_durations:
        has_short_video_window = any(14.0 <= dur <= 28.0 for _, dur in chorus_durations)
        if not has_short_video_window:
            sample_name, sample_dur = chorus_durations[0]
            findings.append(
                Finding(
                    "SUGGESTED",
                    "timing",
                    f"No Chorus lands in the 15-25s short-video hook window (e.g., {sample_name} is {sample_dur:.1f}s).",
                )
            )
    if elapsed < 120.0 or elapsed > 240.0:
        findings.append(
            Finding(
                "SUGGESTED",
                "timing",
                f"Total duration is {elapsed:.1f}s (outside typical 2:15-3:30 commercial sweet spot).",
            )
        )

    summary: Dict[str, object] = {
        "bpm": bpm,
        "time_signature": time_signature,
        "sec_per_bar": round(sec_per_bar, 3),
        "total_duration_sec": round(elapsed, 2),
        "first_chorus_start_sec": round(first_chorus_start, 2) if first_chorus_start is not None else None,
        "sections": timeline,
    }
    return findings, summary


def _estimate_english_syllables(line: str) -> int:
    words = re.findall(r"[A-Za-z']+", line.lower())
    total = 0
    for word in words:
        cleaned = re.sub(r"[^a-z]", "", word)
        if not cleaned:
            continue
        if len(cleaned) <= 3:
            total += 1
            continue
        cleaned = re.sub(r"(?:[^laeiouy]es|ed|[^laeiouy]e)$", "", cleaned)
        cleaned = re.sub(r"^y", "", cleaned)
        groups = re.findall(r"[aeiouy]{1,2}", cleaned)
        total += max(1, len(groups))
    return total


def _count_lyric_units(line: str) -> Tuple[str, int]:
    stripped = PAREN_ADLIB_RE.sub("", line).strip()
    cjk_count = len(CJK_RE.findall(stripped))
    if cjk_count > 0:
        return "zh", cjk_count
    return "en", _estimate_english_syllables(stripped)


def _split_lyric_sections(text: str) -> List[Tuple[str, List[str]]]:
    sections: List[Tuple[str, List[str]]] = []
    current_name = "Unlabeled"
    current_lines: List[str] = []

    for raw_line in text.splitlines():
        line = raw_line.strip()
        if not line:
            continue
        header_match = SECTION_HEADER_RE.match(line)
        if header_match:
            if current_lines:
                sections.append((current_name, current_lines))
                current_lines = []
            current_name = header_match.group(1).strip()
            continue
        # Ignore standalone stage/SFX cue lines wrapped completely in parentheses or brackets
        if line.startswith("[") and line.endswith("]"):
            continue
        cleaned = PAREN_ADLIB_RE.sub("", line).strip()
        if cleaned:
            current_lines.append(line)

    if current_lines:
        sections.append((current_name, current_lines))
    return sections


def _normalize_section_group(header: str) -> Optional[Tuple[str, str]]:
    """Map '[Verse 1 - intimate]' -> ('verse', '1') for paired-section symmetry checks."""
    head = header.split("-", 1)[0].split(":", 1)[0].strip().lower()
    m = re.match(r"^(pre[-\s]?chorus|verse|chorus)\s*(\d+)$", head)
    if not m:
        return None
    kind = m.group(1).replace(" ", "").replace("-", "")
    return kind, m.group(2)


def audit_lyrics(text: str) -> List[Finding]:
    findings: List[Finding] = []
    lower = text.lower()

    for phrase in CHINESE_CLICHES:
        if phrase in text:
            findings.append(
                Finding("SUGGESTED", "lyrics", f"Chinese AI-slop cliché detected: '{phrase}'. Replace with concrete imagery.")
            )
    for phrase in ENGLISH_CLICHES:
        if phrase in lower:
            findings.append(
                Finding("SUGGESTED", "lyrics", f"English AI-slop cliché detected: '{phrase}'. Replace with concrete imagery.")
            )

    if not re.search(r"\[[^\]]*chorus[^\]]*\]", lower):
        findings.append(Finding("CRITICAL", "lyrics", "No [Chorus] section meta-tag found in lyrics."))

    sections = _split_lyric_sections(text)

    # Check Chinese weak particles landing at end of Chorus lines
    for header, lines in sections:
        h_lower = header.lower()
        if "chorus" in h_lower and "pre" not in h_lower:
            for idx, line in enumerate(lines, start=1):
                core = TRAILING_PUNCT_RE.sub("", PAREN_ADLIB_RE.sub("", line).strip())
                if core and CJK_RE.search(core) and core.endswith(CHINESE_WEAK_PARTICLES):
                    findings.append(
                        Finding(
                            "SUGGESTED",
                            "lyrics",
                            f"[{header}] line {idx} ends with weak particle '{core[-1]}' ('{core}'). Avoid sustaining weak particles on Chorus cadences.",
                        )
                    )

    # Check paired section symmetry (Verse 1 vs Verse 2, PreChorus 1 vs PreChorus 2, Chorus 1 vs Chorus 2)
    grouped: Dict[str, List[Tuple[str, List[str]]]] = {}
    for header, lines in sections:
        key = _normalize_section_group(header)
        if key:
            kind, _ = key
            grouped.setdefault(kind, []).append((header, lines))

    for kind, entries in grouped.items():
        if len(entries) < 2:
            continue
        first_header, first_lines = entries[0]
        second_header, second_lines = entries[1]
        pair_count = min(len(first_lines), len(second_lines))
        for i in range(pair_count):
            lang1, cnt1 = _count_lyric_units(first_lines[i])
            lang2, cnt2 = _count_lyric_units(second_lines[i])
            if lang1 == lang2 and cnt1 > 0 and cnt2 > 0 and abs(cnt1 - cnt2) > 2:
                unit_label = "chars" if lang1 == "zh" else "syllables"
                findings.append(
                    Finding(
                        "SUGGESTED",
                        "lyrics",
                        f"Symmetry drift in {kind} line {i + 1}: [{first_header}] has {cnt1} {unit_label} vs [{second_header}] {cnt2} {unit_label} (variance > +/-2).",
                    )
                )

    return findings


def audit_style_prompt(prompt: str, engine: str = "suno-v5") -> List[Finding]:
    findings: List[Finding] = []
    limit = ENGINE_CHAR_LIMITS.get(engine, 1000)
    if len(prompt) > limit:
        findings.append(
            Finding(
                "CRITICAL",
                "style_prompt",
                f"Style prompt is {len(prompt)} chars (>{limit} char limit for {engine}).",
            )
        )
    if '"' in prompt or "“" in prompt or "”" in prompt:
        findings.append(
            Finding(
                "CRITICAL",
                "style_prompt",
                "Quoted phrases detected in Style Prompt (may trigger AI singing-prompt trap).",
            )
        )

    for pattern, label in COPYRIGHT_PROMPT_PATTERNS:
        if pattern.search(prompt):
            findings.append(
                Finding(
                    "CRITICAL",
                    "style_prompt",
                    f"Possible artist/copyright reference phrase detected ('{label}'). Translate reference tracks into objective acoustic traits.",
                )
            )

    all_caps_words = [
        w for w in re.findall(r"\b[A-Z]{4,}\b", prompt) if w not in ALLOWED_CAPS_WORDS
    ]
    if all_caps_words:
        findings.append(
            Finding(
                "SUGGESTED",
                "style_prompt",
                f"ALL CAPS words in Style Prompt {all_caps_words} may trigger unintended singing.",
            )
        )

    if len(prompt.strip()) > 0 and not re.search(r"\b\d{2,3}\s*bpm\b", prompt, re.IGNORECASE):
        findings.append(
            Finding(
                "SUGGESTED",
                "style_prompt",
                "No explicit BPM found in Style Prompt (7-Element Formula recommends specifying tempo, e.g., '100 BPM').",
            )
        )

    return findings


def run_self_test() -> int:
    # 1. Positive 4/4 case (expect 0 findings)
    sections = parse_sections(
        "Intro:4,Verse1:8,PreChorus1:4,Chorus1:8,Verse2:8,PreChorus2:4,Chorus2:8,Bridge:8,FinalChorus:12,Outro:4"
    )
    findings, timing = audit_timing(100.0, sections, time_signature="4/4")
    findings += audit_lyrics(
        "[Intro]\n零点准时下雪吧\n"
        "[Verse 1]\n便利店热可可冒着白气\n玻璃窗映出你微笑侧影\n"
        "[Verse 2]\n旧围巾还留着橘子香气\n路灯下脚步声慢慢靠近\n"
        "[Chorus]\n把旧的烦恼全融化\n让暖风吹进这冬夜啊"
    )
    findings += audit_style_prompt(
        "Warm Mandopop R&B, 100 BPM, uplifting cozy mood, celesta and Rhodes Mk1 electric piano, clear female vocals, 2020s studio mix, crisp stereo BGVS",
        engine="suno-v5",
    )
    if findings:
        print("Self-test unexpected findings on clean fixture:", [f.format_line() for f in findings])
        return 1
    assert timing["total_duration_sec"] == 163.2

    # 2. Positive 3/4 waltz meter check
    waltz_findings, waltz_timing = audit_timing(
        90.0,
        parse_sections("Intro:4,Verse1:8,Chorus1:8,Verse2:8,Chorus2:8,Bridge:8,FinalChorus:16,Outro:4"),
        time_signature="3/4",
        quiet=True,
    )
    if waltz_timing["sec_per_bar"] != 2.0 or any(f.severity == "CRITICAL" for f in waltz_findings):
        print("Self-test failed 3/4 meter check:", waltz_timing, [f.format_line() for f in waltz_findings])
        return 1

    # 3. Negative checks (must catch CRITICAL and SUGGESTED issues)
    bad_timing, _ = audit_timing(75.0, parse_sections("Intro:8,Verse1:16,Chorus1:8,Outro:4"), quiet=True)
    assert any(f.severity == "CRITICAL" and "First Chorus" in f.message for f in bad_timing)

    bad_lyrics = audit_lyrics(
        "[Verse 1]\n霓虹闪烁的街头\n[Verse 2]\n我在寒冷的风里走了整整十条街还是找不到方向\n[Chorus]\n这是我一直想说的"
    )
    assert any("霓虹闪烁" in f.message for f in bad_lyrics)
    assert any("Symmetry drift" in f.message for f in bad_lyrics)
    assert any("weak particle" in f.message for f in bad_lyrics)

    no_chorus = audit_lyrics("[Verse 1]\nJust a quiet morning cup of tea")
    assert any(f.severity == "CRITICAL" and "No [Chorus]" in f.message for f in no_chorus)

    bad_prompt = audit_style_prompt(
        'Pop ballad in the style of Taylor Swift, "FOREVER TONIGHT" ' + ("x" * 210),
        engine="suno-v4",
    )
    assert any(f.severity == "CRITICAL" and ">200" in f.message for f in bad_prompt)
    assert any(f.severity == "CRITICAL" and "Quoted phrases" in f.message for f in bad_prompt)
    assert any(f.severity == "CRITICAL" and "copyright" in f.message.lower() for f in bad_prompt)
    assert any("ALL CAPS" in f.message for f in bad_prompt)

    print("Self-test PASSED: positive (4/4 & 3/4) and negative assertions all succeeded.")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description=f"Music Director v{VERSION} deterministic song auditor.")
    parser.add_argument("--bpm", type=float, help="Song tempo in BPM.")
    parser.add_argument(
        "--time-signature",
        type=str,
        default="4/4",
        help="Time signature (e.g., 4/4, 3/4, 6/8). Default: 4/4.",
    )
    parser.add_argument("--sections", type=str, help="Comma-separated Name:Bars list.")
    parser.add_argument("--lyrics-file", type=Path, help="Path to lyrics text file.")
    parser.add_argument("--style-prompt", type=str, help="AI music Style Prompt string to audit.")
    parser.add_argument(
        "--engine",
        type=str,
        choices=sorted(ENGINE_CHAR_LIMITS.keys()),
        default="suno-v5",
        help="Target AI music engine for Style Prompt character limits. Default: suno-v5.",
    )
    parser.add_argument("--json", action="store_true", dest="json_output", help="Emit machine-readable JSON output.")
    parser.add_argument("--self-test", action="store_true", help="Run built-in positive and negative self-tests.")
    args = parser.parse_args()

    if args.self_test:
        return run_self_test()

    if bool(args.bpm is not None) != bool(args.sections):
        parser.error("--bpm and --sections must be provided together.")

    if args.bpm is None and args.lyrics_file is None and args.style_prompt is None:
        parser.error("Provide at least one audit input (--bpm + --sections, --lyrics-file, or --style-prompt), or use --self-test.")

    findings: List[Finding] = []
    timing_summary: Optional[Dict[str, object]] = None

    try:
        if args.bpm is not None and args.sections:
            t_findings, timing_summary = audit_timing(
                args.bpm,
                parse_sections(args.sections),
                time_signature=args.time_signature,
                quiet=args.json_output,
            )
            findings.extend(t_findings)
        if args.lyrics_file:
            findings.extend(audit_lyrics(args.lyrics_file.read_text(encoding="utf-8")))
        if args.style_prompt is not None:
            findings.extend(audit_style_prompt(args.style_prompt, engine=args.engine))
    except (ValueError, OSError) as exc:
        if args.json_output:
            print(json.dumps({"version": VERSION, "error": str(exc)}, ensure_ascii=False, indent=2))
        else:
            print(f"Error: {exc}", file=sys.stderr)
        return 2

    critical_count = sum(1 for f in findings if f.severity == "CRITICAL")
    suggested_count = sum(1 for f in findings if f.severity == "SUGGESTED")

    if args.json_output:
        payload = {
            "version": VERSION,
            "passed": critical_count == 0,
            "critical_count": critical_count,
            "suggested_count": suggested_count,
            "timing": timing_summary,
            "findings": [asdict(f) for f in findings],
        }
        print(json.dumps(payload, ensure_ascii=False, indent=2))
        return 1 if critical_count > 0 else 0

    print("\n=== QA Audit Summary ===")
    if not findings:
        print("PASS: No CRITICAL or SUGGESTED issues detected.")
        return 0
    for f in findings:
        print(f"  - {f.format_line()}")
    return 1 if critical_count > 0 else 0


if __name__ == "__main__":
    sys.exit(main())
