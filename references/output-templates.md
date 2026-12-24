# Standardized Output Templates & Sample Deliverable (v2.1)

Use these copy-paste-ready output contracts in Step 5 and Step 6 so deliverables remain consistent across LLMs and immediately usable in DAWs or AI music engines.

---

## 1. Production Bible & DAW Arrangement Table Template

```markdown
### Song Metadata
- **Title**: <Title>
- **Target Platform**: <Douyin Short-Video + Streaming / Streaming Full / OST>
- **Genre & Mood**: <Sub-genre>, <Mood Arc>
- **Key & Vocal Range**: <e.g., G Major | Female Lead A3–D5 (Chorus peak D5)>
- **Tempo & Meter**: <e.g., 100 BPM | 4/4 (2.40s/bar)>
- **Estimated Duration**: <e.g., 2:43 (68 bars)>
- **Core Hook Window**: <e.g., Chorus 1, 0:38.4–0:57.6 (19.2s)>
- **Derivative Cuts**: <e.g., 1.15x Sped-Up (115 BPM) / Late-Night Lo-Fi (82 BPM)>

### Section-by-Section Arrangement Table
| Section | Bars | Time | Chords (Roman / Key) | Dynamics | Active Stems & Frequency Roles | SFX / Sync Cue |
| :--- | :---: | :---: | :--- | :---: | :--- | :--- |
| Intro (Hook Teaser) | 4 | 0:00.0–0:09.6 | I–vi–IV–V (G–Em–C–D) | mp | Celesta motif (High-Mid), felt Rhodes chords (Low-Mid), intimate lead vocal | Soft winter wind swell |
| Verse 1 | 8 | 0:09.6–0:28.8 | I–vi–IV–V | mp | Rhodes Mk1, muted fingerstyle bass (Low), soft brushed shaker (Air) | None |
| Pre-Chorus 1 | 4 | 0:28.8–0:38.4 | ii7–iii7–IV–V9sus4 | mf -> drop | Rising synth pad, tight rimshot build; full drum dropout on bar 4 beat 4 | **Light-switch click** on bar 4 beat 4 |
| Chorus 1 | 8 | 0:38.4–0:57.6 | IV–V–iii–vi–ii–V–I | f | Full R&B kick + round bass, wide strings, sleigh bells, doubled lead + 3rd harmony | Beat-1 bright reveal hit |
```

---

## 2. Copy-Paste AI Music Engine Prompt Templates

### A. Suno (v4.5 / v5 / v6 — Style Prompt <= 1000 chars)

```text
[Style Prompt]
<GENRE>, <BPM> BPM, <MOOD>, <PRIMARY INSTRUMENTS WITH ARTICULATION>, <VOCAL GENDER/TIMBRE/LANGUAGE>, <ERA>, <PRODUCTION/MIX TEXTURE>

[Exclude Styles]
<3-6 concrete unwanted defaults, e.g., generic EDM drop, heavy autotune, distorted metal guitar, church organ>

[Lyrics]
[Intro - stripped celesta and warm intimate female vocal]
...
[Pre-Chorus - rising percussion, bar-4 beat-4 drum dropout]
...
[Chorus - full bouncy R&B groove, wide stereo harmonies, bright bells]
... (ooh, warm winter light)
```

### B. Suno Compact (v3.5 / v4 — Style Prompt <= 200 chars)

```text
[Style Prompt (<=200 chars)]
Warm Mandopop R&B, 100 BPM, cozy uplifting, celesta, Rhodes Mk1, bouncy kick, breathy female Mandarin vocal, 2020s crisp mix
```

### C. ACE-Step (Open-Source Local Model)

```text
[Tags]
mandopop, contemporary r&b, 100 bpm, cozy uplifting, celesta, rhodes electric piano, clean bass, female mandarin vocal, studio mix

[Duration]
163

[Mode]
full / repaint (or only_lyrics for vocal re-take)

[Lyrics]
[intro]
...
[verse]
...
[chorus]
...
```

### D. Udio / Mureka (30s Extension Chunk Format)

