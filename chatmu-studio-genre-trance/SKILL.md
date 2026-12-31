---
name: chatmu-studio-genre-trance
description: >
  Produces trance: uplifting, progressive, vocal and psytrance (plus hard trance and hardstyle),
  with four-on-the-floor, off-beat or rolling KBBB bass, 16th arpeggios and gates, epic minor
  progressions, a long breakdown, accelerating snare rolls and a supersaw climax. For house
  use chatmu-studio-genre-house-techno, for techno chatmu-studio-genre-techno. Trigger phrases: "trance", "uplifting trance",
  "progressive trance", "vocal trance", "psytrance", "psy trance", "goa trance", "hard trance",
  "hardstyle", "supersaw lead", "trance gate", "hazme un trance", "psicodélico trance", "música
  trance", "rave melódico".
compatibility: chatmu
category: creative
subcategory: studio
shortDesc: "Trance: off-beat and KBBB bass, arps and gates, epic minor chords, long breakdown, snare-roll build, supersaw climax"
version: "1.1"
tags: [studio, genre, trance, uplifting, psytrance, progressive-trance, hardstyle, edm, sessions, web]
requiresTools:
  - sessions_create
  - sessions_list_presets
  - sessions_add_track
  - sessions_write_clip
  - sessions_set_sections
  - sessions_set_mix
  - sessions_render
---

# Chatmu Studio — Trance

Trance is **one melody and a long journey to it**. The groove is simple and never stops pushing; the breakdown reveals the
melody with no kick, the build squeezes it, and the climax gives it back on supersaws.

Works in Chatmu Sessions (web) and in any connected DAW. Related: `chatmu-studio-compose-core`,
`chatmu-studio-humanize`, `chatmu-studio-arrangement`, `chatmu-mix-by-genre`, `chatmu-studio-sidechain`, `chatmu-studio-automation`, `chatmu-studio-genre-house-techno`.

## 1. Brief (ask only what is missing; propose defaults)
| Decision | Options | Default |
|---|---|---|
| Style | uplifting · progressive · vocal · psytrance · hard | uplifting |
| Tempo | progressive 128–134 · uplifting 136–140 · psy 138–148 · hardstyle 150–160 | 138 |
| Key | minor: A, B, C#, F#, G; psy in F#, G or A phrygian | A minor |
| Bass | off-beat · rolling KBBB · rolling progressive | off-beat |
| Voice | none · ethereal topline | none |

## 2. Tempo & feel
- Swing 0. Arpeggios and gates are mechanical 16ths; movement comes from filters and delay, not from timing.
- Kick on every beat, open hat on every "&".

## 3. Groove grids
Positions are **beats from the start of the pattern** (0 = first beat, 0.25 = one 16th); numbers after a name are GM notes.
Pick the groove of the style; don't merge them.

**Classic / uplifting** (138 BPM, 4/4, 1 bar)
- kick 36: every beat
- clap 39: 1, 3
- open hat 46: the "&" of every beat
- closed hat 42: every 16th
- Bass on the off-beat. Add a ride (51) on every beat only in the climax.

**Psytrance** (142 BPM, 4/4, 1 bar)
- kick 36: every beat
- open hat 46: the "&" of every beat
- snare 38: 1, 3
- The bass plays the three 16ths after each kick; the kick is short, with no tail.

**Build: snare roll** (138 BPM, 4/4, 4 bars)
- snare 38: 0, 1, 2, 3, 4, 4.5, 5, 5.5, 6, 6.5, 7, 7.5, 8, 8.25, 8.5, 8.75, 9, 9.25, 9.5, 9.75, 10, 10.25, 10.5, 10.75, 11, 11.25, 11.5, 11.75, 32nd rolls from 12 on
- kick 36: 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11
- One bar of quarters, one of 8ths, one of 16ths, one of 32nds; velocity 60→120, pitch and filter rising. No kick in the last bar.

**Hardstyle** (150 BPM, 4/4, 1 bar)
- kick 36: every beat
- clap 39: 1, 3
- open hat 46: the "&" of every beat
- Distorted kick with a pitched tail; the bass answers on the "&".

- Velocity: kick 115–120, clap 95–105, open hat 80–95, 16th hats 40–70 with a 4-step accent.
- Every 8 bars change one thing: crash, extra hat, percussion loop, half-bar without kick.

