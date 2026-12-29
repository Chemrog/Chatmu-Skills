---
name: chatmu-studio-genre-reggae
description: >
  Produces reggae and Jamaican music: roots one drop, rockers, steppers, dub, lovers rock,
  rocksteady, ska and digital dancehall, with the empty first beat, off-beat skank, organ
  bubble, deep melodic bass and dub mutes, tape echo and spring reverb. For reggaetón and dembow
  use chatmu-studio-genre-reggaeton. Trigger phrases: "reggae", "roots reggae", "one drop",
  "dub", "ska", "rocksteady", "lovers rock", "dancehall", "steppers", "skank guitar", "riddim
  jamaicano", "hazme un reggae", "canción reggae", "reggae en español", "versión dub".
compatibility: chatmu
category: creative
subcategory: studio
shortDesc: "Reggae: one drop, rockers, steppers, ska, dub and dancehall; skank, organ bubble, deep melodic bass, tape echo"
version: "1.1"
tags: [studio, genre, reggae, roots, dub, ska, dancehall, one-drop, rocksteady, lovers-rock, sessions, web]
requiresTools:
  - sessions_create
  - sessions_list_presets
  - sessions_add_track
  - sessions_write_clip
  - sessions_set_sections
  - sessions_set_mix
  - sessions_render
---

# Chatmu Studio — Reggae

Reggae is **weight and space**. In a one drop nothing big happens on beat 1: the drums fall on 3, the guitar chops the back
beat, and the bass sings the tune underneath. If you fill the holes, it stops being reggae.

Works in Chatmu Sessions (web) and in any connected DAW. Related: `chatmu-studio-compose-core`,
`chatmu-studio-humanize`, `chatmu-studio-arrangement`, `chatmu-mix-by-genre`, `chatmu-studio-bass-lines`, `chatmu-studio-automation`.

## 1. Brief (ask only what is missing; propose defaults)
| Decision | Options | Default |
|---|---|---|
| Style | roots one drop · rockers · steppers · dub · lovers · ska · dancehall | roots one drop |
| Tempo | roots 65–85 · dub 60–80 · rocksteady 80–100 · dancehall 90–110 · ska 110–130 | 76 |
| Key | A, C, D, E, G major; A, D, E, F#, G minor | A minor |
| Vamp | I–IV · i–iv · i–♭VII · 4 chords | i–iv |
| Dub version | yes · no | short dub break |

## 2. Tempo & feel
- Count slow (~75), not double. Hats swing 58–66%; ska 55%; dancehall straight.
- The whole band leans back 10–20 ms; the skank is the only strict part.

## 3. Groove grids
Positions are **beats from the start of the pattern** (0 = first beat, 0.25 = one 16th); numbers after a name are GM notes.
Pick the groove of the style; don't merge them.

**One drop** (76 BPM, 4/4, 1 bar)
- kick 36: 2
- rim 37: 2
- closed hat 42: 0, 0.5, 0.75, 1, 1.5, 1.75, 2, 2.5, 2.75, 3, 3.5, 3.75
- Kick and rim together on beat 3 only; hats lean to triplets. **Beat 1 is empty.**

**Rockers** (80 BPM, 4/4, 1 bar)
- kick 36: every beat
- rim 37: 2
- closed hat 42: the "&" of every beat
- Kick on every beat, rim on 3.

**Steppers** (140 BPM, 4/4, 1 bar)
- kick 36: every beat
- snare 38: 1, 3
- closed hat 42: every 8th
- UK dub, militant.

**Ska** (120 BPM, 4/4, 1 bar)
- kick 36: 0, 2
- snare 38: 1, 3
- open hat 46: the "&" of every beat
- Guitar and piano on every "&", walking bass.

**Digital dancehall (Dem Bow riddim)** (96 BPM, 4/4, 1 bar)
- kick 36: every beat
- snare 38: 0.75, 1.5, 2.75, 3.5
- closed hat 42: every 8th
- The root of reggaetón's dembow.

- Velocity: kick and rim 105–115, hats 45–75, occasional open hat before beat 1.
- High-tuned timbale or tom fill into a section, then drop straight back to the groove.