```text
[Tags]
Mandopop R&B, Female Vocal, Warm Cozy, 100 BPM, Rhodes Electric Piano, Celesta, Crisp Modern Mix

[Chunk 1 (0:00–0:30): Intro + Verse 1]
...
[Chunk 2 (0:30–1:00): Pre-Chorus + Chorus 1]
[Instrumental Break - 1-beat light-switch click dropout]
...
```

---

## 3. Evidence-Backed 10-Point Producer QA Scorecard Template

> **Calibration Rule**: Do NOT award `2/2` on any dimension without citing concrete, verifiable evidence from the draft or `song_audit.py` output. Never default to inflated `9.5/10` scores. Fix every `CRITICAL` finding before printing the final scorecard.

```markdown
### Producer QA Audit Report (`X.X / 10`)

**Deterministic Script Verification (`song_audit.py`)**:
- Command: `python3 scripts/song_audit.py --bpm ... --time-signature ... --sections ... --lyrics-file ... --style-prompt ... --engine ...`
- Result: `PASS (0 CRITICAL, N SUGGESTED)` — First Chorus at `XX.Xs`, Total Duration `M:SS.s`.

| Dimension | Score | Concrete Evidence Cited |
| :--- | :---: | :--- |
| 1. Structure & Pacing | X/2 | Intro `9.6s` (<=10s), Chorus 1 at `38.4s` (<=60s), Chorus hook `19.2s` (in 15–25s window). |
| 2. Harmony & Arrangement | X/2 | Uses `4-5-3-6-2-5-1` with `V9sus4` pre-chorus lift; all 5 EQ zones allocated without vocal clash. |
| 3. Lyric Prosody & Originality | X/2 | Verse 1/2 line variance <= +/-1 char; 十三辙 shift (`人辰 -> 发花`); 0 AI-slop hits; 0 weak-particle Chorus endings. |
| 4. Production / Prompt Executability | X/2 | Follows 7-Element Formula (`134 chars`), includes `Exclude Styles`, 0 quotes/ALL CAPS traps. |
| 5. Copyright & Platform Safety | X/2 | 0 artist/brand/song names in prompt; reference acoustic traits translated cleanly. |

**Remaining Action Items**:
- `CRITICAL`: None (all resolved before delivery).
- `SUGGESTED`: <e.g., Add a subtle guitar harmonic counter-melody on Verse 2 bar 5 to deepen dynamic lift.>
- `OPTIONAL`: <e.g., Export a 115 BPM 1.15x Sped-Up cut for Douyin outfit-change edits.>
```

---

## 4. Compact End-to-End Example (Reference Calibration)

**User Prompt**: "帮我写一段适合抖音冬日暖系 R&B 的主歌+副歌精简模板并质检。"

- **Metadata**: `G Major` | `100 BPM` | `4/4` (`2.40s/bar`) | Female Vocal (`A3–D5`, Chorus peak `D5`).
- **Suno v5 Style Prompt** (`146 chars`):
  `Warm Mandopop R&B, 100 BPM, cozy uplifting mood, sparkling celesta and Rhodes Mk1 electric piano, bouncy kick and warm bass, breathy female Mandarin vocals, 2020s studio mix`
- **Exclude Styles**: `generic EDM drop, heavy autotune, distorted rock guitar, aggressive trap 808`
- **Sample Lyrics** (Verse 1 `人辰辙 in/qi` -> Chorus `发花辙 a`):
  ```text
  [Intro - stripped celesta and warm vocal]
  零点准时下雪吧

  [Verse 1 - intimate female vocal, Rhodes Mk1]
  便利店热可可 冒着白气
  玻璃窗映出你 微笑侧影

  [Pre-Chorus 1 - rising rimshot, bar-4 beat-4 light-switch click dropout]
  口袋里暖手宝 还剩半格温度
  倒数三秒 灯亮起

  [Chorus 1 - full R&B groove, bright sleigh bells, wide vocal harmony]
  把旧的烦恼全融化 (全融化)
  让暖风吹进这冬夜啊
  ```
- **Audit Evidence**: `song_audit.py` reports `0 CRITICAL, 0 SUGGESTED`, First Chorus `38.4s`, Chorus window `19.2s`, `0` AI-slop hits, `0` weak-particle endings -> calibrated score `9.0/10` (with 1 `SUGGESTED` polish: expand Verse 2 with a male duet response POV before Final Chorus).
