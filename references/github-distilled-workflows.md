# Distilled GitHub Open-Source Music-AI Workflows (v2.1)

This reference consolidates proven engineering and production patterns distilled from mature open-source music-AI repositories on GitHub.

## 1. Modular Music Production Skills (Distilled from Vocaler-AI/music-skills)

Break complex music direction into explicit functional passes so no musical dimension is hand-waved:

- **Mood-to-Music Translation**: Convert a scene, story, or visual cue into concrete musical parameters: target BPM, key/mode, primary instruments, rhythmic groove, and mix texture.
- **Instrument Selector (Role + Register + Articulation)**: Never list instruments without assigning each one a job. Example: "Upright bass (low register, warm plucked quarter notes) + Rhodes Mk1 (low-mid, sustained seventh chords) + Dry brush snare (mid-high, swung ghost notes)."
- **Arrangement Advisor**: Turn a static 4-bar loop into a full song by specifying entry/exit points, filter sweeps, Pre-Chorus drum dropouts, SFX cut-points, and counter-melodies in Verse 2.
- **Model-Aware Prompt Formatting**: Adapt output syntax and length limits to the target engine:
  - **Suno (v4.5 / v5 / v6)**: Structured categorical style prompt (<= 1000 chars), separate `Exclude Styles`, bracketed meta-tags inside the Lyrics box.
  - **Suno Compact (v3.5 / v4)**: Hard `<= 200 chars` style prompt budget — compress to `[Sub-genre], [BPM], [2-word Mood], [2 Signature Instruments], [Vocal Timbre/Language], [Mix Era]` and drop verbose adjectives.
  - **ACE-Step (Open-Source Local Model)**: Comma-separated descriptive tags/genre/scene in `Tags` (<= 500 chars), lowercase structural tags (`[verse]`, `[chorus]`, `[bridge]`) in `Lyrics`, explicit `Duration` in seconds, and `only_lyrics` vs `remix` mode for iterative repainting.
  - **Udio / Mureka**: Lead with primary genre + vocal gender + mood tags, use short 30-second structural extension chunks, and place explicit instrumental cues (`[Instrumental Break]`, `[Key Change]`) between sections.
  - **DAW / Agentic DAW (Distilled from Stratawright)**: Group tracks into clear submix buses (Drums, Bass, Harmony/Keys, Guitars/Plucks, Leads/Hooks, Lead Vocal, Duet/BGVs, SFX/Risers) with pan, filter automation, and drop-out markers.

## 2. AI Music Prompt Engineering Mental Model (Distilled from mttkllr/suno-field-guide)

Understand how generative audio models interpret text so prompts produce reliable studio-grade demos:

- **Probabilistic Style-Mesh**: Models do not obey instructions hierarchically; they blend co-occurring training tags and gravitate toward statistically dominant defaults (especially generic pop).
- **Escaping Genre Gravity Wells**:
  - Use **explicit exclusions** to push away unwanted defaults (e.g., exclude "generic pop, heavy EDM drop, overly polished autotune, church organ").
  - Use **strategic contrast** or specific era/production anchors (e.g., "2020s warm tape-saturated Mandopop R&B" instead of "pop").
- **The 7-Element Prompt Formula**:
  `[GENRE] + [TEMPO/BPM] + [MOOD] + [SPECIFIC INSTRUMENTS] + [VOCAL STYLE] + [ERA] + [PRODUCTION TEXTURE]`
  Example: `Warm Mandopop R&B, 100 BPM, uplifting cozy healing mood, sparkling celesta and Rhodes Mk1 electric piano with bouncy R&B kick and round electric bass, clear breathy young female Mandarin vocals, 2020s polished studio production, crisp wide chorus mix.`
- **Instrument Specificity**: Name the playing technique, tone, and gear texture (e.g., "fingerstyle nylon acoustic guitar", "analog Juno-106 chorus pad", "crisp 808 glide") rather than generic instrument names.
- **Prompt Adherence Decay (30-60s Rule)**: Adherence is strongest in the first 30-60 seconds. Front-load defining sonic elements in the opening, and for full songs (>2:00), recommend generating a tight 60-second Verse+Chorus seed first and completing the song via **Extend** or **Assemble-From-Parts**.
- **Standard Build Progressions**:
  - Ballad: `Gentle -> Building -> Powerful -> Emotional Release`
  - EDM / Dance: `Ambient -> Rising -> Drop -> Explosive`
  - Rock / Band: `Clean -> Driven -> Heavy -> Anthemic`
  - Festive / Healing Pop: `Intimate Bell/Keys -> Cozy Groove -> Half-Beat Dropout -> Bright Choir Lift`

## 3. Research, Copyright Safety, and Brief Structure (Distilled from nwp/suno-song-creator-plugin and paperfoot/suno-cli)

- **Research-Driven Pattern Extraction**: When referencing real songs, extract structural metrics (syllables per line, rhyme scheme, section bar counts, chord progression, emotional arc, vocal delivery) rather than copying lyrics or melodies.
- **Strict Copyright-Safe Style Descriptions**: Never write artist names, band names, producer names, `"in the style of ..."`, or album/song titles into AI style prompts. Translate them into objective musical attributes.
- **Offline Musical Brief Checklist**: Ensure every production brief explicitly defines BPM, time signature/meter, key/vocal range, groove/feel, vocal casting, delivery, instrumentation, arrangement arc, SFX cut-points, mix/production aesthetic, and exclusions.
- **Independent QA Review Loop**: Separate creation from critique. Run `scripts/song_audit.py` plus the evidence-calibrated 10-point rubric to verify timing, copyright safety, AI-slop clichés, syllable balance, rhyme integrity, and style-lyric alignment.

## 4. Mandarin / Chinese AI Vocal Control & Meta-Tag Playbook

Chinese vocals are disproportionately sensitive to line formatting, punctuation, and polyphones inside Suno, Mureka, and ACE-Step:

- **Bracket vs. Parenthesis Separation**:
  - Square brackets `[...]` = non-sung structural, instrumental, or vocal direction tags (e.g., `[Verse 1 - intimate close-mic female vocal]`, `[Pre-Chorus - drum dropout, light-switch click]`). Keep tags concise (3-7 English words) so the model does not sing them.
  - Parentheses `(...)` = sung backing vocals, echoes, or ad-libs (e.g., `把旧的烦恼全融化 (全融化)` or `(ooh, stay right here)`). Never put production instructions inside parentheses.
- **Spacing & Punctuation for Phrasing and Breath (断句与气口)**:
  - Use a single **space** inside a Chinese line to create an intentional rhythmic pause or syncopated pocket (e.g., `便利店热可可 冒着白气`).
  - Use **line breaks** to mark bar boundaries; avoid cramming >14 Chinese characters onto one line at >=100 BPM or the AI singer will rush and swallow syllables.
  - Omit heavy end-of-line punctuation (`。`, `！`) when you want legato phrasing into the next bar; use `,` or a blank line for an explicit breath intake.
- **Polyphone Guardrails (多音字防读错)**:
  - AI Mandarin vocalizers frequently misread context-dependent polyphones such as `重` (chóng/zhòng), `行` (xíng/háng), `长` (cháng/zhǎng), `乐` (lè/yuè), `还` (hái/huán), `着` (zhe/zháo), and `朝` (cháo/zhāo).
  - In AI-only lyric drafts, either choose unambiguous wording (e.g., `再次` instead of `重新`, `快乐` instead of isolated `乐`) or flag risky polyphones in the production notes so the user can substitute homophones during generation and restore standard characters in final subtitles.
