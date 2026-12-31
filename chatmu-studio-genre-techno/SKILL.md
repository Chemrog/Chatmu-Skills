---
name: chatmu-studio-genre-techno
description: >
  Produces techno: peak-time, hypnotic, Detroit, dub, minimal, acid, melodic, industrial, hard
  techno, schranz, hardgroove and electro, with tuned kick and rumble, polymetric percussion,
  one-chord sequences that evolve by filter, 303 lines, dub stabs and DJ arrangements that add and
  remove layers. For house use chatmu-studio-genre-house-techno, for trance
  chatmu-studio-genre-trance. Trigger phrases: "techno", "hard techno", "melodic techno", "acid
  techno", "dub techno", "Detroit techno", "minimal techno", "industrial techno", "rumble kick",
  "hypnotic techno", "peak time", "schranz", "hazme un techno", "beat de techno", "techno
  melódico", "techno duro", "techno oscuro".
compatibility: chatmu
category: creative
subcategory: studio
shortDesc: "Techno: tuned kick and rumble, polymetric percussion, one-chord sequences, 303, dub stabs, additive DJ form"
version: "1.0"
tags: [studio, genre, techno, hard-techno, melodic-techno, acid, dub-techno, rumble, club, sessions, web]
requiresTools:
  - sessions_create
  - sessions_list_presets
  - sessions_add_track
  - sessions_write_clip
  - sessions_set_sections
  - sessions_set_mix
  - sessions_render
---

# Chatmu Studio — Techno

Techno is **one loop that never stops changing**. Harmony is almost nothing; timbre, groove and slow automation are the
composition. The kick and its rumble are the main instrument: if they don't work alone, nothing on top will save the track.

Works in Chatmu Sessions (web) and in any connected DAW. Related: `chatmu-studio-compose-core`, `chatmu-studio-sidechain`,
`chatmu-studio-automation`, `chatmu-studio-sound-design`, `chatmu-mix-by-genre`, `chatmu-studio-genre-house-techno`.

## 1. Brief (ask only what is missing; propose defaults)
| Decision | Options | Default |
|---|---|---|
| Style | peak-time · hypnotic · melodic · dub · acid · Detroit · hard · industrial · electro | peak-time |
| Tempo | dub 115–125 · melodic 120–126 · peak 128–136 · industrial 130–145 · hard 145–160 | 132 |
| Key | minor or phrygian: F, F#, G, A | F minor |
| Low end | rumble · rolling 16ths · off-beat | rumble |
| Use | DJ tool (6–8 min) · short edit (3:30–4:30) | DJ tool |

## 2. Tempo & feel
- Straight and mechanical: swing 0. Only minimal and hardgroove take 52–54% on hats and percussion; the kick never swings.
- Movement comes from polymeter: loops of 3, 5 or 7 sixteenths over the bar of 16.

## 3. Groove grids
Positions are **beats from the start of the pattern** (0 = first beat, 0.25 = one 16th); numbers after a name are GM notes.
Pick the groove of the style; don't merge them.

**Peak-time / driving** (132 BPM, 4/4, 1 bar)
- kick 36: every beat
- clap 39: 1, 3
- open hat 46: the "&" of every beat
- closed hat 42: every 16th, velocity 75 45 60 45
- ride 51: the "&" of every beat, only from the peak on

**Rumble / hypnotic** (130 BPM, 4/4, 1 bar)
- kick 36: every beat
- rumble: the three 16ths after each kick (0.25, 0.5, 0.75, 1.25…)
- open hat 46: the "&" of every beat, or none
- percussion: 0, 0.75, 1.5, 2.25, 3, 3.75, and keep counting every 3 sixteenths across the bar line

**Hard techno** (155 BPM, 4/4, 1 bar)
- kick 36: every beat, distorted, with tail
- bass: the "&" of every beat
- clap 39: 1, 3
- closed hat 42: 0, 0.5, 0.75 of every beat; open hat 46: the "&"

**Dub techno** (120 BPM, 4/4, 1 bar)
- kick 36: every beat, soft
- open hat 46: the "&" of every beat; closed hat 42: every 8th
- rim 37: 1.75, 3.5

