---
name: chatmu-studio-genre-metal
description: >
  Produces metal, riff first: heavy, thrash, death, black, doom, power, djent, metalcore and nu
  metal, with pedal-tone riffs on the low string, power chords, double kick, gallop, skank,
  blast beats and half-time breakdowns, all locked to the guitar. For classic, hard or
  alternative rock use chatmu-studio-genre-rock. Trigger phrases: "metal", "heavy metal",
  "thrash metal", "death metal", "black metal", "doom metal", "metalcore", "djent", "nu metal",
  "power metal", "blast beat", "breakdown", "double kick", "hazme un metal", "riff de metal",
  "metal pesado", "doble bombo".
compatibility: chatmu
category: creative
subcategory: studio
shortDesc: "Metal, riff first: pedal riffs with ♭2 and ♭5, power chords, gallop, blast and double kick, half-time breakdowns"
version: "1.2"
tags: [studio, genre, metal, heavy-metal, thrash, metalcore, djent, doom, guitar, riff, sessions, web]
requiresTools:
  - sessions_create
  - sessions_list_presets
  - sessions_add_track
  - sessions_write_clip
  - sessions_set_sections
  - sessions_set_mix
  - sessions_render
---

# Chatmu Studio — Metal

In metal **the riff is the song**. Write 1–2 bars on the low open string, lock kick and bass to it, and build contrast with
speed, density and half-time. Chords are power chords; the menace comes from ♭2 and ♭5.

Works in Chatmu Sessions (web) and in any connected DAW. Related: `chatmu-studio-compose-core`,
`chatmu-studio-humanize`, `chatmu-studio-arrangement`, `chatmu-mix-by-genre`, `chatmu-studio-genre-rock`, `chatmu-studio-bass-lines`.

## 1. Brief (ask only what is missing; propose defaults)
| Decision | Options | Default |
|---|---|---|
| Style | heavy · thrash · metalcore · djent · doom · black · death · power | metalcore |
| Tempo | doom 50–80 · djent 100–140 · heavy 110–170 · thrash 160–220 · black/death 180–250 | 140 |
| Tonic = tuning | E standard · Drop D · Drop C · B (7 strings) · F# (8 strings) | C (Drop C) |
| Chorus | clean and melodic · screamed | clean |
| Breakdown | yes · no | yes |

## 2. Tempo & feel
- Everything straight and exactly on the grid; humanize velocity ±5, timing ±3 ms at most.
- The gallop is one 8th plus two 16ths. Half-time is the heaviest tempo change available.

## 3. Groove grids
Positions are **beats from the start of the pattern** (0 = first beat, 0.25 = one 16th); numbers after a name are GM notes.
Pick the groove of the style; don't merge them.

**Double kick (heavy, power)** (160 BPM, 4/4, 1 bar)
- kick 36: every 16th
- snare 38: 1, 3
- crash 49: every beat
- Crash or ride on every beat.

**Gallop** (150 BPM, 4/4, 1 bar)
- kick 36: 0, 0.5, 0.75, 1, 1.5, 1.75, 2, 2.5, 2.75, 3, 3.5, 3.75
- snare 38: 1, 3
- closed hat 42: every 8th
- Kick, bass and guitars in unison.

**Thrash / skank** (200 BPM, 4/4, 1 bar)
- kick 36: every beat
- snare 38: the "&" of every beat
- closed hat 42: every 8th
- Snare on every "&".

**Blast beat** (220 BPM, 4/4, 1 bar)
- kick 36: every 8th
- snare 38: every off 16th (0.25, 0.75, …)
- ride 51: every 8th
- Traditional: kick and snare alternate. Hammer blast: both together on 8ths.

**Breakdown (half-time)** (140 BPM, 4/4, 2 bars)
- kick 36: 0, 0.75, 1.5, 2.75, 3.25, 4, 4.75, 5.5, 6, 7, 7.25, 7.5, 7.75
- snare 38: 2, 6
- china 52: every beat
- The kick copies the guitar chugs; the silences weigh as much as the hits.

