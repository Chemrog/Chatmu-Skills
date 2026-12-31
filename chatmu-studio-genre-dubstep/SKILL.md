---
name: chatmu-studio-genre-dubstep
description: >
  Produces dubstep and modern bass music: deep UK dubstep, brostep, riddim, melodic dubstep,
  future bass, festival trap, color bass and midtempo, with half-time drums, sub and mid-bass
  call and response, pumping supersaw chords, vocal chops, builds with a silence before the drop
  and a second-drop switch. For drum and bass, jungle, UK garage and 2-step use
  chatmu-studio-genre-dnb-garage. Trigger phrases: "dubstep", "brostep", "riddim", "melodic
  dubstep", "future bass", "festival trap", "trap EDM", "color bass", "midtempo bass", "wobble
  bass", "bass music", "bass drop", "hazme un dubstep", "dubstep melódico", "drop con bajos",
  "beat de future bass".
compatibility: chatmu
category: creative
subcategory: studio
shortDesc: "Dubstep, riddim, future bass, melodic and trap EDM: half-time drums, bass call & response, pumping chords, drops"
version: "1.2"
tags: [studio, genre, dubstep, brostep, riddim, future-bass, bass-music, trap-edm, edm, sessions, web]
requiresTools:
  - sessions_create
  - sessions_list_presets
  - sessions_add_track
  - sessions_write_clip
  - sessions_set_sections
  - sessions_set_mix
  - sessions_render
---

# Chatmu Studio — Dubstep and bass music

Bass music is **contrast**: an open, emotional section, a moment of silence, then a half-time drop where the bass (or the
pumping chords) is the melody. If the drop doesn't answer itself every 2 bars, it's only noise.

Works in Chatmu Sessions (web) and in any connected DAW. Related: `chatmu-studio-compose-core`,
`chatmu-studio-humanize`, `chatmu-studio-arrangement`, `chatmu-mix-by-genre`, `chatmu-studio-sidechain`, `chatmu-studio-vocal-chops`, `chatmu-studio-genre-dnb-garage`.

## 1. Brief (ask only what is missing; propose defaults)
| Decision | Options | Default |
|---|---|---|
| Style | melodic · future bass · brostep · riddim · deep UK · trap EDM | melodic dubstep |
| Tempo | dubstep 140–150 · future bass 130–160 · midtempo 100–110 | 145 |
| Key | minor F, F#, G, E (sub at 40–50 Hz); future bass in major with 7ths | F minor |
| Drop lead | basses · supersaw chords + chops | supersaw + bass |
| Drops | one · two with a switch | two |

## 2. Tempo & feel
- Written at 140–150 but **felt at half**: snare on beat 3 (position 2).
- Straight 16ths; triplets in the bass are the riddim signature. Only deep UK dubstep swings (55–60%).

## 3. Groove grids
Positions are **beats from the start of the pattern** (0 = first beat, 0.25 = one 16th); numbers after a name are GM notes.
Pick the groove of the style; don't merge them.

**Dubstep half-time** (140 BPM, 4/4, 1 bar)
- kick 36: 0
- snare 38: 2
- closed hat 42: every 8th
- clap/perc 39: 3.5
- Base of any drop; add syncopated kicks as variation.

**Brostep / riddim drop** (150 BPM, 4/4, 2 bars)
- kick 36: 0, 1.5, 4, 6.5, 7
- snare 38: 2, 6
- closed hat 42: the "&" of every beat
- The kicks leave holes for the basses.

**Future bass** (150 BPM, 4/4, 1 bar)
- kick 36: 0, 2.5
- snare 38: 2
- closed hat 42: 0, 0.5, 1, 1.5, 1.75, 2, 2.5, 3, 3.5, 32nd rolls 3.25
- clap 39: 2
- Snare and clap layered.

**Deep dubstep (UK)** (140 BPM, 4/4, 1 bar)
- kick 36: 0, 3.5
- snare 38: 2
- closed hat 42: 0.25, 1.25, 1.75, 2.25, 3.25, 3.75
- rim 37: 0.75, 2.75
- Swing 56%, lots of space, the sub leads.

- The snare is the loudest hit of the drop (vel 118–125, layered). Kick 110–120, hats 45–80.
- Change the bass sound or the kick pattern every 4 bars; fill in bar 8 with a triplet or a stop.
- Build: snare quarters → 8ths → 16ths → 32nds over 8 bars, then **1 beat to 1 bar of silence** before the drop.