**Electro** (128 BPM, 4/4, 1 bar)
- kick 36: 0, 1.75, 2.5
- snare 38: 1, 3; clap 39: 3.5
- closed hat 42: every 16th
- Not four-on-the-floor: 808 kit, syncopated bass, vocoder.

- Kick 115–125 constant. Percussion 50–95 with accents that move. No snare rolls as in trance: the build is filter and density.

## 4. Harmony
| Use | Roman | Example | Rhythm |
|---|---|---|---|
| One-chord drone | i | Fm | 16–64 bars |
| Phrygian push | i – ♭II – i – i | F#m – G – F#m – F#m (F# minor) | 2 bars each |
| Dub stab | i7 or i9 | Cm7 (C minor) | one chord, delay does the rest |
| Melodic techno | i – ♭VI – ♭III – ♭VII | Em – C – G – D (E minor) | 2–4 bars each |
| Detroit | i9 – iv9 | Am9 – Dm9 (A minor) | 4 bars each |
- Changing chord every bar kills the hypnosis. Major cadences and V7 only by accident.

## 5. Bass and rumble
R = root of the key, (n) = length in beats.
- **Rumble**: send the kick to a hall reverb (3–6 s, 100% wet) → saturation → low-pass 150–200 Hz and high-pass 30 Hz → hard
  sidechain from the dry kick. It is heard only between kicks. Tune the kick to the root so the rumble is tonal. If the DAW has no
  routing for it, write a sub on the three 16ths after each kick (0.15 beats, velocity 60–85).
- **Rolling 16ths**: R on 0.25, 0.5, 0.75 of each beat.
- **Off-beat (hard)**: R on the "&", 0.25 beats, short and distorted.
- **Reese pad**: R (4) in bar 1; ♭2 (2) and R (2) in bar 2. Two detuned saws, low-pass 300–800 Hz with a slow LFO, sub apart in mono.
- Only one of them owns the space under 120 Hz. Sub range MIDI 28–41.

## 6. Sequences, stabs and hooks
Degrees count from the tonic of the key.
- **3-step sequence** (F minor): 0 1 · 0.5 1↑ · 0.75 1 · 1.25 1↑ · 1.5 1 · 2 1↑ · 2.25 1 · 2.75 1↑ · 3 1 · 3.5 1↑ · 3.75 1.
- **Acid line** (A minor): 0 1 · 0.25 1↑ · 0.75 1 · 1 ♭3 · 1.5 1 · 1.75 1↑ · 2.25 ♭7↓ · 2.5 1 · 3 1 · 3.25 ♭2 · 3.75 1↑. Accent on 1↑, slide 1→♭3.
- **Melodic arpeggio** (E minor): 16ths 1 5 ♭3↑ 5 · 1 5 ♭3↑ 5 · ♭6 ♭3↑ 1↑ ♭3↑ · 5 ♭3↑ 1↑ ♭3↑, with a dotted-8th delay.
- **Dub stab**: m7 on 0.5 or 1.75, 0.25 beats, delay 3/16 with 50–70% feedback and long dark reverb.
- 1–4 notes are enough. The melody is the cutoff, the resonance and the decay moving over 16–32 bars.
- Voice: a spoken phrase or a processed shout, once every 8 or 16 bars.

## 7. Sounds
- 909 kick, hats, ride and clap; 808 for electro. Clipper on the kick and on the drum bus.
- 303 with 70–90% resonance and high envelope. Modular or mono synth sequences, noise, metal hits, field recordings.
- Hard: rave stabs, hoover, saturated kick with tail. Melodic: analog arpeggio, wide pad, airy voice.

## 8. Automation (this is the arrangement)
- Always have at least one parameter moving: cutoff, resonance, decay, reverb or delay send.
- Long moves: 16–32 bars. Short ones: a send that opens for one beat at the end of a phrase.