## 4. Harmony
| Use | Roman (against the major scale) | Example | Rhythm |
|---|---|---|---|
| Roots, major vamp | I – IV – I – IV | A – D – A – D (A major) | 1 bar each |
| Dark roots, minor vamp | i – iv – i – iv | Am – Dm – Am – Dm (A minor) | 1 bar each |
| Roots, dub, dancehall | i – ♭VII – i – ♭VII | Em – D – Em – D (E minor) | 1 bar each |
| Reggae pop and fusion | I – V – vi – IV | G – D – Em – C (G major) | 1 bar each |
| Rocksteady, lovers rock | I – vi – ii – V7 | C – Am – Dm – G7 (C major) | 1 bar each |
| Ska | I – vi – ii – V7 | Bb – Gm – Cm – F7 (Bb major) | ½ bar each |
| Dramatic 4-chord roots | i – ♭VII – ♭VI – ♭VII | Dm – C – Bb – C (D minor) | 1 bar each |
| Digital dancehall drone | i – i – i – i | F#m – F#m – F#m – F#m (F# minor) | 4 bars |

- Two chords can hold a whole song: the repetition is the point.
- Plain triads for the skank; m7 and maj7 in lovers rock; ♭VII everywhere in roots.
- A riddim (bass, drums, chords) can be reused for several songs.

## 5. Bass
R = root of the current chord, numbers = scale degrees over it, ↑/↓ = octave up/down, (n) = length in beats
(no number: short, or held up to the next note if the note after the line says so).
On a minor chord, play 3 as ♭3.
- **Roots, empty beat 1**: 1 R (0.5) · 1.75 ♭3 · 2 4 (0.5) · 2.75 5. Deep and round, the main voice; let notes ring 0.3–0.6 beats
- **Rockers**: 0 R · 0.75 R · 1.5 5↓ · 2 R · 2.75 R · 3.25 ♭7↓ · 3.5 5↓. Busier, syncopated
- **Ska walk**: 0 R · 1 3 · 2 5 · 3 6. Quarters
- Range MIDI 28–45. A 1–2-bar melody that repeats and that you could hum: write it as a hook.
- Low-pass around 800–1500 Hz, no click.

## 6. Chord parts
C = chord, c or x = muted or soft, D/U = down/up strum, numbers = chord notes (3 = ♭3 on a minor chord), (n) = length in beats.
- **Skank (one drop)**: 1 C · 3 C. Short chop on beats 2 and 4, 0.1–0.15 beats long
- **Double skank**: 1 C · 1.5 C · 3 C · 3.5 C. Rockers and dancehall
- **Organ bubble**: 0.25 c · 0.5 C · 0.75 c · 1.25 c · 1.5 C · 1.75 c · 2.25 c · 2.5 C · 2.75 c · 3.25 c · 3.5 C · 3.75 c. c = left hand soft, C = right hand
- **Ska upstroke**: 0.5 U · 1.5 U · 2.5 U · 3.5 U. Every "&"
- Skank triads high (MIDI 60–76), guitar and piano together. The bubble sits under it (50–65) and quieter.

## 7. Melody and hook
Degrees count from the tonic of the key, not from the chord.
- **Roots bass hook** (A minor): 1 1 (0.5) · 1.75 ♭3 · 2 4 (0.5) · 2.75 5 · 5 5 (0.5) · 5.75 4 · 6 ♭3 (0.5) · 6.75 1. Starts after beat 1, leaves space, repeats.
- **Roots vocal line** (A major): 0.5 5 · 0.75 6 · 1 1↑ (0.5) · 1.5 6 · 1.75 5 · 2 3 (1) · 3 2 · 3.5 1. Pentatonic, behind the beat.
- Relaxed voice behind the beat, short lines, three-part harmonies in the chorus.
- Horns in 3rds or unison, or a melodica, answer the voice.
- A muted 'pick' guitar can double the bass line one or two octaves up.
- Dancehall: rhythmic toasting in 16ths or triplets.

## 8. Sounds
- Bass: flat-wound, dark, very loud. Guitar: clean, thin, a touch of spring reverb.
- Hammond without fast rotary, piano doubling the skank, melodica, horns, nyabinghi hand drums.
- Dancehall: Casio-type and FM synth sounds, 808.