## 4. Harmony
| Use | Roman (against the major scale) | Example | Rhythm |
|---|---|---|---|
| Classic future bass | IVmaj7 – V7 – iii7 – vi7 | Fmaj7 – G7 – Em7 – Am7 (C major) | 1 bar each |
| Jazzy future bass | IVmaj9 – Imaj7 – V6 – vi9 | Gmaj9 – Dmaj7 – A6 – Bm9 (D major) | 1 bar each |
| Melodic dubstep build and drop | i – ♭VI – ♭III – ♭VII | Fm – Db – Ab – Eb (F minor) | 1 bar each |
| Melodic with a bright major IV | ♭VI – ♭VII – i – IV | D – E – F#m – B (F# minor) | 1 bar each |
| Dark brostep or riddim | i – i – ♭II – i | Em – Em – F – Em (E minor) | 1 bar each |
| Deep UK drone | i – i – i – ♭VI | Gm – Gm – Gm – Eb (G minor) | 2 bars each |
| Festival trap | i – ♭VI – i – ♭VII | Am – F – Am – G (A minor) | 1 bar each |

- Brostep and riddim drops use one or two notes: the harmony is the order of the bass sounds.
- Future bass chords: 4–5 notes spread from 48 to 84, pitch bend of 1–2 semitones into the chord.
- The breakdown carries the emotion: piano triads and add9 with the topline.

## 5. Bass
R = root of the current chord, numbers = scale degrees over it, ↑/↓ = octave up/down, (n) = length in beats
(no number: short, or held up to the next note if the note after the line says so).
On a minor chord, play 3 as ♭3.
- **Wobble**: 0 R (2) · 2 5↓ (1) · 3 R (1). LFO on the filter at 1/8, then 1/8 triplet and 1/16
- **Call and response**: 0 R · 0.5 R · 1.5 R (0.5) · 3 R↑ · 4 R · 4.75 R · 5.25 R · 6 5↓ (0.75) · 7 R. Two bars: alternate 2–3 bass sounds (growl, vowel, laser)
- **Dark styles only** (brostep, riddim, tearout, deep UK), over the tonic chord: use ♭2 in place of that 5↓. Never in melodic
  dubstep or future bass, and never on each chord of a moving progression: it sounds out of tune.
- Sub, mid bass and chords change chord on the same beat. A 2-bar bass pattern over 1-bar chords moves its root in the second bar.
- **Deep sub**: 0 R (4) · 4 R (2) · 6 ♭6↓ (2). Two bars, slow wobble
- Two layers: sub (sine, mono, MIDI 28–41) and mid bass high-passed at 80–120 Hz. They share the rhythm, not the sound.
- Leave the sub alone when the snare hits.

## 6. Chord parts
C = chord, c or x = muted or soft, D/U = down/up strum, numbers = chord notes (3 = ♭3 on a minor chord), (n) = length in beats.
- **Pumping supersaw**: 0 C (1) · 1 C (1) · 2 C (1) · 3 C (1). Ducked on every beat so the chord breathes
- **Rhythmic stabs**: 0 C · 0.75 C · 1.5 C · 2.5 C · 3.25 C. Future bass, 3-3-2 feel
- Sing the chop over the chord's top note, not against it.

## 7. Melody and hook
Degrees count from the tonic of the key, not from the chord.
- **Vocal chop** (D major): 0 3↑ · 0.5 2↑ · 1 1↑ · 1.75 6 · 2.25 1↑ · 2.75 2↑ · 3 3↑. Short pitched syllables, formant up.
- **Riddim bass rhythm** (F minor): 0 1 · 1 1 · 2 1 · 2.333 1 · 3 1. One note, triplet 8ths, all short.
- Drop phrases last 2 bars: A–B–A–C. C is the surprise.
- Melodic and future bass: the chop or lead repeats a pentatonic hook of 3–5 notes.
- Trap EDM: a brass riff with ♭2 or the harmonic-minor 7.

## 8. Sounds
- Mid basses: wavetable or FM with moving filter, vowel formants, distortion, heavy multiband compression.
- Supersaw chords, piano, warm pads, risers of 8–16 bars, impact on the drop.
- Snare layered: body at 180–220 Hz, crack, short reverb.

## 9. Arrangement
| Section | Bars | What plays |
|---|---|---|
| Intro | 8–16 | pads, piano or filtered voice |
| Verse / topline | 16 | voice, light drums |
| Build | 8 | roll, riser, filter up, silence at the end |
| Drop 1 | 16–32 | half-time, basses or chords + chops |
| Breakdown | 16 | piano, voice, pads |
| Build 2 | 8 | more intense |
| Drop 2 | 16–32 | switch: new basses or another style |
| Outro | 8 | strip down or stop dead |
- The first bar of the drop must be recognisable alone.

## 10. Mix targets
- Sub mono and untouched below 80 Hz; mids wide only above 200 Hz.
- Sidechain chords and basses to kick **and** snare: 6–10 dB for future bass.
- Loudness: brostep and riddim -5 to -4 LUFS (clipper before the limiter); melodic and future bass -7 to -5.

