---
name: chatmu-studio-genre-punk
description: >
  Produces punk: 77 punk, pop-punk, skate punk, hardcore, emo, post-hardcore and ska-punk, with
  fast power chords in downstrokes, double-time drums, palm-muted verses, open sing-along
  choruses with gang vocals, half-time mosh parts and songs of 2–3 minutes. For slower rock or
  riff rock use chatmu-studio-genre-rock. Trigger phrases: "punk", "punk rock", "pop punk",
  "skate punk", "hardcore punk", "emo", "post-hardcore", "ska punk", "gang vocals", "fast power
  chords", "d-beat", "hazme un punk", "canción punk", "pop punk en español", "algo rápido y con
  actitud".
compatibility: chatmu
category: creative
subcategory: studio
shortDesc: "Punk: fast power-chord downstrokes, double-time drums, sing-along choruses, gang vocals, half-time mosh, short songs"
version: "1.1"
tags: [studio, genre, punk, pop-punk, hardcore, emo, ska-punk, guitar, power-chords, sessions, web]
requiresTools:
  - sessions_create
  - sessions_list_presets
  - sessions_add_track
  - sessions_write_clip
  - sessions_set_sections
  - sessions_set_mix
  - sessions_render
---

# Chatmu Studio — Punk

Punk is **speed, three or four chords and a chorus a crowd can shout**. Everything arrives early: short intro, chorus before
0:45, dead stop at the end. Energy comes from the drums' double-time and constant downstrokes, not from layers.

Works in Chatmu Sessions (web) and in any connected DAW. Related: `chatmu-studio-compose-core`,
`chatmu-studio-humanize`, `chatmu-studio-arrangement`, `chatmu-mix-by-genre`, `chatmu-studio-genre-rock`, `chatmu-studio-hook-melody`.

## 1. Brief (ask only what is missing; propose defaults)
| Decision | Options | Default |
|---|---|---|
| Style | 77 punk · pop-punk · skate · hardcore · emo · ska-punk | pop-punk |
| Tempo | 77 at 170 · pop-punk 180 · skate 200 · hardcore 220 · ska-punk 165 | 180 |
| Key | guitar majors E, A, D, G, C; minor for emo | D major |
| Verse / chorus feel | double-time → open backbeat · the reverse | double-time verse, open chorus |
| Bridge | half-time · none | half-time |

## 2. Tempo & feel
- Swing 0, slightly on top of the beat (snare 3–5 ms early).
- Double-time = snare on every "&". Half-time = snare on beat 3 only. Changing between them is the arrangement.

## 3. Groove grids
Positions are **beats from the start of the pattern** (0 = first beat, 0.25 = one 16th); numbers after a name are GM notes.
Pick the groove of the style; don't merge them.

**Punk beat** (175 BPM, 4/4, 1 bar)
- kick 36: 0, 2, 2.5
- snare 38: 1, 3
- closed hat 42: every 8th
- Ride or crash in 8ths in the chorus.

**Double-time / skate** (200 BPM, 4/4, 1 bar)
- kick 36: every beat
- snare 38: the "&" of every beat
- crash 49: every 8th
- Snare on every "&".

**Mosh part (half-time)** (180 BPM, 4/4, 2 bars)
- kick 36: 0, 1.5, 4, 5.5, 6.5
- snare 38: 2, 6
- china 52: every beat
- Guitar chugs in unison with the kick.

**Ska-punk** (165 BPM, 4/4, 1 bar)
- kick 36: 0, 2
- snare 38: 1, 3
- open hat 46: the "&" of every beat
- Guitar upstrokes on the "&"; switch to double-time in the chorus.

- Velocity: kick 105–118, snare 112–124, cymbals 90–108, all with ±6 variation.
- Snare or tom fill in the last bar of every 8. Full-band **stops** of 1–2 beats before the chorus.