## 9. Arrangement
| Section | Bars | What plays |
|---|---|---|
| Intro | 4–8 | drum roll into bass and skank |
| Verse | 16 | full riddim, voice |
| Chorus | 8 | harmonies, horns |
| Verse 2 + chorus | 24 | small changes |
| Bridge / solo | 8 | horns, melodica or dub break |
| Last chorus + outro | 8–16 | fade |
| Dub version | optional | same song with parts dropped out |
- Dub: mute everything but bass and drums, throw single skanks, snare hits or words into long echoes, bring parts back one by one.

## 10. Mix targets
- Bass and drums in front, the rest small. Silence is an instrument.
- One tape-style delay (dotted 8th or quarter, dark repeats) and one spring-like reverb, played with automated sends.
- Loudness: roots -12 to -9 LUFS, dancehall -8 to -6.

## 11. Styles inside the genre
| Style | BPM | What defines it |
|---|---|---|
| Ska | 110–130 | I–vi–ii–V; guitar on every off-beat, walking bass, horns |
| Rocksteady | 80–100 | soul changes, slower, melodic bass, vocal groups |
| Roots | 65–85 | two-chord vamps, one drop or rockers, choirs |
| Dub | 60–80 | bass and drums with drop-outs, echo, spring reverb, filters |
| Lovers rock | 70–90 | maj7 and m7, soft one drop, romantic voice |
| Rockers / steppers | 75–140 | kick on every beat, minor vamps |
| Dancehall | 90–110 | one chord, digital syncopated riddims, deejay |
| Ragga | 90–100 | fully digital, minimal, fast toasting |
| Reggae pop / fusion | 85–105 | I–V–vi–IV over a one drop with pop or hip hop drums |
| 2-Tone | 120–150 | fast ska with punk energy, organ |
| Nyabinghi | 60–80 | ritual hand drums and chant |
| Reggae en español | 90–100 | Dem Bow and dancehall riddims with Spanish vocals; the bridge to reggaetón |
| Roots revival | 70–90 | one drop with modern sound and hip hop touches |

## 12. What ruins it
- A kick on beat 1 in a one drop.
- Long or sustained skanks; a bright bass.
- Filling every hole; hats dead straight in roots.
- A reggaetón dembow under a roots song.

## Workflow
1. Read the song or project first. Agree the style, tempo, key and progression in one line.
2. **If you have the tools `genre_guide` and `genre_pattern`**, call `genre_guide` `{ genre: "reggae" }` and render each part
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
- **Song:** `sessions_create` with `bpm`, `key`, `bars`, `genre: "lofi"` (it only sets the loudness target) and `swing: 0.5`.
  Its swing moves only the "&" 8ths, so write the 16th swing of the hats yourself: move the off 16ths +0.03–0.06 beats.
- **Drums:** `sessions_make_beat` has no style for this genre, so write the layers yourself from section 3. Never use its `reggaeton` style for reggae.
  One sound per track (Kick, Snare, Hats, Perc…) in one Drums group. Kit: roots `drums:general_01` (its rim is the built-in one); dancehall `drums:reggaeton_01` to `reggaeton_04`. Use only notes the kit lists in
  `sessions_list_presets`; a pitch it lacks is silent. Without ride, crash, china, toms or hand percussion, move that part to
  the closest pad (51, 49 or 46 for cymbals; 43/45/47 for toms; 44 or 39 for tambourine and shaker) and say so.
- **Sounds:** `sessions_list_presets`: `"Reggae"` has only one brass. Organ, piano and skank: `"R&B"` or `"Jazz"` Keys and `"Pop"` or `"R&B"` Guitar, always short; bass: `"Lo-fi"` or `"Bossa"`; dancehall synths: `"Reggaeton"`. Use character Warm or Short.
- **Notes:** `sessions_write_clip`, `start` and `duration` in beats from the clip start, with the positions above.
- **Structure and mix:** `sessions_set_sections` with section 9, `sessions_set_mix`, one reverb and one delay with `sessions_add_return`. For dub throws use `sessions_set_automation` with `send:<delay name>` (-80 normally, -6 on the thrown hit) and `volume_db` for the mutes.
- **Deliver:** `sessions_render`, read the real LUFS and peaks, then `sessions_open_song`.

## Tell the user (short)
`Roots one drop · 76 BPM · A minor · Am–Dm one bar each · beat 1 empty, kick and rim on 3, skank on 2 and 4, organ bubble,
bass line as the hook, 8-bar dub break. Next: chorus harmonies, or a rockers version?`
