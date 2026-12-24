# Music Director (音乐编导) Skill v2.0

An end-to-end AI Agent Skill for commercial songwriting, arrangement design, hit-chart deconstruction, Douyin/TikTok short-video audio-visual sync, DAW track planning, and model-aware AI music prompt engineering (Suno, ACE-Step, Udio, Mureka).

## Highlights

- **Distilled GitHub Music-AI Engineering**: Synthesizes modular production passes, the 7-Element Style Prompt Formula, genre gravity-well escapes, 30-60s prompt adherence planning, copyright-safe acoustic translation, and DAW submix bus layouts.
- **Domestic & International Chart Matrix**: Built on pacing, harmonic, and instrumentation patterns across Billboard Hot 100, Spotify Global, QQ Music, NetEase Cloud Music, and Douyin Hot Charts (`4-5-3-6-2-5-1`, `I-V-vi-IV`, `6-4-1-5`, `1-6-4-5`, pentatonic Guofeng fusion, and 5-zone frequency allocation).
- **Short-Video Viral Sync & Derivatives**: Hook-First 3-second intro templates, Pre-Chorus Beat-4 Foley/SFX cut-point design, duet/youth-choir casting, and 1.15x Sped-Up / Lo-Fi derivative adaptation formulas.
- **Strict Lyric Craft & Deterministic QA**: Chinese 十三辙 structural rhyme switching, anti-倒字 prosody checks, English syllable discipline, AI-slop cliché filtering, a 10-point producer rubric, and an executable Python validator (`scripts/song_audit.py`).

## Repository Structure

```text
music-director/
├── SKILL.md                                # Core 6-stage Music Director SOP
├── README.md                               # Project documentation
├── LICENSE                                 # MIT License
├── references/
│   ├── github-distilled-workflows.md       # AI music prompting & DAW workflows
│   ├── chart-arrangement-matrix.md         # Chart pacing, chords, sync & EQ matrix
│   └── lyricism-and-qa-rubric.md           # Chinese/English lyric craft & 10-pt QA
└── scripts/
    └── song_audit.py                       # Zero-dependency timing & QA CLI auditor
```

## Quick Start

### Use as an Agent Skill

Install or import the `music-director` directory into any skill-compatible AI agent (Gemini, Claude Code, Cursor, Codex, etc.), then prompt naturally:

> "帮我策划一首面向抖音热歌榜的冬日暖系 R&B 圣诞歌曲，输出完整编曲方案、歌词和 Suno 提示词，并做 10 分制监制质检。"

### Run the Deterministic Timing & QA Auditor

```bash
python3 scripts/song_audit.py --self-test
```

```bash
python3 scripts/song_audit.py \
  --bpm 100 \
  --sections "Intro:4,Verse1:8,PreChorus1:4,Chorus1:8,Verse2:8,PreChorus2:4,Chorus2:8,Bridge:8,FinalChorus:12,Outro:4" \
  --style-prompt "Warm Mandopop R&B, 100 BPM, uplifting cozy mood, celesta and Rhodes electric piano, clear female vocals, 2020s studio mix"
```

## License

MIT License. See [LICENSE](LICENSE) for details.
