# Music Director (音乐编导) Skill v2.1

An end-to-end AI Agent Skill for commercial songwriting, arrangement design, hit-chart deconstruction, Douyin/TikTok short-video audio-visual sync, DAW track planning, model-aware AI music prompt engineering (Suno, ACE-Step, Udio, Mureka), and deterministic Python QA auditing.

## What's New in v2.1

- **Task Mode Routing**: Automatically scales effort to the user's intent (`Full Blueprint`, `Lyric Doctor`, `Prompt Engineer`, `Hit Deconstruction`, `QA Audit Only`) so quick edits stay concise.
- **Upgraded Deterministic Auditor (`scripts/song_audit.py` v2.1)**:
  - Multi-meter timing math (`--time-signature 4/4`, `3/4`, `6/8`) and 15–25s short-video Chorus hook-window checks.
  - Paired-section lyric symmetry checking (Verse 1 vs. Verse 2 character/syllable variance `<= +/-2`) and Chinese weak-particle (`的/了/着/呢/吗`) Chorus cadence detection.
  - Engine-aware Style Prompt character limits (`--engine suno-v5`, `suno-v4`, `ace-step`, `udio`, `mureka`), copyright phrase detection (`in the style of`, `模仿...唱腔`), and `--json` machine-readable output.
  - Strict argument validation plus positive and negative test coverage (`tests/test_song_audit.py`).
- **Mandarin AI Vocal Playbook & Vocal Range Matrix**: Practical bracket vs. parenthesis conventions, Chinese spacing/breathing control, polyphone (多音字) guardrails, and a commercial vocal comfort range & key selection table.
- **Standardized Deliverable Templates (`references/output-templates.md`)**: Copy-pasteable DAW arrangement tables, model-specific prompt blocks, and an evidence-calibrated 10-point QA scorecard.

## Highlights

- **Distilled GitHub Music-AI Engineering**: Synthesizes modular production passes, the 7-Element Style Prompt Formula, genre gravity-well escapes, 30–60s prompt adherence planning, copyright-safe acoustic translation, and DAW submix bus layouts.
- **Domestic & International Chart Matrix**: Built on pacing, harmonic, vocal-range, and instrumentation patterns across Billboard Hot 100, Spotify Global, QQ Music, NetEase Cloud Music, and Douyin Hot Charts (`4-5-3-6-2-5-1`, `I-V-vi-IV`, `6-4-1-5`, `1-6-4-5`, pentatonic Guofeng fusion, and 5-zone frequency allocation).
- **Short-Video Viral Sync & Derivatives**: Hook-First 3-second intro templates, Pre-Chorus Beat-4 Foley/SFX cut-point design, duet/youth-choir casting, and 1.15x Sped-Up / Lo-Fi derivative adaptation formulas.
- **Strict Lyric Craft & Deterministic QA**: Chinese 十三辙 structural rhyme switching, anti-倒字 prosody checks, English syllable discipline, AI-slop cliché filtering, an evidence-calibrated 10-point producer rubric, and a zero-dependency Python validator.

## Repository Structure

```text
music-director/
├── SKILL.md                                # Core 6-stage Music Director SOP + Task Mode Routing
├── README.md                               # Project documentation
├── LICENSE                                 # MIT License
├── references/
│   ├── github-distilled-workflows.md       # AI music prompting, Mandarin vocal tips & DAW workflows
│   ├── chart-arrangement-matrix.md         # Chart pacing, multi-meter math, chords, vocal range & EQ
│   ├── lyricism-and-qa-rubric.md           # Chinese/English lyric craft & evidence-calibrated 10-pt QA
│   └── output-templates.md                 # Standardized DAW/Prompt/QA templates & reference example
├── scripts/
│   └── song_audit.py                       # Zero-dependency multi-meter timing & QA CLI auditor
├── tests/
│   └── test_song_audit.py                  # Built-in unittest suite (zero external dependencies)
└── .github/workflows/
    └── ci.yml                              # Automated self-test & unit test workflow
```

## Quick Start

### Install as an Agent Skill

Clone this repository into your agent's skills directory (works with Antigravity / Gemini, Claude Code, Cursor, Codex, and other `SKILL.md`-compatible agents):

```bash
# Example: clone into your local workspace skills folder
git clone https://github.com/yangsongbaofu-dot/music-director.git .agent/skills/music-director
```

Then prompt naturally:

- **Full Blueprint**: `"帮我策划一首面向抖音热歌榜的冬日暖系 R&B 圣诞歌曲，输出完整编曲方案、歌词和 Suno 提示词，并做 10 分制监制质检。"`
- **Lyric Doctor**: `"帮我把这段副歌去一下 AI 味，检查有没有倒字或弱助词落尾。"`
- **Prompt Engineer**: `"把《XXX》的听感转译成无版权风险的 Suno v4 精简风格提示词（200 字符内）和 Exclude Styles。"`

### Run the Deterministic Timing & QA Auditor

```bash
# Run built-in positive & negative self-tests
python3 scripts/song_audit.py --self-test

# Run full unit test suite
python3 -m unittest discover -s tests -v

# Audit a 4/4 track with lyrics + Suno v5 prompt (JSON output available via --json)
python3 scripts/song_audit.py \
  --bpm 100 \
  --time-signature 4/4 \
  --sections "Intro:4,Verse1:8,PreChorus1:4,Chorus1:8,Verse2:8,PreChorus2:4,Chorus2:8,Bridge:8,FinalChorus:12,Outro:4" \
  --style-prompt "Warm Mandopop R&B, 100 BPM, uplifting cozy mood, celesta and Rhodes Mk1 electric piano, clear female Mandarin vocals, 2020s studio mix" \
  --engine suno-v5

# Audit a 3/4 waltz ballad with Suno v4 compact 200-char limit
python3 scripts/song_audit.py \
  --bpm 90 \
  --time-signature 3/4 \
  --sections "Intro:4,Verse1:8,Chorus1:8,Verse2:8,Chorus2:8,Bridge:8,FinalChorus:16,Outro:4" \
  --style-prompt "Intimate Mandopop waltz ballad, 90 BPM, warm felt piano, cello, breathy female vocal, 2020s mix" \
  --engine suno-v4 \
  --json
```

### Sample End-to-End Output Preview

See [`references/output-templates.md`](references/output-templates.md) for the complete copy-pasteable Production Bible table, Suno / ACE-Step / Udio / Mureka prompt blocks, and an evidence-calibrated `9.0/10` QA scorecard example.

## License

MIT License. See [LICENSE](LICENSE) for details.