**Doom** (64 BPM, 4/4, 1 bar)
- kick 36: 0, 2.5
- snare 38: 2
- crash 49: 0
- ride 51: every beat
- Slow, long crash, lots of space.

- Velocity: kick 105–120 (16ths alternate 112/104), snare 115–125, cymbals 85–105.
- The kick follows the riff's accents: write the riff first, then the kick.
- Fills: toms in 16ths over the last 1–2 beats; crash on the first beat after.

## 4. Harmony
| Use | Roman (against the major scale) | Example | Rhythm |
|---|---|---|---|
| Epic heavy, trad and power | i5 – ♭VI5 – ♭VII5 – i5 | E5 – C5 – D5 – E5 (E minor) | 1 bar each |
| Thrash, death and metalcore pedal riff | i5 – ♭II5 – i5 – ♭II5 | E5 – F5 – E5 – F5 (E minor) | ½ bar each |
| Tritone riff, doom and thrash | i5 – i5 – ♯iv5 – i5 | E5 – E5 – A#5 – E5 (E minor) | ½ bar each |
| Chromatic thrash and death | i5 – ♭II5 – II5 – ♭III5 | D5 – Eb5 – E5 – F5 (D minor) | 1 beat each |
| Neoclassical, power | i – iv – V7 – i | Am – Dm – E7 – Am (A minor) | 1 bar each |
| Endings and power or melodeath choruses | ♭VI – ♭VII – i – i | A – B – C#m – C#m (C# minor) | 1 bar each |
| Black metal tremolo | i – ♭VI – ♭III – ♭VII | Bm – G – D – A (B minor) | 2 bars each |
| Clean metalcore chorus | ♭VI – ♭III – ♭VII – i | A – E – B – C#m (C# minor) | 1 bar each |
| Clean djent section | iadd9 – ♭VImaj7♯11 – ♭IIIadd9 – ♭VIIsus2 | Bmadd9 – Gmaj7#11 – Dadd9 – Asus2 (B minor) | 1 bar each |
| Slow descending doom | i5 – ♭VII5 – ♭VI5 – V5 | C5 – Bb5 – Ab5 – G5 (C minor) | 2 bars each |

- High-gain guitars play **root–5th(–octave) only**: a 3rd under distortion turns to mud. Exceptions: black metal triads and clean djent chords.
- Scales: phrygian (♭2), locrian (♭5), harmonic minor (♭6–7).
- Harmonised leads: second guitar a diatonic 3rd above or below.

## 5. Bass
R = root of the current chord, numbers = scale degrees over it, ↑/↓ = octave up/down, (n) = length in beats
(no number: short, or held up to the next note if the note after the line says so).
On a minor chord, play 3 as ♭3.
- **Unison with the riff**: 0 R · 0.25 R · 0.5 ♭2 · 0.75 R · 1 R · 1.25 ♭3 · 1.5 R · 1.75 R · 2 ♭2 · 2.25 R · 2.5 R · 2.75 5↓ · 3 R · 3.25 R · 3.5 ♭2. Pick and overdrive
- **Gallop**: 0 R · 0.5 R · 0.75 R · 1 R · 1.5 R · 1.75 R · 2 R · 2.5 R · 2.75 R · 3 R · 3.5 R · 3.75 R. Locked to the kick
- **Breakdown chug**: 0 R · 0.75 R · 1.5 R · 2.5 R · 3 R. Under the breakdown groove, copy its kick positions instead so both hit together
- ♭2 and ♭5 belong over the tonic pedal. When the guitar moves to another root, the bass moves with it on the same hit, breakdown included.
- Bass doubles the riff one octave below. Split it: clean sub under 120 Hz, distorted mids above.