## 4. Harmony
| Use | Roman (against the major scale) | Example | Rhythm |
|---|---|---|---|
| 77 punk | I5 – IV5 – V5 – IV5 | A5 – D5 – E5 – D5 (A major) | 1 bar each |
| Pop-punk standard | I5 – V5 – vi5 – IV5 | C5 – G5 – A5 – F5 (C major) | 1 bar each |
| Choruses that lift off | IV5 – I5 – V5 – vi5 | G5 – D5 – A5 – B5 (D major) | 1 bar each |
| Street punk, mixolydian | I5 – ♭VII5 – IV5 – I5 | E5 – D5 – A5 – E5 (E major) | 1 bar each |
| Garage energy with ♭III | I5 – ♭III5 – IV5 – I5 | G5 – Bb5 – C5 – G5 (G major) | 1 bar each |
| Fast hardcore | i5 – ♭VII5 – ♭VI5 – ♭VII5 | E5 – D5 – C5 – D5 (E minor) | ½ bar each |
| Emo, post-hardcore | i – ♭VI – ♭III – ♭VII | Bm – G – D – A (B minor) | 1 bar each |
| Ska-punk | I – IV – V – IV | Bb – Eb – F – Eb (Bb major) | 1 bar each |

- Power chords (root–5th–octave) for everything distorted. Full triads only for ska upstrokes; add9 and sus2 only in clean emo parts.
- 3–4 chords per song. The chorus may reuse the verse chords in another order.
- Optional whole-step lift for the last chorus.

## 5. Bass
R = root of the current chord, numbers = scale degrees over it, ↑/↓ = octave up/down, (n) = length in beats
(no number: short, or held up to the next note if the note after the line says so).
On a minor chord, play 3 as ♭3.
- **Root 8ths**: R on every 8th. Pick, all downstrokes, glued to the guitar
- **Melodic punk walk**: 0 R · 0.5 R · 1 3 · 1.5 5 · 2 6 · 2.5 5 · 3 3 · 3.5 R. Pop-punk and skate
- **Ska walk**: 0 R · 1 3 · 2 5 · 3 6 · 3.5 5. Quarters, melodic
- Range MIDI 28–47, bright with some overdrive: in punk the bass must be heard.

## 6. Chord parts
C = chord, c or x = muted or soft, D/U = down/up strum, numbers = chord notes (3 = ♭3 on a minor chord), (n) = length in beats.
- **Downstrokes**: D on every 8th. Constant power chords
- **Palm mute to open**: 0 c · 0.5 c · 1 c · 1.5 c · 2 C · 2.5 C · 3 C (0.5) · 3.5 C. c muted in the verse, C open going into the chorus
- **Ska upstroke**: 0.5 U · 1.5 U · 2.5 U · 3.5 U. Short and dry
- Two takes, hard left and right. A third guitar plays octaves or a simple melody only in the chorus.

## 7. Melody and hook
Degrees count from the tonic of the key, not from the chord.
- **Whoa-oh gang vocal** (C major): 0 5 (1) · 1 6 (0.5) · 1.5 5 (0.5) · 2 3 (1) · 3 2 (0.5) · 3.5 1 (0.5) · 4 3 (1) · 5 2 (0.5) · 5.5 1 (0.5) · 6 6↓ (1) · 7 1 (1). Group singing, long notes.
- **Pop-punk verse** (D major): 0 3 · 0.25 3 · 0.5 3 · 1 3 · 1.25 2 · 1.5 1 · 2 3 · 2.25 3 · 2.5 3 · 3 5 (0.5) · 3.5 3. Repeated notes, nasal and rhythmic.
- Short direct phrases, simple rhymes, the title at the start or end of the chorus.
- Chorus: major pentatonic, a 4th or more above the verse, with a harmony a 3rd up.
- Solos are 4–8 bars and singable.

## 8. Sounds
- Humbucker guitar into a cranked amp, medium-high gain. Snare sharp, open cymbals, room compression.
- Voice doubled with light saturation; gang vocals: 6 or more voices panned wide.
- Ska-punk adds trumpet, trombone and sax in unison; celtic punk adds accordion, banjo or fiddle.

## 9. Arrangement
| Section | Bars | What plays |
|---|---|---|
| Intro | 4–8 | riff or count-in and full band |
| Verse 1 | 8–16 | palm mute or double-time |
| Pre (optional) | 4 | crescendo |
| Chorus | 8 | open chords, crash, gang vocals |
| Verse 2 + chorus | 16–24 | small variation |
| Bridge | 8 | half-time, breakdown or quiet |
| Last chorus x2 | 16 | maximum energy |
| End | 1–2 | dead stop or feedback |
- Total 2:00–3:00; hardcore under 2:00.