## 9. Arrangement
| Section | Bars | What plays |
|---|---|---|
| Intro (DJ) | 32 | kick, hats, percussion; rumble or bass from bar 17 |
| Development 1 | 32–64 | a new layer every 8–16 bars: polymetric percussion, sequence, stab |
| Breakdown | 8–16 (melodic 32) | no kick; drone, pad or the sequence alone, noise rising |
| Build | 8 | filter and resonance opening |
| Peak | 32–64 | everything, sequence open, ride, clap |
| Development 2 | 32 | take out and put back |
| Outro (DJ) | 32 | down to kick and hats |
- There is no verse or chorus. Something enters or leaves every 8 or 16 bars, and only one thing at a time.

## 10. Mix targets
- Kick and rumble own the low end, in mono. Percussion and effects take the width.
- High-pass everything else at 120–200 Hz. Clip before limiting.
- Loudness -7 to -5 LUFS for the club, true peak ≤ -1 dBTP; hard techno louder.

## 11. Styles inside the genre
| Style | BPM | What defines it |
|---|---|---|
| Detroit | 125–135 | string pads with m7 and m9, soul harmony, human groove |
| Minimal | 122–128 | clicks, one note, a lot of air |
| Dub | 115–125 | one m7 stab in endless delay, soft kick, hiss |
| Acid | 130–145 | distorted 303 lines over a 909 |
| Peak-time | 128–136 | huge kick, ride, tense leads, big effects |
| Hypnotic | 128–134 | drones, rumble, polymeter, tribal percussion |
| Melodic | 120–126 | i–♭VI–♭III–♭VII, arpeggios, long emotional breakdown |
| Industrial | 130–145 | atonal, noise, distorted kick, metal |
| Hard | 145–160 | distorted kick, off-beat bass, rave stabs, euphoric breakdown |
| Schranz | 150–165 | compact kick, distorted percussion loops |
| Hardgroove | 135–145 | swung percussion loops, funk samples, ride |
| Electro | 120–135 | broken 808 beat, vocoder, science fiction |

## 12. What ruins it
- A chord progression that changes every bar (except melodic techno), or a pop form with choruses.
- A thin kick, or a kick out of tune with the rumble. Two basses under 120 Hz.
- Strong swing. Fills and snare rolls of trance.
- Eight bars copied with nothing moving.

## Workflow
1. Read the song or project first. Agree the style, tempo, key and progression in one line.
2. **If you have the tools `genre_guide` and `genre_pattern`**, call `genre_guide` `{ genre: "techno" }` and render each part
   with `genre_pattern`, passing `target` = the DAW you write to. Copy those notes exactly; don't retype the times.
   Without them, use the grids of this skill.
3. Write in this order: kick → rumble or bass → hats and percussion → sequence or stab → fills. Load every sound before writing its notes.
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
- Techno repeats on purpose: the change every 4 bars is one note, a filter move or one percussion hit, not a new riff.

## In Chatmu Sessions (web)
- **Song:** `sessions_create` with `bpm`, `key`, `bars`, `genre: "edm"` (it only sets the loudness target) and `swing: 0.5`.
- **Drums:** for peak-time, `sessions_make_beat` with `style: "techno"` writes drums and bass with sections; then change what the
  style asks. For rumble, dub, hard and electro write the layers yourself from section 3, one sound per track. Kit:
  `drums:techno_01` to `techno_04` (genre `"Techno"`). Use only notes the kit lists in `sessions_list_presets`; a pitch it lacks is
  silent: move that part to the closest pad and say so.
- **Sounds:** `sessions_list_presets` with genre `"Techno"`, `"Electronic"` or `"House"`; pads: `"Ambient"`. If there is no 303, use the
  closest mono bass and automate its filter.
- **Notes:** `sessions_write_clip`, `start` and `duration` in beats from the clip start, with the positions above.
- **Structure and mix:** `sessions_set_sections` with section 9, `sessions_set_mix`, one reverb and one delay with
  `sessions_add_return`, `sessions_set_sidechain` from the kick track, and `sessions_set_automation` (`lp_hz`, `send:Reverb`) for section 8.
- **Deliver:** `sessions_render`, read the real LUFS and peaks, then `sessions_open_song`.

## Tell the user (short)
`Peak-time techno · 132 BPM · F minor, one chord · 909 kick with rumble, 16th hats, percussion every 3 sixteenths · 3-step
sequence opening its filter over 16 bars. Playing now. Next: a breakdown, or an acid version?`