## 4. Harmony
| Use | Roman (against the major scale) | Example | Rhythm |
|---|---|---|---|
| The classic epic loop | i – ♭VI – ♭III – ♭VII | Am – F – C – G (A minor) | 2 bars each |
| Uplifting and vocal anthem | i – ♭VII – ♭VI – ♭VII | Bm – A – G – A (B minor) | 2 bars each |
| Lift: the major V pulls back to i | i – ♭VI – ♭VII – V | F#m – D – E – C# (F# minor) | 2 bars each |
| Emotional breakdown | ♭VI – ♭VII – i – Vsus4 | A – B – C#m – G#sus4 (C# minor) | 2 bars each |
| Goosebump change: borrowed major IV | i – ♭VI – IV – ♭VII | Gm – Eb – C – F (G minor) | 2 bars each |
| Melodic psy, Andalusian | i – ♭VII – ♭VI – V | Em – D – C – B (E minor) | 2 bars each |
| Progressive, slow evolution | i9 – ♭VImaj7 – ♭IIIadd9 – ♭VII | Dm9 – Bbmaj7 – Fadd9 – C (D minor) | 4 bars each |
| Psytrance pedal, phrygian | i – ♭II – i – i | F#m – G – F#m – F#m (F# minor) | 4 bars each |

- Two bars per chord in the groove; one bar each is fine in the climax.
- The leading tone (♯7 over the major V) gives the lift: use it before returning to i.
- Pads: open triads over 3 octaves. Breakdown piano: triads and add9 with the left hand in octaves.
- Psytrance barely changes chord: stay on the tonic and move the filter.

## 5. Bass
R = root of the current chord, numbers = scale degrees over it, ↑/↓ = octave up/down, (n) = length in beats
(no number: short, or held up to the next note if the note after the line says so).
On a minor chord, play 3 as ♭3.
- **Off-beat**: 0.5 R · 1.5 R · 2.5 R · 3.5 R. Classic trance: one short note on each "&"
- **Rolling psy (KBBB)**: 0.25 R · 0.5 R · 0.75 R · 1.25 R · 1.5 R · 1.75 R · 2.25 R · 2.5 R · 2.75 R · 3.25 R · 3.5 R · 3.75 R. Short notes, about 70% gate, fast decay
- **Rolling progressive**: 0.25 R · 0.75 R · 1.25 R · 1.75 R↑ · 2.25 R · 2.75 R · 3.25 R · 3.75 R↑. Syncopated 16ths
- Range MIDI 33–45, sub mono. Never let the bass sound at the same time as the kick.

## 6. Chord parts
C = chord, c or x = muted or soft, D/U = down/up strum, numbers = chord notes (3 = ♭3 on a minor chord), (n) = length in beats.
- **Trance gate**: 0 C · 0.5 C · 0.75 C · 1.25 C · 1.75 C · 2 C · 2.5 C · 2.75 C · 3.25 C · 3.75 C. Hold the pad and cut it with this 16th pattern
- **Breakdown piano**: 0 C (2) · 2 C (1) · 3 c (1). Long chords, melody on top
- Gate and arpeggio share the chord but not the register: gate 55–72, arpeggio 69–93.

## 7. Melody and hook
Degrees count from the tonic of the key, not from the chord.
- **Arpeggio** (A minor): 0 1 · 0.25 5 · 0.5 1↑ · 0.75 ♭3↑ · 1 1 · 1.25 5 · 1.5 1↑ · 1.75 ♭3↑ · 2 1 · 2.25 5 · 2.5 1↑ · 2.75 ♭3↑ · 3 5↑ · 3.25 ♭3↑ · 3.5 1↑ · 3.75 5. Pluck with a dotted-8th delay; here the degrees follow each chord (♭3 becomes 3 on major chords).
- **Climax lead** (A minor): 0 5↑ (1) · 1 ♭6↑ (1) · 2 5↑ (0.5) · 2.5 ♭3↑ (0.5) · 3 4↑ (1) · 4 ♭3↑ (1) · 5 2↑ (1) · 6 1↑ (1) · 7 7 (1). Supersaw, long notes; the raised 7 gives the harmonic-minor lift.
- The hook is 8 bars: A A' A A''. Present it first on piano or pluck, then on the supersaw.
- Write long notes and let the arpeggio supply the motion. Top note of the phrase in bar 7.
- Psy leads: acid call and response with ♭2 and the ♭6–7 step.

## 8. Sounds
- Supersaw lead: 7 detuned saws, wide, big reverb, dotted-8th delay. Pluck: saw with a short filter envelope.
- Kick: body at 50–60 Hz, short. Bass: sine sub plus filtered saw. Acid lines for psy.
- Risers of 16–32 bars, impact on the first beat of the climax, downlifter after it.