## 6. Chord parts
C = chord, c or x = muted or soft, D/U = down/up strum, numbers = chord notes (3 = ♭3 on a minor chord), (n) = length in beats.
- **Chug and accent**: 0 c · 0.25 c · 0.5 c · 0.75 C · 1.25 c · 1.5 c · 1.75 C · 2.25 c · 2.5 c · 2.75 c · 3 C (0.75). c = palm-muted low open string, C = open power chord
- **Tremolo picking**: C on every 16th. One triad or note held across the bar
- **Djent cycle of 5**: 0 C · 0.5 c · 1.25 C · 1.75 c · 2.5 C · 3 c · 3.75 C · 4.25 c · 5 C · 5.5 c · 6.25 C · 6.75 c · 7.5 C. Two bars: a five-16th cycle over 4/4 drums
- Muted chugs last 0.1–0.15 beats at velocity 80–95; accents ring and hit 110–120.

## 7. Melody and hook
Degrees count from the tonic of the key, not from the chord.
- **Phrygian pedal riff** (E minor): 0 1 · 0.25 1 · 0.5 ♭2 · 0.75 1 · 1 1 · 1.25 ♭3 · 1.5 1 · 1.75 1 · 2 ♭2 · 2.25 1 · 2.5 1 · 2.75 5↓ · 3 1 · 3.25 1 · 3.5 ♭2. Palm mute the 1s, accent the other notes.
- **Tritone riff (doom)** (E minor): 0 1 (1) · 1 5 (1) · 2 ♭5 (2) · 4 1 (1) · 5 ♭3 (1) · 6 ♭2 (1) · 7 1 (1). Long notes, low tuning.
- **Harmonised lead** (E minor): 0 5 · 0.5 4 · 1 ♭3 · 1.5 4 · 2 5 · 2.5 ♭6 · 3 5 · 3.5 4. Write the second guitar a diatonic 3rd below.
- Riff form: A A B A, or A with a different last half bar on the repeat.
- Clean choruses climb over ♭VI–♭III–♭VII–i in long notes; the verse stays rhythmic.
- Solo of 8–16 bars, mostly harmonic minor; end it with the harmonised lead.

## 8. Sounds
- Rhythm guitars: tight high gain, less gain than you think, 2–4 takes hard left and right.
- Kick with click at 3–5 kHz so 16ths are heard; snare sharp; china and crash for breakdowns.
- Strings, choir or synth pads only as a layer behind the riff.

## 9. Arrangement
| Section | Bars | What plays |
|---|---|---|
| Intro | 4–16 | main riff or clean atmosphere |
| Verse | 8–16 | verse riff, voice |
| Pre | 4–8 | rhythm change |
| Chorus | 8 | open chords, big melody |
| Verse 2 + pre + chorus | 24–32 | variation of the riff |
| Solo | 8–16 | harmonised lead |
| Breakdown | 8–16 | half-time, chugs, one bar of silence or voice before it |
| Final chorus / outro | 8–16 | chorus doubled, main riff to end |
- Give each riff a different rhythm; if two feel the same, cut one.

## 10. Mix targets
- High-pass guitars at 80–100 Hz, low-pass at 10–12 kHz, cut 2–4 dB around 300 Hz.
- Kick 60 Hz + 4 kHz click; bass owns 60–120 Hz; snare 200 Hz + 5 kHz.
- Loudness -8 to -6 LUFS modern; doom and black stay more dynamic.

