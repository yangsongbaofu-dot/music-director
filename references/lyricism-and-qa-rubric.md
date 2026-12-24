# Commercial Lyricism Craft and Producer QA Rubric (v2.1)

This reference covers Chinese and English commercial lyric standards, duet writing, prosody alignment, AI-slop filtering, and the evidence-calibrated 10-point QA audit.

## 1. Chinese Lyric Craft (华语作词核心规范)

### Structural Rhyme Switching (十三辙换韵法则)

Instead of forcing one monotonous rhyme across an entire song, shift rhyme openness to match the emotional energy of each section:

- **Verse (主歌)**: Use restrained, closed-vowel rhymes for storytelling and intimacy, such as 人辰辙 (`en`, `in`, `un`), 由求辙 (`ou`, `iu`), or 言前辙 (`an`, `ian`, `uan`).
- **Pre-Chorus (导歌)**: Either extend the Verse rhyme for two lines and pivot early, or tighten line length to build harmonic and rhythmic anticipation.
- **Chorus (副歌)**: Open up to wide, resonant vowels that project effortlessly on high notes, such as 发花辙 (`a`, `ia`, `ua`) or 江阳辙 (`ang`, `iang`, `uang`).
- **Bridge (桥段)**: Switch to a fresh rhyme family not yet used in the song to reinforce the perspective shift, then return to the Chorus rhyme in the Final Chorus for psychological closure.

### Prosody, Anti-倒字, and Breathing Alignment (词曲咬合与气口)

- **Tone-Melody Alignment**: Match Mandarin four-tone contours to melodic direction. Avoid placing a falling-rising 3rd tone (上声) on a sudden high upward leap, or a flat 1st tone (阴平) on a steep downward plunge that distorts the spoken word.
- **Natural Speech Stress**: Land meaningful nouns, verbs, and rhyme words on strong musical beats (beats 1 and 3 in 4/4). Never pad weak particles (`的`, `了`, `着`, `呢`, `吗`) onto sustained Chorus cadences.
- **Breathing & Line-Break Control**: Keep typical Mandopop lines to 7-12 characters per bar pair (<=14 chars at >=100 BPM); use a mid-line space for rhythmic syncopation/breath and line breaks for bar boundaries.
- **Hook Memorability (金句记忆点)**: Anchor the Chorus around one concrete, quotable 6-10 character thesis line that listeners can remember after a single listen.

## 2. International / English Lyric Craft

- **Syllable Discipline**: Aim for 6-10 syllables per line in most pop/rock/R&B genres. Keep corresponding lines across Verse 1 and Verse 2 within +/-1-2 syllables so the melody fits naturally without rushed phrasing.
- **Rhyme Schemes**: Choose a deliberate scheme per section (AABB for punchy directness, ABAB for flowing narrative, ABCB for conversational ballad feel) and blend exact rhymes with natural slant/internal rhymes.
- **Sectional Narrative Arc**:
  - Verse 1: Specific physical scene, sensory detail, time/place anchor.
  - Pre-Chorus: Internal emotional reaction, rising tension or question.
  - Chorus: Central emotional thesis and title hook.
  - Verse 2: Escalation, complication, or second POV (in duets).
  - Bridge: Perspective shift, vulnerability, or twist.
  - Final Chorus: Same hook carrying deeper emotional weight after the journey.

## 3. Anti-AI-Slop and Cliché Blacklist

Replace overused AI-generated lyric clichés with concrete objects, specific verbs, and lived-in details:

- **Chinese Clichés to Avoid**: 霓虹闪烁, 撕心裂肺, 繁星点点, 岁月静好, 孤独的灵魂, 命运的齿轮, 破碎的心, 在黑夜中迷失, 化作尘埃, 永不褪色, 漫天飞舞的雪花, 星辰大海.
- **English Clichés to Avoid**: neon lights, shadows dancing, whispers in the night, echoes in the dark, chasing ghosts, shattered glass, burning bright, symphony of scars, tangled web, rise from the ashes, painted skies, velvet night.
- **Fix Technique**: Swap abstract emotions ("I feel so lonely tonight") for observable physical snapshots ("Two coffee mugs still on the counter, one cold since Tuesday").

## 4. Evidence-Calibrated 10-Point Producer QA Rubric

When a Python sandbox is available, run `python3 scripts/song_audit.py` first to validate multi-meter timing math, paired-line symmetry, weak-particle endings, clichés, copyright phrases, and prompt traps. Then score every completed song package out of 10 across 5 weighted dimensions (2 points each):

1. **Structure and Pacing (0-2)**: Intro <= 10s (or intentional Hook-First), first Chorus <= 60s, Chorus hits 15-25s short-video window (when targeted), clear dynamic contrast across sections, total duration fits target platform.
2. **Harmony and Arrangement Clarity (0-2)**: Validated chord progression with section movement, key aligned to vocal comfort range, clear instrument roles across frequency registers, specific timbres/articulations with no vocal masking.
3. **Lyric Prosody and Originality (0-2)**: Tight syllable/character balance (<= +/-2 paired variance), intentional rhyme switching, zero 倒字 awkwardness, zero weak-particle Chorus endings, zero AI-slop clichés, strong standalone Chorus hook.
4. **Production / Prompt Executability (0-2)**: DAW track sheet or AI prompt follows `references/output-templates.md` and the 7-Element Formula, fits engine character limits, includes explicit exclusions, front-loads defining traits, and avoids singing-prompt traps.
5. **Copyright and Platform Safety (0-2)**: Zero artist/band/producer/album names or `"in the style of ..."` phrasing in AI prompts; original lyrics and melodic direction.

### Evidence Calibration Rule

- Never award `2/2` on a dimension unless concrete evidence is cited (e.g., exact timestamps from `song_audit.py`, concrete chord lift, rhyme family transition, or character count).
- Any unfixed `CRITICAL` issue automatically caps the corresponding dimension at `<= 0.5/2` and blocks delivery until fixed.

### Issue Severity Classification

- **CRITICAL**: Must be fixed before delivery (copyright names/phrases in prompt, exceeded engine character limit, first Chorus >60s, missing Chorus hook, style prompt formatted like singable lyrics).
- **SUGGESTED**: Concrete upgrades that lift commercial catchiness or sonic distinction (e.g., fixing +/-3 char Verse symmetry drift, replacing a weak Chorus ending particle, adding a Foley SFX cut-point on Pre-Chorus beat 4, substituting a secondary dominant chord).
- **OPTIONAL**: Stylistic variations (e.g., 1.15x Sped-Up short-video cut, 82 BPM Lo-Fi acoustic version, duet vocal split).
