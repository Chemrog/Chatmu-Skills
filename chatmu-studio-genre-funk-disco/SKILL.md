---
name: chatmu-studio-genre-funk-disco
description: >
  Produces funk, disco, boogie, P-funk, go-go, Italo, nu-disco and 70s afrobeat: accent on the
  One, interlocking 16ths, ghost notes, chicken-scratch guitar, octave and slap bass, horn
  stabs, disco strings, one- or two-chord vamps and a real bridge. For modern afrobeats and
  amapiano use chatmu-studio-genre-afrobeats-amapiano; for house use
  chatmu-studio-genre-house-techno. Trigger phrases: "funk", "disco", "nu disco", "boogie",
  "p-funk", "go-go", "italo disco", "slap bass", "funky guitar", "afrobeat clásico", "disco
  strings", "hazme un funk", "canción disco", "funk pop", "algo bailable tipo años 70".
compatibility: chatmu
category: creative
subcategory: studio
shortDesc: "Funk & disco: the One, ghost notes, scratch guitar, octave and slap bass, horn stabs, strings, dorian vamps, breaks"
version: "1.1"
tags: [studio, genre, funk, disco, nu-disco, boogie, p-funk, go-go, groove, slap-bass, sessions, web]
requiresTools:
  - sessions_create
  - sessions_list_presets
  - sessions_add_track
  - sessions_write_clip
  - sessions_set_sections
  - sessions_set_mix
  - sessions_render
---

# Chatmu Studio — Funk and disco

In funk **the groove is the composition**: every player owns different 16ths of the bar, everybody meets on the One, and the
chord hardly moves. Disco takes the same parts, puts the kick on every beat and lets strings and voice carry the drama.

Works in Chatmu Sessions (web) and in any connected DAW. Related: `chatmu-studio-compose-core`,
`chatmu-studio-humanize`, `chatmu-studio-arrangement`, `chatmu-mix-by-genre`, `chatmu-studio-bass-lines`, `chatmu-studio-humanize`.

## 1. Brief (ask only what is missing; propose defaults)
| Decision | Options | Default |
|---|---|---|
| Style | classic funk · disco · boogie · go-go · afrobeat · funk-pop | funk |
| Tempo | go-go 98 · funk 95–115 · boogie 105–118 · disco 110–130 · Hi-NRG 125–135 | 104 (disco 120) |
| Key | E, A, D for bass; disco in A, C, D, F minor or dorian | E dorian |
| Vamp | one chord · two chords | i7–IV9 |
| Lead colour | horns · strings · synth | horns |

## 2. Tempo & feel
- 16th swing: funk 52–58%, go-go 60% or more, disco 50–54%.
- The One is the loudest moment of the bar; leave a hole right after it.
- Ghost notes make the pulse: they are felt, not heard.

## 3. Groove grids
Positions are **beats from the start of the pattern** (0 = first beat, 0.25 = one 16th); numbers after a name are GM notes.
Pick the groove of the style; don't merge them.

**Funk (the One)** (104 BPM, 4/4, 1 bar)
- kick 36: 0, 0.5, 1.75, 2.5, 3.25
- snare 38: 1, 3, ghosts (vel 25–45) 0.5, 1.75, 2.25, 2.75, 3.75
- closed hat 42: every 16th
- Swing 54%; strong kick on beat 1.

**Disco** (120 BPM, 4/4, 1 bar)
- kick 36: every beat
- snare 38: 1, 3
- closed hat 42: 0, 0.25, 0.75, 1, 1.25, 1.75, 2, 2.25, 2.75, 3, 3.25, 3.75
- open hat 46: the "&" of every beat
- Add tambourine or clap to the snare.

**Boogie / electro-funk** (110 BPM, 4/4, 1 bar)
- kick 36: 0, 1.5, 2, 3.5
- clap 39: 1, 3
- closed hat 42: 0, 0.5, 0.75, 1, 1.5, 1.75, 2, 2.5, 2.75, 3, 3.5, 3.75
- Drum machine, big clap, light swing.

**Go-go** (98 BPM, 4/4, 1 bar)
- kick 36: 0, 1.5, 2.5
- snare 38: 1, 3
- conga 63: 0.5, 1, 1.5, 1.75, 2.5, 3, 3.5
- cowbell 56: 0, 0.75, 1.5, 2, 2.75, 3.5
- Swing 60%, continuous, live percussion.

**Afrobeat (70s)** (112 BPM, 4/4, 1 bar)
- kick 36: 0, 1.5, 2.5
- closed hat 42: 0, 0.5, 0.75, 1, 1.5, 1.75, 2, 2.5, 2.75, 3, 3.5, 3.75
- snare 38: 1.5, 3.5, ghosts (vel 25–45) 0.75, 2.25
- shekere 70: every 16th
- Syncopated snare, hats that open, polyrhythm.

- Velocity: One 115–120, backbeat 105–115, ghosts 25–45, 16th hats 45–85 in a moving accent.
- Every 8 bars: a one-beat break or a snare fill with ghosts. A drums-and-bass break is part of the form.

