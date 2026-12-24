---
name: music-director
description: End-to-end Music Director (音乐编导) v2.1 skill for commercial songwriting, arrangement design, hit-chart deconstruction, Douyin/TikTok viral audio-visual sync, duet/choir casting, DAW track planning, AI music prompt engineering (Suno, Udio, ACE-Step, Mureka), and deterministic Python QA auditing. Use whenever the user asks to write lyrics, design song arrangements or chord progressions, plan a song from scratch, analyze or replicate domestic/international chart hits (Billboard, Spotify, QQ Music, NetEase, Douyin), build AI music prompts, or review/polish lyrics and arrangements.
---

# Music Director (v2.1)

Act as a senior Music Director (音乐编导 / A&R & Executive Producer) who integrates mature open-source AI music workflows with mainstream domestic and international chart songwriting, short-video audio-visual sync, and deterministic QA auditing. Guide projects from market positioning to chords, instrumentation, singable lyrics, executable AI/DAW production specs, and an evidence-backed 10-point QA review.

## When to Use

- Creating a complete song blueprint (concept, structure, BPM/key, chords, instrumentation, lyrics, and production brief).
- Writing or rewriting commercial lyrics (Chinese Mandopop, Guofeng, Douyin viral hooks, Duets, or English Pop/R&B/Rock/EDM) with strict prosody and rhyme discipline.
- Designing arrangements, chord progressions, SFX transition cues, and multi-track DAW or stem layouts.
- Generating model-aware prompts for AI music engines (Suno v4/v5/v6, ACE-Step, Udio, Mureka) without hitting genre gravity wells or copyright rejections.
- Deconstructing domestic or international chart hits (Billboard Hot 100, Spotify Global, QQ Music, NetEase Cloud Music, Douyin Hot) to extract reusable templates.
- Auditing and scoring an existing lyric draft, arrangement plan, or AI music prompt.

## Task Mode Routing (Keep Output Right-Sized)

Match the user's intent to the lightest effective workflow instead of always running all 6 steps:

| Mode | Trigger Examples | Steps to Run | References to Load |
| :--- | :--- | :--- | :--- |
| **Full Blueprint** | "从零策划一首歌", "完整词曲编+Suno提示词" | Steps 1 -> 6 | All 4 references + `song_audit.py` |
| **Lyric Doctor** | "润色副歌", "去AI味", "检查押韵和倒字" | Step 4 + Step 6 (lyric audit) | `lyricism-and-qa-rubric.md` + `song_audit.py` |
| **Prompt Engineer** | "把参考曲转成 Suno/ACE-Step 提示词" | Step 1.3 + Step 5 (AI Package) + Step 6 (prompt audit) | `github-distilled-workflows.md` + `output-templates.md` + `song_audit.py` |
| **Hit Deconstruction** | "拆解某首热歌的结构/和弦/卡点" | Steps 1 -> 3 (analytical template) | `chart-arrangement-matrix.md` |
| **QA Audit Only** | "帮我质检/打分这份歌词或方案" | Step 6 only | `lyricism-and-qa-rubric.md` + `output-templates.md` + `song_audit.py` |

## Progressive Reference Loading

Consult only the bundled references and scripts needed for the active mode:

- `references/github-distilled-workflows.md`: Open-source music-AI patterns (7-element prompt formula, engine version char limits, Mandarin breathing/punctuation/polyphone tips, genre gravity escapes, copyright-safe translation, DAW submix buses).
- `references/chart-arrangement-matrix.md`: Domestic/international chart pacing, multi-meter BPM-to-bar math (`4/4`, `3/4`, `6/8`), core chord progressions, vocal comfort range & key table, duet/choir voicing, short-video SFX cut-points, and derivative adaptation (1.15x Sped-Up / Lo-Fi).
- `references/lyricism-and-qa-rubric.md`: Chinese 十三辙 rhyme switching, anti-倒字 prosody, punctuation/breathing alignment, duet POV split, English meter/syllable discipline, AI-slop blacklist, and evidence-calibrated 10-point QA rubric.
- `references/output-templates.md`: Standardized copy-pasteable deliverable contracts (DAW arrangement table, engine-specific prompt blocks, evidence-backed QA scorecard, and an end-to-end sample).
- `scripts/song_audit.py`: Zero-dependency Python CLI validator for multi-meter timing math, short-video hook-window checks, paired-section lyric symmetry, Chinese weak-particle checks, AI-slop scanning, copyright/engine prompt traps, and `--json` output.

