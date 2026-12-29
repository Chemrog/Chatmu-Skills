---
name: chatmu-studio-genre-folk
description: >
  Produces folk, singer-songwriter, indie folk, stomp-clap folk-pop, celtic, americana and Latin
  American nueva canción: fingerpicking and strumming patterns, open chords with anchor notes,
  modal and descending-bass progressions, narrow singable melodies, strophic storytelling and
  arrangements that grow in layers. For country with a full band use
  chatmu-studio-genre-country. Trigger phrases: "folk", "folk song", "singer-songwriter", "indie
  folk", "americana", "acoustic song", "fingerpicking", "stomp clap", "celtic", "nueva canción",
  "hazme un folk", "canción acústica", "cantautor", "trova", "balada con guitarra".
compatibility: chatmu
category: creative
subcategory: studio
shortDesc: "Folk & acoustic: Travis picking, strums, open and modal chords, strophic storytelling, stomp-clap, layered builds"
version: "1.1"
tags: [studio, genre, folk, acoustic, singer-songwriter, indie-folk, americana, celtic, fingerpicking, nueva-cancion, sessions, web]
requiresTools:
  - sessions_create
  - sessions_list_presets
  - sessions_add_track
  - sessions_write_clip
  - sessions_set_sections
  - sessions_set_mix
  - sessions_render
---

# Chatmu Studio — Folk and americana

Folk is **words first**. One instrument and one voice must already be enough; everything else enters because the story needs
it. Melodies are narrow so anyone can sing them, and the guitar's open strings glue the chords together.

Works in Chatmu Sessions (web) and in any connected DAW. Related: `chatmu-studio-compose-core`,
`chatmu-studio-humanize`, `chatmu-studio-arrangement`, `chatmu-mix-by-genre`, `chatmu-studio-lyrics-prosody`, `chatmu-studio-genre-country`.

## 1. Brief (ask only what is missing; propose defaults)
| Decision | Options | Default |
|---|---|---|
| Style | singer-songwriter · indie folk · stomp-clap · celtic · americana · nueva canción | singer-songwriter |
| Tempo | ballad 55–80 · picking 80–110 · stomp-clap 100–125 · jig 110–130 (dotted quarter) | 84 |
| Key | open-string keys G, D, C, A, E, with capo to fit the voice | G major |
| Accompaniment | Travis picking · strum · ballad arpeggio | Travis picking |
| Size | voice + guitar · grows to a band | grows in layers |

## 2. Tempo & feel
- Mostly straight; fingerpicking may swing slightly (up to 55%).
- Let it breathe: velocity ±12, timing ±12 ms, small slow-downs at the end of a verse.

## 3. Groove grids
Positions are **beats from the start of the pattern** (0 = first beat, 0.25 = one 16th); numbers after a name are GM notes.
Pick the groove of the style; don't merge them.

**Stomp-clap (folk-pop)** (110 BPM, 4/4, 1 bar)
- kick 36: every beat
- clap 39: 1, 3
- tambourine 54: every 8th
- Foot drum, claps, tambourine; no hi-hat.

**Soft folk rock** (96 BPM, 4/4, 1 bar)
- kick 36: 0, 2, 2.5
- snare 38: 1, 3
- closed hat 42: every 8th
- Brushes or light sticks.

**Celtic jig (6/8)** (120 BPM, 6/8 as triplets, 2 bars)
- bodhrán (low tom) 41: shuffle: every beat and its last triplet (0, 0.667, 1, 1.667, …)
- kick 36: 0, 2
- Written here as triplets: 4 pulses = 2 bars of 6/8, BPM is the dotted quarter.

- Velocity: foot drum 85–105, claps 80–100 (3 or more layered), brushes 40–70.
- Many folk songs need **no drums**: ask yourself what they add before writing them.

## 4. Harmony
| Use | Roman (against the major scale) | Example | Rhythm |
|---|---|---|---|
| Traditional, protest, campfire | I – IV – I – V | G – C – G – D (G major) | 1–2 bars each |
| Modern, anchor notes on top | I – IVadd9 – vi7 – Vsus4 | G – Cadd9 – Em7 – Dsus4 (G major) | 1 bar each |
| Descending bass ballad | I – V/7 – vi – I/5 – IV – I/3 – ii – V | C – G/B – Am – C/G – F – C/E – Dm – G (C major) | 2 beats each |
| Stomp-clap folk-pop | I – V – vi – IV | C – G – Am – F (C major) | 1 bar each |
| Celtic mixolydian | I – ♭VII – I – ♭VII | D – C – D – C (D major) | 1 bar each |
| Celtic dorian | i – IV – i – ♭VII | Em – A – Em – D (E dorian) | 1 bar each |
| Folk waltz | I – IV – I – V – I – IV – V – I | D – G – D – A – D – G – A – D (D major) | 1 bar of 3/4 each |
| Indie folk | Imaj7 – IVadd9 – vi7 – IVadd9 | Fmaj7 – Bbadd9 – Dm7 – Bbadd9 (F major) | 1 bar each |
| Murder ballad, dark folk | i – ♭VII – ♭VI – ♭VII | Am – G – F – G (A minor) | 1 bar each |
| Nueva canción (harmonic minor) | i – iv – V7 – i | Em – Am – B7 – Em (E minor) | 1 bar each |