## 4. Harmony
| Use | Roman (against the major scale) | Example | Rhythm |
|---|---|---|---|
| Classic one-chord funk | I7♯9 – I7♯9 – I7♯9 – I7♯9 | E7#9 – E7#9 – E7#9 – E7#9 (E major) | 4–16 bars |
| Dorian funk and disco | i7 – IV9 | Em7 – A9 (E dorian) | 1 bar each |
| Whole-step shuttle | i7 – ii7 | Em7 – F#m7 (E minor) | 1 bar each |
| Classic minor disco | i7 – iv7 – i7 – iv7 | Am7 – Dm7 – Am7 – Dm7 (A minor) | 1 bar each |
| Dramatic disco | i7 – ♭VII – ♭VI – V7 | Cm7 – Bb – Ab – G7 (C minor) | 1 bar each |
| Sophisticated disco (maj9 and m9) | i9 – IV9 – ♭VIImaj9 – ♭IIImaj7 | Em9 – A9 – Dmaj9 – Gmaj7 (E minor) | 1 bar each |
| Post-disco boogie over a tonic pedal | i9 – ♭VII/1 – ♭VImaj9 – V7sus4 | Fm9 – Eb/F – Dbmaj9 – C7sus4 (F minor) | 1 bar each |
| Bridge that breaks the vamp | ii7 – V7 – ii7 – V7 – IV9 – IV9 – V7sus4 – V7 | Em7 – A7 – Em7 – A7 – G9 – G9 – A7sus4 – A7 (D major) | 1 bar each |
| Modern funk-pop | i7 – IV7 – i7 – IV7 | Dm7 – G7 – Dm7 – G7 (D minor) | 1 bar each |

- In funk don't change chord every bar without a reason; the bridge is where harmony really moves.
- Voicings of 3–4 notes in the guitar's top strings (MIDI 60–76): 3, ♭7, 9 or ♯9, no root.
- Boogie uses m9, maj9, 11 and 7sus4 on analog polysynths.

## 5. Bass
R = root of the current chord, numbers = scale degrees over it, ↑/↓ = octave up/down, (n) = length in beats
(no number: short, or held up to the next note if the note after the line says so).
On a minor chord, play 3 as ♭3.
- **Funk with ghosts**: 0 R · 0.5 x · 0.75 R↑ · 1.25 x · 1.5 R · 2 ♭7 · 2.5 x · 2.75 R · 3.25 5 · 3.5 ♭7. x = dead note, vel 30–45
- **Disco octaves**: 0 R · 0.5 R↑ · 1 R · 1.5 R↑ · 2 R · 2.5 R↑ · 3 R · 3.5 R↑. Constant 8ths
- **Slap funk**: 0 R · 0.25 x · 0.5 R↑ · 0.75 x · 1.25 R · 1.5 x · 1.75 R↑ · 2 R · 2.25 x · 2.75 R↑ · 3.25 x · 3.5 R↑ · 3.75 x. Slap on R, pop on R↑, x = dead note
- **Boogie synth bass**: 0 R · 0.75 R · 1.5 R↑ · 2.25 R · 3 ♭7 · 3.5 R. Syncopated, Minimoog colour
- Range MIDI 28–52. The first note lands with the kick on the One; short notes, clear rests.

## 6. Chord parts
C = chord, c or x = muted or soft, D/U = down/up strum, numbers = chord notes (3 = ♭3 on a minor chord), (n) = length in beats.
- **Chicken scratch**: 0 x · 0.25 x · 0.5 C · 0.75 x · 1 x · 1.25 x · 1.5 C · 1.75 x · 2 x · 2.25 C · 2.5 x · 2.75 x · 3 x · 3.25 x · 3.5 C · 3.75 x. Muted 16ths with accents on the chord
- **Clavinet**: 0 C · 0.5 x · 0.75 C · 1.25 x · 1.5 C · 2.25 C · 2.5 x · 3 C · 3.5 x. Percussive riff, wah or filter
- **Horn stabs**: 0 C · 2.5 C · 3 C. Short syncopated hits
- **Disco strings**: 0 C (2) · 3 c · 3.5 c. Pad, then stabs on the off-beat
- Check the grid: if guitar, clavinet and horns share the same 16ths, move one.

## 7. Melody and hook
Degrees count from the tonic of the key, not from the chord.
- **Horn riff** (E minor): 0 1↑ · 0.75 ♭7 · 1.25 1↑ · 2 4 · 2.5 ♭3 · 3 1. Trumpet and sax in unison, staccato.
- **Disco string run** (A minor): 0 1 · 0.25 2 · 0.5 ♭3 · 0.75 4 · 1 5 · 1.25 ♭6 · 1.5 ♭7 · 1.75 1↑ · 2 2↑ · 2.25 ♭3↑ · 2.5 4↑ · 2.75 5↑ · 3 1↑↑ (1). Rising 16ths into the downbeat.
- Riffs of 1–2 bars, minor pentatonic or blues, repeated until they are the hook.
- Call and response: voice and backing voices, or voice and horns.
- Disco: strong diva or falsetto line, chorus repeated like a mantra.

