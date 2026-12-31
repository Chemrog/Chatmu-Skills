---
name: chatmu-studio-genre-indie
description: >
  Produces indie and alternative music: indie rock, indie pop, post-punk, dance-punk, shoegaze,
  dream pop, bedroom pop, neo-psychedelia, midwest emo, math rock and post-rock, with maj7 and
  add9 colour, borrowed chords, guitars whose effects are the hook, melodic bass and organic
  drums. For riff rock and hard rock use chatmu-studio-genre-rock. Trigger phrases: "indie",
  "indie rock", "indie pop", "alternative", "alt rock", "post-punk", "dance-punk", "shoegaze",
  "dream pop", "bedroom pop", "midwest emo", "math rock", "post-rock", "neo-psychedelia", "hazme
  un indie", "rock alternativo", "pop de recámara", "canción indie".
compatibility: chatmu
category: creative
subcategory: studio
shortDesc: "Indie & alternative: maj7 and borrowed chords, effect-driven guitars, melodic bass, motorik, post-punk, dream pop"
version: "1.1"
tags: [studio, genre, indie, alternative, post-punk, shoegaze, dream-pop, bedroom-pop, indie-pop, guitar, sessions, web]
requiresTools:
  - sessions_create
  - sessions_list_presets
  - sessions_add_track
  - sessions_write_clip
  - sessions_set_sections
  - sessions_set_mix
  - sessions_render
---

# Chatmu Studio — Indie and alternative

Indie lives on **colour and character**: a guitar part you could recognise by its sound, chords linked by shared notes instead
of by function, and a voice that doesn't shout. Four plain triads with a polished mix is just pop.

Works in Chatmu Sessions (web) and in any connected DAW. Related: `chatmu-studio-compose-core`,
`chatmu-studio-humanize`, `chatmu-studio-arrangement`, `chatmu-mix-by-genre`, `chatmu-studio-harmony`, `chatmu-studio-genre-rock`.

## 1. Brief (ask only what is missing; propose defaults)
| Decision | Options | Default |
|---|---|---|
| Style | indie rock · indie pop · post-punk · dream pop · bedroom pop · dance-punk · emo | indie pop |
| Tempo | dream pop 65–90 · indie pop 100–125 · indie rock 110–150 · post-punk 130–160 | 115 |
| Key | guitar keys E, A, D, G, C | E major |
| Signature | single-note riff · jangle arpeggio · wall of guitars · melodic bass | jangle arpeggio |
| Voice | intimate · detached · falsetto | intimate, doubled in the chorus |

## 2. Tempo & feel
- Straight 8ths for rock, motorik and post-punk; light swing (52–58%) for bedroom pop and neo-psychedelia.
- Keep it human: velocity ±10, timing ±10 ms, few fills.

## 3. Groove grids
Positions are **beats from the start of the pattern** (0 = first beat, 0.25 = one 16th); numbers after a name are GM notes.
Pick the groove of the style; don't merge them.

**Indie rock with floor tom** (128 BPM, 4/4, 1 bar)
- kick 36: 0, 2, 2.5
- snare 38: 1, 3
- floor tom 41: every 8th
- The floor tom replaces the hi-hat.

**Motorik** (132 BPM, 4/4, 1 bar)
- kick 36: 0, 2, 2.5
- snare 38: 1, 3
- closed hat 42: every 8th
- Constant, no fills: the hypnosis is in not changing.

**Dance-punk** (120 BPM, 4/4, 1 bar)
- kick 36: every beat
- snare 38: 1, 3
- closed hat 42: every 16th
- open hat 46: the "&" of every beat
- cowbell 56: 0.5, 2.5
- 16th hats and cowbell.

**Post-punk (driving)** (150 BPM, 4/4, 1 bar)
- kick 36: 0, 1.5, 2, 3.5
- snare 38: 1, 3
- closed hat 42: every 8th
- Bass in 8ths with a melodic riff above.

**Math rock 7/8** (140 BPM, 7/8, 1 bar)
- kick 36: 0, 1.5, 2.5
- snare 38: 1, 3
- closed hat 42: every 8th
- Group it 2+2+3 or 3+2+2.