## 11. Styles inside the genre
| Style | BPM | What defines it |
|---|---|---|
| Heavy (traditional) | 110–170 | aeolian i–♭VI–♭VII, harmonised 3rds; gallop, high voice, present bass |
| Thrash | 160–220 | chromatic, phrygian, tritone; skank beat, fast palm mutes on E |
| Death | 160–240 | atonal and low-tuned; blast, double kick, growls |
| Melodic death | 140–200 | melodic harmonised minor leads; double kick, gallop, keyboards |
| Black | 180–250 | tremolo minor triads; blast, raw sound, cold keyboards |
| Doom | 50–80 | slow tritone riffs, fuzz, space |
| Power | 140–200 | harmonic minor and epic major; constant double kick, high clean voice, choirs |
| Progressive | 70–200 (changing) | modal, odd meters, tempo changes, long sections |
| Djent | 100–140 | one-note syncopated chugs over 4/4, clean madd9 and maj7♯11 ambience |
| Metalcore | 120–180 | phrygian verses, pop choruses in minor, breakdowns, screams and clean voice |
| Deathcore | 120–220 | dissonant, extreme breakdowns, orchestral hits |
| Nu metal | 90–110 | one-chord groove riffs, hip hop feel, scratches, rap |
| Groove | 90–130 | blues-based heavy riffs at mid tempo, pinch harmonics |
| Symphonic | 100–160 | orchestra and choir over double kick and gallop |

## 12. What ruins it
- 3rds in distorted rhythm guitars; too much gain.
- Kick that ignores the riff, or with no click in fast 16ths.
- The same density from start to finish: no half-time, no space.
- Fully distorted bass with no clean sub.

## Workflow
1. Read the song or project first. Agree the style, tempo, key and progression in one line.
2. **If you have the tools `genre_guide` and `genre_pattern`**, call `genre_guide` `{ genre: "metal" }` and render each part
   with `genre_pattern`, passing `target` = the DAW you write to. Copy those notes exactly; don't retype the times.
   Without them, use the grids of this skill.
3. Write in this order: drums → bass → chords → hook → fills. Load every sound before writing its notes.
4. In a DAW, follow the tool names of that DAW's compose skill. Convert beats to seconds (beats × 60 ÷ BPM) only if its note tool asks for seconds.
5. Turn the loop into sections (section 9): each one adds, removes or changes something, with a fill every 4 or 8 bars.
6. Rough levels, listen, fix, run the check below, then report the real values.

## Real instruments (say it once per song)
Look first at the instruments and libraries the user already has (Kontakt, amp simulators or others) and use the best one for the
distorted guitars, the bass and the drums. An electric piano or a clean synth is not a metal guitar: say that it is a sketch.
- They have a good library or amp simulator: say which one you used, or suggest it for the guitars and the bass.
- They don't: say that this is a guide for the song, and suggest a metal guitar library with an amp simulator or recording the real
  guitars and bass.

## Check before you say it is ready
- **Every track sounds.** Load an instrument on each track before writing its notes, and check that it plays across the range of
  that part: some presets are a single sample and answer to one note only.
- **Every note fits its chord.** If you have `arrangement_check`, call it without `tracks` to get the exact notes of each chord, and
  after writing with every clip that plays together. Fix each error in the clip and repeat until it says `pass`. An error is not a
  false positive: fix it or declare the intention.
- **Full clips.** The riff, the bass and the drums fill every bar of their clips: 4 bars announced are 4 bars written, not 2 and silence.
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
- **Sounds:** `sessions_list_presets`: there is no Metal genre and no distorted guitar. Use a `"Pop"` or `"Indie"` Guitar (character Dark) or a `"Synthwave"`/`"Techno"` Bass with saturation, and tell the user it is a **sketch of the riff**: the real guitar has to be recorded or played through an amp in a DAW. Bass: `"Indie"`; choir and strings: `"Cinematic"`.
- **Notes:** `sessions_write_clip`, `start` and `duration` in beats from the clip start, with the positions above.
- **Structure and mix:** `sessions_set_sections` with section 9, `sessions_set_mix`, one reverb and one delay with `sessions_add_return`, and `sessions_add_insert` `saturation` (drive 18–28, tone 5000–7000) on guitars and bass.
- **Deliver:** `sessions_render`, read the real LUFS and peaks, then `sessions_open_song`.

## Tell the user (short)
`Metalcore · 140 BPM · C (Drop C) · phrygian pedal riff on the low string, kick locked to it, chorus A♭–E♭–B♭–Cm, half-time
breakdown. Guitars are a sketch until you record them. Next: harmonised lead, or a faster thrash verse?`