## 8. Sounds
- Bass fingered or slapped with compression; clean single-coil guitar, sometimes wah; clavinet, Rhodes with phaser, Hammond.
- Dry close drums, high-tuned snare. Horns: trumpet, tenor, baritone, trombone. Strings in octaves.
- Boogie and P-funk: Minimoog bass, Oberheim pads, talk box, claps.

## 9. Arrangement
| Section | Bars | What plays |
|---|---|---|
| Intro | 4–8 | drums and bass, or the riff |
| Verse (vamp) | 8–16 | full groove, rhythmic voice |
| Chorus / hook | 8 | backing voices, horns or strings |
| Verse 2 + chorus | 16–24 | one part changes |
| Bridge | 8 | real chord change |
| Breakdown | 8–16 | drums and bass, percussion |
| Final vamp | 16–64 | solos, repeated chorus, fade |
- Build by adding and muting parts of the same groove, not by writing new chords.

## 10. Mix targets
- Bass and drums in front; each part in its own 16ths **and** its own frequency band.
- Funk dry; disco with plate on strings and voice and a solid kick; nu-disco adds sidechain and filters.
- Loudness: vintage -11 to -8 LUFS, nu-funk and nu-disco -8 to -6.

## 11. Styles inside the genre
| Style | BPM | What defines it |
|---|---|---|
| Classic funk | 95–115 | one-chord 9 or 7♯9 vamps; the One, scratch guitar, horns |
| P-funk | 100–110 | heavy slow groove, synth bass, massive choirs |
| Funk rock | 100–130 | 7♯9 with distortion, slap bass |
| Disco | 110–130 | m7 loops, ii–V; four-on-the-floor, octave bass, strings, diva voice |
| Euro / Italo disco | 115–130 | minor synth arpeggios, i–♭VI–♭VII, sequencer, vocoder |
| Hi-NRG | 125–135 | fast, dramatic minor, 16th octave bass |
| Boogie / post-disco | 105–118 | m9 and maj9, drum machine, claps, synth bass |
| Electro-funk | 100–120 | 808, vocoder, talk box, minor vamps |
| Minneapolis | 100–125 | synths play the horn parts, dry LinnDrum, falsetto |
| Go-go | 90–110 | swung congas and cowbell, never stops, call and response |
| Afrobeat | 100–130 | one or two dorian chords, interlocking guitars, horns, long form |
| Modern funk | 95–115 | dry precise groove, jazz chords, bass in front |
| Funk-pop / disco-pop | 105–120 | dorian i7–IV7, pop form, modern drums |

## 12. What ruins it
- Every instrument on the same 16ths.
- Flat velocities or rigid quantizing with no ghosts.
- Distorted guitars (funk rock excepted).
- Chords that change so often that the groove can't settle.

## Workflow
1. Read the song or project first. Agree the style, tempo, key and progression in one line.
2. **If you have the tools `genre_guide` and `genre_pattern`**, call `genre_guide` `{ genre: "funk-disco" }` and render each part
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
- The riff is part of the groove here: keep it even when they only ask for a groove.

## In Chatmu Sessions (web)
- **Song:** `sessions_create` with `bpm`, `key`, `bars`, `genre: "pop"` (it only sets the loudness target) and `swing: 0.5`.
  Its swing moves only the "&" 8ths, so write the 16th swing yourself: move the off 16ths (0.25, 0.75…) +0.02–0.04 beats.
- **Drums:** `sessions_make_beat` has no style for this genre, so write the layers yourself from section 3. Do not use its `house` style for disco: it has no octave bass, scratch guitar or strings.
  One sound per track (Kick, Snare, Hats, Perc…) in one Drums group. Kit: funk `drums:funk_01` (genre `"Funk"`); disco `drums:house_01` or `general_01`; boogie `general_02`. Use only notes the kit lists in
  `sessions_list_presets`; a pitch it lacks is silent. Without ride, crash, china, toms or hand percussion, move that part to
  the closest pad (51, 49 or 46 for cymbals; 43/45/47 for toms; 44 or 39 for tambourine and shaker) and say so.
- **Sounds:** `sessions_list_presets`: `"Funk"` has brass, synths, one bass, one guitar and one keys. Complete with `"R&B"` keys and guitar, `"Jazz"` brass and `"Cinematic"` or `"R&B"` strings.
- **Notes:** `sessions_write_clip`, `start` and `duration` in beats from the clip start, with the positions above.
- **Structure and mix:** `sessions_set_sections` with section 9, `sessions_set_mix`, one reverb and one delay with `sessions_add_return`.
- **Deliver:** `sessions_render`, read the real LUFS and peaks, then `sessions_open_song`.

## Tell the user (short)
`Funk · 104 BPM · E dorian · Em7–A9 vamp · the One hard, ghost notes, scratch guitar and clavinet in different 16ths, horn riff
answering, ii–V bridge. Next: vocal hook, or a disco version at 120 with strings?`