- Velocity: kick 90–105, snare 90–108, hats 50–80.
- Bedroom pop: a dry drum machine, half the hits, a soft clap instead of the snare.
- Change the drum colour by section (tom → hat → ride) instead of adding fills.

## 4. Harmony
| Use | Roman (against the major scale) | Example | Rhythm |
|---|---|---|---|
| Indie and dream pop float | Imaj7 – IVmaj7 – Imaj7 – IVmaj7 | Emaj7 – Amaj7 – Emaj7 – Amaj7 (E major) | 1 bar each |
| Lydian lift (major II) | I – II – I – II | D – E – D – E (D major) | 1 bar each |
| Chromatic mediant, neo-psychedelia | Imaj7 – ♭IIImaj7 – IVmaj7 – iv6 | Cmaj7 – Ebmaj7 – Fmaj7 – Fm6 (C major) | 1 bar each |
| Royal road, indie pop, emo | IVmaj7 – V – iii7 – vi7 | Dmaj7 – E – C#m7 – F#m7 (A major) | 1 bar each |
| Minor bedroom and dream pop | i9 – iv7 – ♭VIImaj7 – ♭IIImaj7 | Bm9 – Em7 – Amaj7 – Dmaj7 (B minor) | 1 bar each |
| Post-punk, bass carries the tune | i – ♭VI – i – ♭VII | Em – C – Em – D (E minor) | 2 bars each |
| Mixolydian Britpop | I – ♭VII – IV – I | G – F – C – G (G major) | 1 bar each |
| Alternative melancholy (major III and minor iv) | I – III – IV – iv | G – B – C – Cm (G major) | 1 bar each |
| Midwest emo arpeggios | IVmaj9 – Imaj7 – vi9 – Vsus4 | Bbmaj9 – Fmaj7 – Dm9 – Csus4 (F major) | 1 bar each |
| Post-rock crescendo | vi – IV – I – V | Bm – G – D – A (D major) | 2–4 bars each |
| Shoegaze over a pedal note | Imaj7 – IVadd9/1 – vi7/1 – IVadd9/1 | Emaj7 – Aadd9/E – C#m7/E – Aadd9/E (E major) | 2 bars each |

- Use maj7, m7, m9, add9 and sus2. Keep one high note ringing while the chords move under it.
- Borrow one chord per song (major II, ♭VII, minor iv, ♭III) and place it where the lyric turns.
- Avoid plain I–V–vi–IV triads: add colour or choose another loop.

## 5. Bass
R = root of the current chord, numbers = scale degrees over it, ↑/↓ = octave up/down, (n) = length in beats
(no number: short, or held up to the next note if the note after the line says so).
On a minor chord, play 3 as ♭3.
- **Indie 8ths**: R on every 8th. Pick, simple
- **Post-punk melodic bass**: 0 R↑ · 0.5 5 · 1 ♭7 · 1.5 5 · 2 R↑ · 2.5 ♭3↑ · 3 5 · 3.5 R↑. High register with chorus: it is the lead
- **Bedroom pop**: 0 R · 1.5 5↓ · 2 R · 2.75 3 · 3.5 5↓. Relaxed fingerstyle
- Root bass at MIDI 28–45; melodic post-punk bass at 45–62.

## 6. Chord parts
C = chord, c or x = muted or soft, D/U = down/up strum, numbers = chord notes (3 = ♭3 on a minor chord), (n) = length in beats.
- **Jangle**: 0 1 · 0.25 5 · 0.5 8 · 0.75 5 · 1 3↑ · 1.25 5 · 1.5 8 · 1.75 5 · 2 1 · 2.25 5 · 2.5 8 · 2.75 5 · 3 3↑ · 3.25 5 · 3.5 8 · 3.75 5. 16th arpeggio, open strings, 12-string or chorus
- **Twinkly (emo)**: 0 1 · 0.25 9 · 0.5 5 · 0.75 7 · 1 3↑ · 1.25 9 · 1.5 5 · 1.75 7 · 2 1 · 2.25 9 · 2.5 5 · 2.75 7 · 3 3↑ · 3.25 7 · 3.5 5 · 3.75 9. maj7 and 9 arpeggio, clean
- **Indie strumming**: D on every 8th. All downstrokes, even attack
- Two guitars, two jobs: one rhythm or arpeggio, one single-note line an octave higher.