## 9. Arrangement
| Section | Bars | What plays |
|---|---|---|
| DJ intro | 32 | kick, hats; bass from bar 16 |
| Main 1 | 32 | arpeggio or gate, filtered hint of the melody |
| Breakdown | 32–64 | no kick; pads, piano, full melody |
| Build | 8–16 | snare roll, riser, filter and pitch up |
| Climax | 32 | supersaw melody over kick, bass, gate and arpeggio |
| Main 2 | 16–32 | variation |
| DJ outro | 32 | down to kick and hats |
- Short version (3 min): intro 8, main 16, breakdown 16, build 8, climax 32, outro 8.

## 10. Mix targets
- Sidechain pads, bass and lead from the kick: 4–8 dB, release 100–180 ms.
- Sub mono; supersaws and pads as wide as possible, high-passed at 150–200 Hz.
- Automate reverb and delay up in the build and cut them on the climax. Loudness -7 to -6 LUFS.

## 11. Styles inside the genre
| Style | BPM | What defines it |
|---|---|---|
| Classic / dream | 130–140 | melodic piano over i–♭VI–♭III–♭VII; simple leads, pads |
| Progressive | 128–134 | m9 and maj7 pads, rolling bass, little supersaw, slow evolution |
| Uplifting | 136–140 | sus4 and major V, off-beat bass, huge builds, very long breakdown |
| Vocal | 132–138 | song structure in minor, female voice, piano, supersaws |
| Tech trance | 135–140 | few notes, percussive synth riffs, techno percussion |
| Psytrance (full-on) | 138–148 | tonic pedal, phrygian or harmonic minor, KBBB, acid leads, FX |
| Goa | 140–150 | phrygian dominant, resonant 303 arpeggios, sitar colours |
| Dark psy / forest | 145–200 | atonal, very fast rolling bass, organic noises |
| Progressive psy | 136–140 | simple minor melodies, softer rolling bass |
| Hard trance | 140–150 | aggressive minor riffs, hard kick, hoovers |
| Balearic / chill | 110–130 | maj7 and add9, relaxed groove, Spanish guitar, sunset pads |
| Neo-trance revival | 135–145 | 90s supersaws over hard-techno kicks, pitched voices, breakbeats |
| Hardstyle | 150–160 | epic minor leads, distorted tonal kick, reverse bass |

## 12. What ruins it
- Swing on hats or arpeggios.
- A kick with a long tail in psytrance: it fights the rolling bass.
- A melody with no direction, or a breakdown shorter than 16 bars in uplifting (the short version excepted).
- Bringing the full supersaw melody in before the climax.

## Workflow
1. Read the song or project first. Agree the style, tempo, key and progression in one line.
2. **If you have the tools `genre_guide` and `genre_pattern`**, call `genre_guide` `{ genre: "trance" }` and render each part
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
- **Song:** `sessions_create` with `bpm`, `key`, `bars`, `genre: "edm"` (it only sets the loudness target) and `swing: 0.5`.
  Its swing moves only the "&" 8ths, so keep it at 0.5.
- **Drums:** `sessions_make_beat` has no style for this genre, so write the layers yourself from section 3. Do not use its `house` or `techno` style: their bass and sections are wrong for trance.
  One sound per track (Kick, Snare, Hats, Perc…) in one Drums group. Kit: `drums:techno_01` to `techno_04` (genre `"Techno"`). Use only notes the kit lists in
  `sessions_list_presets`; a pitch it lacks is silent. Without ride, crash, china, toms or hand percussion, move that part to
  the closest pad (51, 49 or 46 for cymbals; 43/45/47 for toms; 44 or 39 for tambourine and shaker) and say so.
- **Sounds:** `sessions_list_presets`: there is no Trance genre. Leads, plucks and pads: `"EDM"`, `"Electronic"`, `"Techno"`; bass: `"House"` or `"Techno"`; breakdown piano and strings: `"Cinematic"`; voices: `"Electronic"` or `"Ambient"`.
- **Notes:** `sessions_write_clip`, `start` and `duration` in beats from the clip start, with the positions above.
- **Structure and mix:** `sessions_set_sections` with section 9, `sessions_set_mix`, one reverb and one delay with `sessions_add_return`, and `sessions_set_sidechain` from the kick track. Automate builds with `sessions_set_automation` (`lp_hz`, `send:Reverb`, `volume_db`).
- **Deliver:** `sessions_render`, read the real LUFS and peaks, then `sessions_open_song`.

## Tell the user (short)
`Uplifting trance · 138 BPM · A minor · Am–F–C–G two bars each · off-beat bass, gated pad, 16th arpeggio, 8-bar melody on
piano in the breakdown and on supersaw in the climax. Next: a vocal topline, or a psy version at 142?`