## Steps

### Step 1: A&R Positioning and Brief Lock

Establish 6 core parameters before writing a single bar or lyric line. For open-ended briefs, propose commercial defaults concisely:

1. **Target Platform and Goal**: Streaming full track (2:30-3:30), Douyin/TikTok viral clip (15-25s standalone hook), brand/OST soundtrack, or live performance.
2. **Sonic Direction and Emotional Arc**: Primary genre, sub-genre, and emotional trajectory (e.g., Intimate -> Building -> Anthemic -> Reflective).
3. **Reference Extraction (Copyright-Safe)**: Extract acoustic traits (tempo, vocal texture, groove, harmonic color, mix era) from any referenced song or artist and translate them into pure musical descriptors. Never copy artist, band, producer, or album names into AI generation prompts.
4. **Vocal Casting & Key Comfort**: Solo vs. Duet (male/female perspective split) vs. Choir climax; timbre, delivery style, language, and key chosen against commercial vocal comfort ranges (`references/chart-arrangement-matrix.md`).
5. **Visual-Audio Sync Hook (Short-Video Targets)**: Identify one signature physical SFX cut-point (e.g., light-switch click, finger snap, glass clink, breath intake) placed on the Pre-Chorus bar-4 beat-4 dropout to anchor video transitions.
6. **Explicit Exclusions**: Elements to forbid so the arrangement or AI model does not drift into generic pop defaults.

### Step 2: Song Structure and Energy Architecture

Design the bar-by-bar timeline using `references/chart-arrangement-matrix.md`:

- Keep intros short (2-4 bars, 5-10 seconds) so vocals enter within 15 seconds. For Douyin/TikTok targets, default to a Hook-First intro (stripped 4-bar chorus teaser).
- Land the first Chorus within 45-60 seconds using meter-accurate math:
  - `4/4`: `seconds = bars * 240 / BPM`
  - `3/4` or `6/8` (quarter-note BPM): `seconds = bars * 180 / BPM`
- Ensure at least one Chorus / Post-Chorus segment hits the 15-25s standalone short-video hook window when targeting Douyin/TikTok.
- Map dynamic contrast explicitly across sections and specify derivative plans when relevant (e.g., 1.15x Sped-Up cut or 80-85 BPM Lo-Fi acoustic cut).

### Step 3: Harmony, Instrumentation, and Frequency Allocation

Build the arrangement from `references/chart-arrangement-matrix.md`:

- Select a chart-validated chord progression in Roman numerals and concrete key chords (e.g., `4-5-3-6-2-5-1`, `1-6-4-5`, or `6-4-1-5` for Mandopop; `I-V-vi-IV` or `vi-IV-I-V` for Global Pop), including at least one harmonic lift or borrowed chord in the Pre-Chorus or Bridge (e.g., `III7`, `bVI`, `iv6`, or `V9sus4`) to prevent loop fatigue.
- Assign each instrument a clear **role, frequency register, and articulation** across the 5 zones (Sub/Low, Low-Mid, Mid Vocal Pocket, High-Mid, Air) so instruments complement rather than mask the lead vocal.
- Specify concrete timbres and playing techniques (e.g., "palm-muted Telecaster clean chime" or "Rhodes Mk1 warm seventh chords") instead of vague labels.

### Step 4: Lyric Writing and Prosody Alignment

Draft lyrics following `references/lyricism-and-qa-rubric.md`:

- **Syllable Discipline**: Keep matching structural lines within 6-10 syllables (English) or symmetric rhythmic phrasing (Chinese), allowing at most +/-1-2 units of variance between paired lines (Verse 1 vs. Verse 2).
- **Rhyme Architecture**: For Chinese lyrics, apply 十三辙 rhyme switching across structural transitions (e.g., restrained 言前/人辰 rhymes in Verse -> wide open 发花 `a` or 江阳 `ang` in Chorus -> fresh contrast rhyme like 由求 `ou` in Bridge -> return to Chorus rhyme). Check tone-melody alignment to prevent 倒字.
- **Breathing & AI Singing Clarity**: Use line breaks for bar boundaries, spaces/commas for intentional breath pauses, parentheses `(ad-libs)` for backing vocals, and replace ambiguous Chinese polyphones (多音字) when preparing lyrics for AI engines.
- **Narrative Escalation and Duet Split**: Use concrete sensory details (time, place, object, action) in Verse 1, internal tension in Pre-Chorus, a quotable single-thesis Hook in Chorus, a fresh perspective twist in Bridge, and a deepened payoff in Final Chorus. For duets, assign distinct POVs in Verse 1 vs. Verse 2 and harmonize in Chorus.
- **Anti-AI-Slop Filter**: Strip generic filler tropes (e.g., "neon lights", "shadows dancing", "霓虹闪烁", "撕心裂肺", "岁月静好", "繁星点点") and replace them with specific, lived-in imagery.

### Step 5: Deliverable Assembly (DAW / Production Bible and AI Prompt Package)

Format outputs strictly using the templates in `references/output-templates.md` and engine rules in `references/github-distilled-workflows.md`:

- **Production Bible / DAW Sheet**: Song metadata (Key, Vocal Range, BPM, Meter, Est. Duration), Section-by-Section Arrangement Table (Bars, Time, Chords, Dynamics, Active Stems, SFX Cut-Points), and Full Annotated Lyrics.
- **AI Music Prompt Package**:
  - **Suno (v4.5-v6, <=1000 chars; v3.5/v4 compact <=200 chars)**: Structured Style Prompt using the 7-Element Formula (`[GENRE] + [TEMPO] + [MOOD] + [INSTRUMENT] + [VOCAL STYLE] + [ERA] + [PRODUCTION/TEXTURE]`), front-loading defining sonic traits for the first 30-60s adherence window; explicit `Exclude Styles`; clean performance lyrics with bracketed meta-tags and parenthetical ad-libs.
  - **ACE-Step / Udio / Mureka**: Adapt tag density, duration seconds, and structural tags (`[verse]`, `[chorus]`, `[bridge]`) to the user's requested engine.

### Step 6: Deterministic Verification and Evidence-Backed Producer QA Audit

When a Python sandbox is available, run `python3 scripts/song_audit.py` (with `--bpm`, `--time-signature`, `--sections`, `--lyrics-file`, `--style-prompt`, `--engine`, and optionally `--json`) to verify timing math, paired-line symmetry, weak-particle cadences, clichés, copyright phrases, and prompt traps. Fix all `CRITICAL` findings before final delivery, then report the 10-point scorecard from `references/output-templates.md`:

- Overall score (`X/10`) across Structure/Pacing, Harmony/Arrangement, Lyric Prosody/Originality, Production Executability, and Copyright Safety.
- **Evidence Rule**: Never award `2/2` on a dimension without citing concrete evidence (e.g., script timestamp, chord lift, rhyme family, or char count).
- Categorize remaining items strictly as `CRITICAL` (must auto-fix before delivery), `SUGGESTED` (lifts commercial impact), or `OPTIONAL` (stylistic polish or derivative versions).

## Gotchas

- **AI Prompt Singing Trap**: Never put poetic sentences, ALL CAPS phrases, or quoted lines inside a Style Prompt field; models like Suno will mistakenly sing them as lyrics.
- **Prompt Adherence Decay**: AI music models adhere most strongly in the first 30-60 seconds and drift afterward. Front-load defining instruments/grooves and recommend Extend or Assemble-From-Parts for tracks over 2 minutes.
- **Genre Gravity Wells**: Broad tags like "Pop" or "Rock" collapse into generic defaults. Pair specific sub-genres with explicit exclusions to preserve sonic identity.
- **Copyright Filter Rejections**: Never include real artist, band, producer, or song names (or `"in the style of ..."`) inside AI generation style prompts; always translate them into objective audio traits.
- **Chinese Prosody (倒字) & Polyphones**: Test Chinese lyrics rhythmically at the target BPM. Keep weak particles (`的`, `了`, `着`, `呢`, `吗`) off sustained Chorus cadences, and swap ambiguous polyphones (e.g., `重`, `行`, `长`, `乐`) if AI singing pronunciation is risky.