## 7. Melody and hook
Degrees count from the tonic of the key, not from the chord.
- **Single-note guitar hook** (A major): 0 5↑ · 0.5 5↑ · 1 3↑ · 1.5 2↑ · 2 3↑ · 2.5 1↑ · 3 2↑ · 3.5 7. High register, light crunch.
- **Melody over maj7** (E major): 0 7 (1) · 1 5 (0.5) · 1.5 3 (0.5) · 2 2 (1) · 3 1 (1) · 4 6 (1) · 5 5 (0.5) · 5.5 3 (0.5) · 6 ♯4 (1) · 7 3 (1). Rest on the 7 and the ♯4.
- Let the melody sit on 7ths and 9ths, not only on triad notes.
- The chorus can open with texture (fuzz, doubled voice, falsetto) instead of going higher.
- Instrumental outro that keeps growing: very common.

## 8. Sounds
- Guitar clean with chorus, spring reverb and delay; fuzz for choruses; reverse reverb and vibrato for shoegaze.
- Vintage synths (Juno, Prophet, Mellotron colours), slightly detuned; Rhodes or Wurlitzer in bedroom pop.
- Dry roomy drums for rock, drum machine for bedroom and dream pop.

## 9. Arrangement
| Section | Bars | What plays |
|---|---|---|
| Intro | 4–8 | the signature riff or arpeggio |
| Verse | 8–16 | restrained band, close voice |
| Chorus | 8 | more guitars or layers |
| Verse 2 + chorus | 16–24 | change one texture |
| Bridge / instrumental | 8–16 | borrowed chord, break or crescendo |
| Last chorus + outro | 8–32 | layers build, long instrumental ending |
- Post-rock: one 4-chord loop, a new layer every 8 bars, peak at 75% of the song.

## 10. Mix targets
- More dynamic than pop: -10 to -8 LUFS, transients intact.
- The effects are part of the part: don't clean them out. Voice up front in indie pop, inside the mix in shoegaze.
- Tape or light saturation on the bus; high-pass reverbs at 250 Hz.

## 11. Styles inside the genre
| Style | BPM | What defines it |
|---|---|---|
| Indie rock | 110–150 | power chords and maj7, I–II; floor tom, crunchy high riffs |
| Indie pop | 100–125 | maj7 and add9; light backbeat or drum machine, clean guitars, sweet voice |
| Alternative (90s) | 90–150 | I–III–IV–iv; quiet verse, loud chorus |
| Britpop | 90–140 | I–♭VII–IV, sus4; jangle plus crunch |
| Post-punk | 130–160 | minor and minimal; dry driving drums, chorus bass as lead, low or spoken voice |
| Dance-punk | 115–130 | one or two chords; four-on-the-floor, 16th hats, cowbell, angular guitars |
| Shoegaze | 70–130 | maj7, sus2, pedals; wall of fuzz and reverb, buried voice |
| Dream pop | 65–110 | maj7, m9; slow, huge reverb, whispered voice |
| Jangle pop | 110–140 | open triads and 6ths; bright 12-string arpeggios |
| Math rock | 100–180 | odd meters, tapping, clean guitars, often instrumental |
| Midwest emo | 90–160 | open tunings, twinkly arpeggios, tempo changes, occasional trumpet |
| Post-rock | 60–140 | 4-chord loops that grow; tremolo and delay guitars |
| Neo-psychedelia | 90–125 | mediants, iv6; fat compressed drums, phaser, falsetto |
| Bedroom pop | 70–110 | maj7 and m9; lo-fi drum machine, chorus guitar, soft voice |
| Slowcore | 55–85 | simple chords, few hits, a lot of space |

## 12. What ruins it
- Over-polished, over-compressed radio-pop production.
- Triads with no colour; a guitar part with no identity.
- Long virtuoso solos (math rock excepted).
- Quantizing and tuning away every human detail.

