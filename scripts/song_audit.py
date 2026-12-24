#!/usr/bin/env python3
"""Deterministic song timing, AI-slop cliché, and prompt-trap auditor for Music Director v2.0.

Usage:
    python3 scripts/song_audit.py --bpm 100 --sections "Intro:4,Verse1:8,PreChorus1:4,Chorus1:8,Verse2:8,PreChorus2:4,Chorus2:8,Bridge:8,FinalChorus:12,Outro:4"
    python3 scripts/song_audit.py --lyrics-file song.txt --style-prompt "Warm Mandopop R&B, 100 BPM..."
    python3 scripts/song_audit.py --self-test
"""

import argparse
import re
import sys
from pathlib import Path
from typing import List, Tuple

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


def parse_sections(spec: str) -> List[Tuple[str, int]]:
    sections: List[Tuple[str, int]] = []
    for item in spec.split(","):
        item = item.strip()
        if not item:
            continue
        if ":" not in item:
            raise ValueError(f"Invalid section entry '{item}'. Expected Name:Bars.")
        name, bars_str = item.split(":", 1)
        bars = int(bars_str.strip())
        if bars <= 0:
            raise ValueError(f"Bars must be positive for section '{name}'.")
        sections.append((name.strip(), bars))
    return sections


def audit_timing(bpm: float, sections: List[Tuple[str, int]]) -> List[str]:
    findings: List[str] = []
    sec_per_bar = 240.0 / bpm
    elapsed = 0.0
    intro_sec = None
    first_chorus_start = None

    print(f"=== Timing Audit ({bpm:.1f} BPM, 4/4, {sec_per_bar:.2f}s/bar) ===")
    for name, bars in sections:
        dur = bars * sec_per_bar
        start = elapsed
        end = elapsed + dur
        print(f"  {name:<16} | {bars:>2} bars | {start:5.1f}s - {end:5.1f}s ({dur:4.1f}s)")
        lower = name.lower()
        if intro_sec is None and "intro" in lower:
            intro_sec = dur
        if first_chorus_start is None and "chorus" in lower and "pre" not in lower:
            first_chorus_start = start
        elapsed = end

    mins = int(elapsed // 60)
    secs = elapsed % 60
    print(f"Total Duration: {mins}:{secs:04.1f} ({elapsed:.1f}s)")

    if intro_sec is not None and intro_sec > 12.0:
        findings.append(f"[SUGGESTED] Intro is {intro_sec:.1f}s (>10-12s). Trim to 2-4 bars for streaming/short-video retention.")
    if first_chorus_start is not None and first_chorus_start > 60.0:
        findings.append(f"[CRITICAL] First Chorus arrives at {first_chorus_start:.1f}s (>60s). Tighten Verse/Pre-Chorus.")
    if elapsed < 120.0 or elapsed > 240.0:
        findings.append(f"[SUGGESTED] Total duration is {elapsed:.1f}s (outside typical 2:15-3:30 commercial sweet spot).")
    return findings


def audit_lyrics(text: str) -> List[str]:
    findings: List[str] = []
    lower = text.lower()
    for phrase in CHINESE_CLICHES:
        if phrase in text:
            findings.append(f"[SUGGESTED] Chinese AI-slop cliché detected: '{phrase}'. Replace with concrete imagery.")
    for phrase in ENGLISH_CLICHES:
        if phrase in lower:
            findings.append(f"[SUGGESTED] English AI-slop cliché detected: '{phrase}'. Replace with concrete imagery.")
    if not re.search(r"\[.*chorus.*\]", lower):
        findings.append("[CRITICAL] No [Chorus] section meta-tag found in lyrics.")
    return findings


def audit_style_prompt(prompt: str) -> List[str]:
    findings: List[str] = []
    if len(prompt) > 1000:
        findings.append(f"[CRITICAL] Style prompt is {len(prompt)} chars (>1000 char Suno limit).")
    if '"' in prompt or "“" in prompt or "”" in prompt:
        findings.append("[CRITICAL] Quoted phrases detected in Style Prompt (may trigger AI singing-prompt trap).")
    all_caps_words = [w for w in re.findall(r"\b[A-Z]{4,}\b", prompt) if w not in {"BPM", "EDM", "R&B", "LOFI", "MIDI"}]
    if all_caps_words:
        findings.append(f"[SUGGESTED] ALL CAPS words in Style Prompt {all_caps_words} may trigger unintended singing.")
    return findings


def run_self_test() -> int:
    sections = parse_sections(
        "Intro:4,Verse1:8,PreChorus1:4,Chorus1:8,Verse2:8,PreChorus2:4,Chorus2:8,Bridge:8,FinalChorus:12,Outro:4"
    )
    findings = audit_timing(100.0, sections)
    findings += audit_lyrics("[Intro]\n零点准时下雪吧\n[Chorus]\n把旧的烦恼全融化")
    findings += audit_style_prompt(
        "Warm Mandopop R&B, 100 BPM, uplifting cozy mood, celesta and Rhodes electric piano, clear female vocals, 2020s studio mix"
    )
    if findings:
        print("Self-test unexpected findings:", findings)
        return 1
    print("Self-test PASSED: 0 issues detected.")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Music Director v2.0 deterministic song auditor.")
    parser.add_argument("--bpm", type=float, help="Song tempo in BPM (4/4 time).")
    parser.add_argument("--sections", type=str, help="Comma-separated Name:Bars list.")
    parser.add_argument("--lyrics-file", type=Path, help="Path to lyrics text file.")
    parser.add_argument("--style-prompt", type=str, help="AI music Style Prompt string to audit.")
    parser.add_argument("--self-test", action="store_true", help="Run built-in self-test.")
    args = parser.parse_args()

    if args.self_test:
        return run_self_test()

    findings: List[str] = []
    if args.bpm and args.sections:
        findings.extend(audit_timing(args.bpm, parse_sections(args.sections)))
    if args.lyrics_file:
        findings.extend(audit_lyrics(args.lyrics_file.read_text(encoding="utf-8")))
    if args.style_prompt:
        findings.extend(audit_style_prompt(args.style_prompt))

    print("\n=== QA Audit Summary ===")
    if not findings:
        print("PASS: No CRITICAL or SUGGESTED issues detected.")
        return 0
    for f in findings:
        print(f"  - {f}")
    return 1 if any(f.startswith("[CRITICAL]") for f in findings) else 0


if __name__ == "__main__":
    sys.exit(main())