- Anchor notes: keep D and G (MIDI 62 and 67) ringing on top while G–Cadd9–Em7–Dsus4 move below.
- Verses share the same chords: the story moves, the music stays. Inversions give a singing bass line.
- Colours: sus2, sus4, add9 as hammer-ons; maj7 only in indie folk.

## 5. Bass
R = root of the current chord, numbers = scale degrees over it, ↑/↓ = octave up/down, (n) = length in beats
(no number: short, or held up to the next note if the note after the line says so).
On a minor chord, play 3 as ♭3.
- **Alternating thumb (Travis)**: 0 R · 1 5↓ · 2 R · 3 5↓. Quarters
- **Upright bass**: 0 R · 2 5↓. Root and 5th, hold about 1.5 beats
- **Walk-down**: 0 R · 2 7↓. One step per half bar into the next chord
- Range MIDI 28–50 for upright bass. With Travis picking the guitar already has the bass: bring the upright in later.

## 6. Chord parts
C = chord, c or x = muted or soft, D/U = down/up strum, numbers = chord notes (3 = ♭3 on a minor chord), (n) = length in beats.
- **Travis picking**: 0 R · 0.5 3↑ · 1 5↓ · 1.5 5↑ · 2 R · 2.5 3↑ · 3 5↓ · 3.5 5↑. Thumb R and 5↓, fingers on the off-beats
- **Calypso strum**: 0 D · 1 D · 1.5 U · 2.5 U · 3 D · 3.5 U. Down, down-up, up-down-up: keep the hand moving
- **Ballad arpeggio**: 0 R · 0.5 5 · 1 8 · 1.5 3↑ · 2 8 · 2.5 5 · 3 3↑ · 3.5 8. 8ths, let them ring
- **Clawhammer banjo**: 0 1↑ · 0.5 C · 0.75 5↑ · 1 1↑ · 1.5 C · 1.75 5↑ · 2 1↑ · 2.5 C · 2.75 5↑ · 3 1↑ · 3.5 C · 3.75 5↑. Bum-ditty
- Let picked notes ring until the chord changes (2–4 beats); velocity: thumb 75–85, fingers 60–78.

## 7. Melody and hook
Degrees count from the tonic of the key, not from the chord.
- **Verse melody** (G major): 0 5↓ (0.5) · 0.5 1 (0.5) · 1 2 (0.5) · 1.5 3 (0.5) · 2 3 (0.5) · 2.5 2 (0.5) · 3 1 (1) · 4 3 (0.5) · 4.5 5 (0.5) · 5 6 (0.5) · 5.5 5 (0.5) · 6 3 (0.5) · 6.5 2 (0.5) · 7 1 (1). Pentatonic and mostly by step.
- **Folk-pop hook** (C major): 0 1↑ (1) · 1 6 (0.5) · 1.5 5 (0.5) · 3 5 · 3.5 6. Group chorus with a shout ('hey!') on the off-beat.
- Range of a 6th to an octave, following the rhythm of speech.
- Refrain: one short line repeated. Harmony in 3rds or 6ths, only from the second refrain.
- Instrumental interlude: fiddle, harmonica or banjo plays the sung melody. Celtic: grace notes and rolls.

## 8. Sounds
- Steel or nylon guitar close and natural; banjo, mandolin (tremolo or chop on 2 and 4), fiddle, upright, cello, harmonica, accordion.
- Indie folk: doubled falsetto, long reverbs, soft pads.
- Nueva canción: nylon guitar, charango, quena, bombo legüero.

## 9. Arrangement
| Section | Bars | What plays |
|---|---|---|
| Intro | 2–8 | guitar alone |
| Verse 1 | 8–16 | voice and guitar |
| Refrain | 4–8 | short line, first harmony |
| Verse 2 | 8–16 | upright or mandolin enters |
| Refrain | 4–8 | more voices |
| Interlude | 8 | melody on fiddle, harmonica or banjo |
| Verse 3 / bridge | 8–16 | the climax of the story |
| Last refrain | 8–16 | everyone, or back to voice and guitar |
- One new layer per section at most.

## 10. Mix targets
- Natural and dynamic: -14 to -10 LUFS (folk-pop up to -9). Little compression, room reverb.
- Voice close and centred; guitar just below it; high-pass at 80 Hz, tame 200–300 Hz.
- Stomp-clap: big foot drum and wide claps, voices stacked left and right.