## 11. Styles inside the genre
| Style | BPM | What defines it |
|---|---|---|
| Deep dubstep (UK) | 138–142 | sub, phrygian, dub samples; 2-step swing, space, slow wobble |
| Brostep | 140–150 | atonal bass riffs; aggressive half-time, growls, screeches |
| Riddim | 140–150 | one note, triplets, short repeated square or saw basses |
| Tearout | 140–150 | atonal chaos, abrupt changes, saturated basses |
| Melodic dubstep | 140–150 | i–♭VI–♭III–♭VII, piano, long builds, emotional voice, supersaws |
| Future bass | 130–160 (half-time) | maj7, maj9 and m9 with pitch bend; trap hats, beat-long pump, chops |
| Trap EDM / festival | 140–150 (half-time) | phrygian brass riffs, 808, trap hats, horn drops |
| Color bass | 140–150 | tuned basses that play chords and melodies, bright timbres |
| Hybrid trap | 140–150 | epic minor, orchestra and brass with dubstep basses |
| Wave | 130–150 (half-time) | nostalgic minor pads, soft reese, distant chops |
| Midtempo | 100–110 | dark, minimal, heavy slow kicks, industrial bass |
| Bassline / UK bass | 130–140 | 4/4 or 2-step with swing, wobbly melodic bass |
| Future garage | 130–140 | m7 and m9 pads, swung 2-step, ghostly pitched voices, vinyl |

## 12. What ruins it
- Kick on all four beats (that is house) or the snare on 2 and 4 of the 140 grid.
- Stereo sub, or sub and mid bass with no split.
- A drop as full as the breakdown: no contrast, no drop.
- Future bass chords without sidechain; the same bass sound for 16 bars.

## Workflow
1. Read the song or project first. Agree the style, tempo, key and progression in one line.
2. **If you have the tools `genre_guide` and `genre_pattern`**, call `genre_guide` `{ genre: "dubstep-bass" }` and render each part
   with `genre_pattern`, passing `target` = the DAW you write to. Copy those notes exactly; don't retype the times.
   Without them, use the grids of this skill.
3. Write in this order: drums → bass → chords → hook → fills. Load every sound before writing its notes.
4. In a DAW, follow the tool names of that DAW's compose skill. Convert beats to seconds (beats × 60 ÷ BPM) only if its note tool asks for seconds.
5. Turn the loop into sections (section 9): each one adds, removes or changes something, with a fill every 4 or 8 bars.
6. Rough levels, listen, fix, run the check below, then report the real values.

## Check before you say it is ready
- **Every track sounds.** Load an instrument on each track before writing its notes, and check that it plays across the range of
  that part: some presets are a single sample and answer to one note only.
- **Every note fits its chord.** If you have `arrangement_check`, call it without `tracks` to get the exact notes of each chord, and
  after writing with every clip that plays together. Fix each error in the clip and repeat until it says `pass`. An error is not a
  false positive: fix it or declare the intention.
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
  Its swing moves only the "&" 8ths, so write the swung hats of deep dubstep by moving their 16ths +0.03 beats yourself.
- **Drums:** for festival trap, `sessions_make_beat` with `style: "trap"` can write the base; for the rest it has no style, so write the layers from section 3.
  One sound per track (Kick, Snare, Hats, Perc…) in one Drums group. Kit: `drums:trap_01` to `trap_04` (genre `"Trap"`), or `drums:general_01`. Use only notes the kit lists in
  `sessions_list_presets`; a pitch it lacks is silent. Without ride, crash, china, toms or hand percussion, move that part to
  the closest pad (51, 49 or 46 for cymbals; 43/45/47 for toms; 44 or 39 for tambourine and shaker) and say so.
- **Sounds:** `sessions_list_presets`: `"Dubstep"` has 5 sounds (3 basses, a synth, a voice). Complete with `"Drum & Bass"` and `"Garage"` basses, `"EDM"`, `"Electronic"` and `"Hyperpop"` synths and voices, `"Cinematic"` brass and piano.
- **Notes:** `sessions_write_clip`, `start` and `duration` in beats from the clip start, with the positions above.
- **Structure and mix:** `sessions_set_sections` with section 9, `sessions_set_mix`, one reverb and one delay with `sessions_add_return`, `sessions_set_sidechain` on chords and basses, and `sessions_add_insert` `saturation` (drive 12–24) on the mid bass. Make the wobble with `sessions_set_automation` `lp_hz` points on the LFO grid.
- **Deliver:** `sessions_render`, read the real LUFS and peaks, then `sessions_open_song`.

## Tell the user (short)
`Melodic dubstep · 145 BPM · F minor · Fm–D♭–A♭–E♭ one bar each · half-time drums, snare on 3, supersaw chords pumping, bass
answering every 2 bars, 1 beat of silence before the drop. Next: drop 2 as riddim, or a vocal topline?`