## Workflow
1. Read the song or project first. Agree the style, tempo, key and progression in one line.
2. **If you have the tools `genre_guide` and `genre_pattern`**, call `genre_guide` `{ genre: "indie-alternative" }` and render each part
   with `genre_pattern`, passing `target` = the DAW you write to. Copy those notes exactly; don't retype the times.
   Without them, use the grids of this skill.
3. Write in this order: drums → bass → chords → hook → fills. Load every sound before writing its notes.
4. In a DAW, follow the tool names of that DAW's compose skill. Convert beats to seconds (beats × 60 ÷ BPM) only if its note tool asks for seconds.
5. Turn the loop into sections (section 9): each one adds, removes or changes something, with a fill every 4 or 8 bars.
6. Rough levels, listen, fix, run the check below, then report the real values.

## Check before you say it is ready
- **Every track sounds.** Load an instrument on each track before writing its notes, and check that it plays across the range of
  that part: some presets are a single sample and answer to one note only.
- **No copied lines.** Two instruments never play the same line by accident (bass and lead is the usual one). A unison is a
  decision: say it.
- **One feel.** Bass, chords and lead use the same swing or triplet grid as the drums. With `genre_pattern`, ask for all the parts
  in one call; if you ask for one alone, pass the `swing` of the groove, or it comes back straight.
- **Phrases, not loops.** A riff or bass line of 1 bar plays 3 times and the 4th time changes to close (A A A B), with a stronger
  ending in bar 8. A 2-bar riff changes its last time. No empty bars by accident. Hats, kick and arpeggios may stay constant.
- **In Ableton Live:** with the first thing you create, call `local_ears_ensure_plugin` so Co-Producer Audio sits last on the Main;
  if it can't be loaded, say it in one line and go on. When the idea is written, fire the scene yourself (`local_ableton_fire`,
  `action: "scene"`) and read each track with `local_ears_track_levels`. Don't end with "press play", and never say that a track
  sounds without its level.

## In Chatmu Sessions (web)
- **Song:** `sessions_create` with `bpm`, `key`, `bars`, `genre: "rock"` (it only sets the loudness target) and `swing: 0.5`.
  Its swing moves only the "&" 8ths, so give bedroom pop its light swing by moving the off 16ths +0.02–0.04 beats yourself.
- **Drums:** `sessions_make_beat` has no style for this genre, so write the layers yourself from section 3. For bedroom pop its `lofi` style can be a starting point.
  One sound per track (Kick, Snare, Hats, Perc…) in one Drums group. Kit: `drums:general_01` or `pop_01`; bedroom pop `lofi_01`. Use only notes the kit lists in
  `sessions_list_presets`; a pitch it lacks is silent. Without ride, crash, china, toms or hand percussion, move that part to
  the closest pad (51, 49 or 46 for cymbals; 43/45/47 for toms; 44 or 39 for tambourine and shaker) and say so.
- **Sounds:** `sessions_list_presets`: `"Indie"` has only a bass, a guitar and a synth. Complete with `"Pop"` guitars and synths, `"Lo-fi"` keys and basses, `"Synthwave"` synths and `"Ambient"` pads.
- **Notes:** `sessions_write_clip`, `start` and `duration` in beats from the clip start, with the positions above.
- **Structure and mix:** `sessions_set_sections` with section 9, `sessions_set_mix`, one reverb and one delay with `sessions_add_return`, and `sessions_add_insert` `chorus` (guitars, bass) or `saturation` (drive 10–18 for fuzz).
- **Deliver:** `sessions_render`, read the real LUFS and peaks, then `sessions_open_song`.
- Web songs are always 4/4: keep 7/8 riffs for a DAW, or write them across the 4/4 grid and tell the user.

## Tell the user (short)
`Indie pop · 115 BPM · E major · Emaj7–Amaj7 one bar each, minor iv in the bridge · jangle arpeggio with chorus, simple 8th bass,
light backbeat, melody resting on the 7. Next: a fuzz layer for the chorus, or a post-punk version at 150?`