## 11. Styles inside the genre
| Style | BPM | What defines it |
|---|---|---|
| Traditional / Appalachian | 70–140 | modal, 2–3 chords; clawhammer, waltzes, reels, plain voice |
| Revival / protest | 80–130 | I–IV–V strophic; guitar, harmonica, voice |
| Singer-songwriter | 60–120 | inversions, open tunings; fingerpicking or piano, intimate |
| Folk rock | 90–140 | I–IV–V, mixolydian; band, 12-string, harmonies in 3rds |
| Indie folk | 60–120 | maj7, add9, pedals; layered falsetto, reverb, strings |
| Stomp-clap folk-pop | 100–125 | I–V–vi–IV; foot drum, claps, banjo, 'hey!' choruses |
| Americana | 70–130 | country, blues and soul mix; organic band, steel, organ |
| Celtic | 90–140 (jigs, reels) | dorian and mixolydian, drones; jigs, reels, fiddle, whistle, bodhrán |
| British folk | 70–130 | modal, altered tunings, complex fingerpicking |
| Psych / freak folk | 60–120 | drones, free form, unusual instruments |
| Acoustic loop pop | 80–120 | I–V–vi–IV; percussive guitar, live loops |
| Nueva canción | 60–130 | i–iv–V7, folk rhythms (zamba, chacarera, cueca, son); guitar, charango, bombo |
| Chamber folk | 60–110 | rich chords, strings, woodwinds, harp, rubato |

## 12. What ruins it
- A full rock kit in an intimate song; heavy electronic production.
- Melodies too wide to sing along; dense jazz chords in traditional folk.
- Everything playing from the first bar.
- Obvious tuning correction or perfectly quantized guitar.

## Workflow
1. Read the song or project first. Agree the style, tempo, key and progression in one line.
2. **If you have the tools `genre_guide` and `genre_pattern`**, call `genre_guide` `{ genre: "folk-americana" }` and render each part
   with `genre_pattern`, passing `target` = the DAW you write to. Copy those notes exactly; don't retype the times.
   Without them, use the grids of this skill.
3. Write in this order: drums → bass → chords → hook → fills. Load every sound before writing its notes.
4. In a DAW, follow the tool names of that DAW's compose skill. Convert beats to seconds (beats × 60 ÷ BPM) only if its note tool asks for seconds.
5. Turn the loop into sections (section 9): each one adds, removes or changes something, with a fill every 4 or 8 bars.
6. Rough levels, listen, fix, run the check below, then report the real values.

## Acoustic instruments (say it once per song)
Look first at the instruments and libraries the user already has (Kontakt or others) and use the best one for acoustic guitar, mandolin and strings.
- They have a good library: say which one you used, or suggest it for the organic parts.
- They don't: say that this is a guide for the song, and suggest an acoustic library or recording the real acoustic guitar, mandolin and strings.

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
- **Song:** `sessions_create` with `bpm`, `key`, `bars`, `genre: "lofi"` (it only sets the loudness target) and `swing: 0.5`.
  Its swing moves only the "&" 8ths, so keep it at 0.5 and write any light swing yourself.
- **Drums:** `sessions_make_beat` has no style for this genre, so write the layers yourself from section 3.
  One sound per track (Kick, Snare, Hats, Perc…) in one Drums group. Kit: `drums:general_01` (clap 39 for the claps, 36 for the foot drum). Use only notes the kit lists in
  `sessions_list_presets`; a pitch it lacks is silent. Without ride, crash, china, toms or hand percussion, move that part to
  the closest pad (51, 49 or 46 for cymbals; 43/45/47 for toms; 44 or 39 for tambourine and shaker) and say so.
- **Sounds:** `sessions_list_presets`: there is no Folk genre. Guitar: `"Regional Mexican"` (acoustic and nylon), `"Pop"`, `"Bossa"`; strings, flute: `"World"`; piano and pads: `"Ambient"`, `"Cinematic"`; accordion: `"Cumbia"`. There is no banjo or harmonica: suggest recording them.
- **Notes:** `sessions_write_clip`, `start` and `duration` in beats from the clip start, with the positions above.
- **Structure and mix:** `sessions_set_sections` with section 9, `sessions_set_mix`, one reverb and one delay with `sessions_add_return`.
- **Deliver:** `sessions_render`, read the real LUFS and peaks, then `sessions_open_song`.
- Web songs are always 4/4. For a waltz or a jig, write the 3-beat bars or the triplets across the 4/4 grid and tell the user.

## Tell the user (short)
`Singer-songwriter · 84 BPM · G major · G–Cadd9–Em7–Dsus4 one bar each · Travis picking, voice and guitar in verse 1, upright in
verse 2, harmonies in the refrain, no drums. Next: lyrics for verse 2, or a stomp-clap version at 110?`