## 10. Mix targets
- Guitars wide, high-passed at 90 Hz; bass bright in the centre; voice and snare on top.
- Pop-punk polished and tight; 77 and hardcore rawer, with room.
- Loudness -8 to -6 LUFS.

## 11. Styles inside the genre
| Style | BPM | What defines it |
|---|---|---|
| 77 punk | 150–190 | I–IV–V, mixolydian; accelerated rock beat, raw guitars |
| Hardcore | 180–250 | chromatic fast power chords; frantic double-time, mosh parts, shouted |
| Pop-punk | 150–200 | I–V–vi–IV, IV–I–V–vi; polished, nasal voice, half-time bridge |
| Skate / melodic hardcore | 180–220 | major with minor turns; constant double-time, harmonies in 3rds |
| Post-hardcore | 120–180 | dissonance, add9; quiet-loud, tempo changes, clean and screamed |
| Emo (2000s) / screamo | 140–180 | i–♭VI–♭III–♭VII; pop-punk with more dynamics |
| Ska-punk | 150–200 | I–IV–V, ii–V; upstrokes, horns, walking bass |
| Oi! / street | 140–180 | simple shout-along choruses, mid tempo, marching |
| Crust / D-beat | 160–200 | dark minor and chromatic; galloping D-beat, dirty distortion |
| Garage / proto-punk | 120–170 | three chords, fuzz, organ, lo-fi |
| Folk / celtic punk | 120–200 | folk tunes at punk speed; polka or 6/8, accordion, banjo, pipes |
| Riot grrrl | 140–190 | raw simple power chords, shouted, direct |
| Easycore | 160–200 | pop-punk with metalcore riffs and breakdowns |

## 12. What ruins it
- Extended chords through distortion; long virtuoso solos; long intros.
- The same drum feel for the whole song.
- A chorus nobody can sing back after one listen.
- Over-polishing raw punk or hardcore.

## Workflow
1. Read the song or project first. Agree the style, tempo, key and progression in one line.
2. **If you have the tools `genre_guide` and `genre_pattern`**, call `genre_guide` `{ genre: "punk" }` and render each part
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
  Its swing moves only the "&" 8ths, so keep it at 0.5.
- **Drums:** `sessions_make_beat` has no style for this genre, so write the layers yourself from section 3.
  One sound per track (Kick, Snare, Hats, Perc…) in one Drums group. Kit: `drums:general_01` or `general_02` (genre `"General"`). Use only notes the kit lists in
  `sessions_list_presets`; a pitch it lacks is silent. Without ride, crash, china, toms or hand percussion, move that part to
  the closest pad (51, 49 or 46 for cymbals; 43/45/47 for toms; 44 or 39 for tambourine and shaker) and say so.
- **Sounds:** `sessions_list_presets`: there is no Punk genre and no distorted guitar. Use a `"Pop"` or `"Indie"` Guitar with saturation and tell the user it is a **sketch**: the real guitar should be recorded. Bass: `"Indie"`; ska horns: `"Funk"` or `"Jazz"` Brass; gang vocals: record them or use `"Pop"` Vocal.
- **Notes:** `sessions_write_clip`, `start` and `duration` in beats from the clip start, with the positions above.
- **Structure and mix:** `sessions_set_sections` with section 9, `sessions_set_mix`, one reverb and one delay with `sessions_add_return`, and `sessions_add_insert` `saturation` (drive 15–22, tone 6000–8000) on guitars and bass.
- **Deliver:** `sessions_render`, read the real LUFS and peaks, then `sessions_open_song`.

## Tell the user (short)
`Pop-punk · 180 BPM · D major · verse D5–A5–B5–G5 palm-muted in double-time, chorus G5–D5–A5–B5 open with whoa-ohs, half-time
bridge, 2:30. Guitars are a sketch until you record them. Next: chorus lyrics, or a faster skate version?`
