---
name: chatmu-studio-genre-blues
description: >
  Produces blues: 12-bar, quick change, minor and 8-bar forms, triplet shuffle, slow 12/8, Texas
  shuffle and boogie, dominant chords on I, IV and V, blue notes, AAB lyrics, call and response
  with guitar or harmonica, turnarounds and stop-time. For jazz language use
  chatmu-studio-genre-jazz. Trigger phrases: "blues", "12-bar blues", "slow blues", "shuffle",
  "Chicago blues", "Texas blues", "delta blues", "minor blues", "boogie woogie", "blues guitar",
  "turnaround", "hazme un blues", "blues lento", "blues de 12 compases", "blues en español".
compatibility: chatmu
category: creative
subcategory: studio
shortDesc: "Blues: 12-bar, minor and 8-bar forms, triplet shuffle and slow 12/8, dominant 7ths, AAB, call & response, turnarounds"
version: "1.1"
tags: [studio, genre, blues, shuffle, 12-bar, boogie, slow-blues, guitar, harmonica, sessions, web]
requiresTools:
  - sessions_create
  - sessions_list_presets
  - sessions_add_track
  - sessions_write_clip
  - sessions_set_sections
  - sessions_set_mix
  - sessions_render
---

# Chatmu Studio — Blues

Blues is **a conversation over a fixed form**: the voice says two bars, an instrument answers two. The form never surprises; the
phrasing, the bends and the space do. All three chords are dominant 7ths, and the ♭3 rubbing against the major 3 *is* the sound.

Works in Chatmu Sessions (web) and in any connected DAW. Related: `chatmu-studio-compose-core`,
`chatmu-studio-humanize`, `chatmu-studio-arrangement`, `chatmu-mix-by-genre`, `chatmu-studio-genre-jazz`.

## 1. Brief (ask only what is missing; propose defaults)
| Decision | Options | Default |
|---|---|---|
| Feel | shuffle · slow 12/8 · Texas shuffle · straight boogie | shuffle |
| Tempo | slow 50–70 · shuffle 90–130 · boogie and jump 150–180 | 110 |
| Form | 12-bar · quick change · minor · 8-bar | 12-bar quick change |
| Key | E, A, G for guitar; C, G for harmonica; B♭, F with horns | A |
| Answer | guitar · harmonica · piano · horns | guitar |

## 2. Tempo & feel
- Shuffle = triplets: hits at 0 and 0.667 of each beat, never 0 and 0.5.
- Voice and solos lag 10–25 ms behind the beat; bass and kick stay on it.
- Slow blues: four slow beats of three, constant triplets on piano or ride.

## 3. Groove grids
Positions are **beats from the start of the pattern** (0 = first beat, 0.25 = one 16th); numbers after a name are GM notes.
Pick the groove of the style; don't merge them.

**Chicago shuffle** (110 BPM, 4/4, 1 bar)
- kick 36: 0, 2
- snare 38: 1, 3
- closed hat 42: shuffle: every beat and its last triplet (0, 0.667, 1, 1.667, …)
- Backbeat on 2 and 4.

**Slow blues 12/8** (60 BPM, 4/4, 1 bar)
- kick 36: 0, 2
- snare 38: 1, 3
- ride 51: every triplet 8th
- Four beats of three; ride plays all 12.

**Texas shuffle (double)** (120 BPM, 4/4, 1 bar)
- kick 36: every beat
- snare 38: 0.667, 1, 1.667, 2.667, 3, 3.667
- ride 51: shuffle: every beat and its last triplet (0, 0.667, 1, 1.667, …)
- The snare plays the shuffle too, with the accent on 2 and 4 (vel 105, the rest 45–60).

**Straight boogie (blues rock)** (150 BPM, 4/4, 1 bar)
- kick 36: 0, 2, 2.5
- snare 38: 1, 3
- closed hat 42: every 8th
- Straight 8ths.

- Velocity: kick 80–98, backbeat 90–105, the short shuffle note (0.667) 45–65.
- Fill only into bar 5, bar 9 and the turnaround. Stop-time: the whole band hits beat 1 and leaves the voice alone.

## 4. Harmony
| Use | Roman (against the major scale) | Example | Rhythm |
|---|---|---|---|
| 12-bar, the base form | I7 – I7 – I7 – I7 – IV7 – IV7 – I7 – I7 – V7 – IV7 – I7 – V7 | E7 – E7 – E7 – E7 – A7 – A7 – E7 – E7 – B7 – A7 – E7 – B7 (E major) | 1 bar each |
| 12-bar quick change (IV in bar 2) | I7 – IV7 – I7 – I7 – IV7 – IV7 – I7 – I7 – V7 – IV7 – I7 – V7 | A7 – D7 – A7 – A7 – D7 – D7 – A7 – A7 – E7 – D7 – A7 – E7 (A major) | 1 bar each |
| Minor blues | i7 – i7 – i7 – i7 – iv7 – iv7 – i7 – i7 – ♭VI7 – V7 – i7 – V7 | Am7 – Am7 – Am7 – Am7 – Dm7 – Dm7 – Am7 – Am7 – F7 – E7 – Am7 – E7 (A minor) | 1 bar each |
| 8-bar blues | I7 – V7 – IV7 – IV7 – I7 – V7 – I7 – V7 | G7 – D7 – C7 – C7 – G7 – D7 – G7 – D7 (G major) | 1 bar each |
| Chromatic turnaround, bars 11–12 | I7 – I7/♭7 – IV/6 – iv/♭6 – I/5 – V7 | E7 – E7/D – A/C# – Am/C – E/B – B7 (E major) | 2 beats each |
| Jazz blues | I7 – IV7 – I7 – v7 – IV7 – ♯iv°7 – I7 – VI7 – ii7 – V7 – I7 – V7 | Bb7 – Eb7 – Bb7 – Fm7 – Eb7 – Edim7 – Bb7 – G7 – Cm7 – F7 – Bb7 – F7 (Bb major) | 1 bar each |
| Stop-time chorus | I7 – I7 – I7 – I7 | A7 – A7 – A7 – A7 (A major) | 4 bars, band hits only beat 1 |

- Count the form: a chorus is **12 bars** and the song is a chain of choruses. Never cut it to 8 or 16 by accident.
- 7ths and 9ths on I, IV and V; 13 for soul or jump; 7♯9 for blues rock. In minor use i7, iv7 and ♭VI7–V7.
- Turnaround in bars 11–12: descending chromatic line, V7 at the end; the last one ends on I7 or I9.

## 5. Bass
R = root of the current chord, numbers = scale degrees over it, ↑/↓ = octave up/down, (n) = length in beats
(no number: short, or held up to the next note if the note after the line says so).
On a minor chord, play 3 as ♭3.
- **Walking shuffle**: 0 R · 0.667 3 · 1 5 · 1.667 6 · 2 ♭7 · 2.667 6 · 3 5 · 3.667 3. Triplet feel
- **Root–5th shuffle**: 0 R · 0.667 R · 1 5 · 1.667 5 · 2 6 · 2.667 6 · 3 5 · 3.667 5. With the boogie guitar
- **Slow 12/8**: 0 R · 1 3 · 2 5 · 3 6 · 3.667 5. On the beats
- Range MIDI 28–48, round upright or flat-wound tone. Walk by step into bars 5, 7, 9 and 11.

## 6. Chord parts
C = chord, c or x = muted or soft, D/U = down/up strum, numbers = chord notes (3 = ♭3 on a minor chord), (n) = length in beats.
- **Guitar boogie (5th–6th–♭7)**: 0 5 · 0.667 5 · 1 6 · 1.667 6 · 2 ♭7 · 2.667 ♭7 · 3 6 · 3.667 6. Over the ringing root
- **Piano triplets (slow blues)**: 0 C · 0.333 c · 0.667 c · 1 C · 1.333 c · 1.667 c · 2 C · 2.333 c · 2.667 c · 3 C · 3.333 c · 3.667 c. C strong, c soft
- **Stop-time**: 0 C. Only beat 1 of each bar
- Voice 7th and 9th chords around MIDI 52–67 without the root. Organ holds, guitar or piano moves: not both.

## 7. Melody and hook
Degrees count from the tonic of the key, not from the chord.
- **Blues lick** (A major): 0 1↑ · 0.667 ♭7 · 1 5 · 1.667 ♭5 · 2 4 · 2.667 ♭3 · 3 1. Bend the ♭3 towards the 3.
- **AAB vocal line (A)** (E major): 0.667 5 · 1 ♭7 · 1.667 5 · 2 ♭3 (1) · 3 1 (1). Sing two bars, then leave two bars for the answer.
- Lyrics AAB: line A in bars 1–4, repeated in 5–8, answer B in 9–12.
- Blues scale 1–♭3–4–♭5–5–♭7; add the major 3 and 6 for a sweeter colour on the I chord.
- Bends: ♭3→3, 4→5, ♭7→1, with wide vibrato. Repeat a short lick and change its ending; rest as much as you play.

## 8. Sounds
- Tube-amp guitar on the edge of breakup, spring reverb. Harmonica through a small saturated amp.
- Piano, Hammond with rotary, upright or P-bass, natural drums, tenor sax and trumpet riffs in jump blues.

## 9. Arrangement
| Section | Bars | What plays |
|---|---|---|
| Intro | 4 or 12 | turnaround or an instrumental chorus |
| Verse 1 | 12 | voice AAB with answers |
| Verse 2 | 12 | new lyric, fuller band |
| Solo | 12–36 | 1–3 choruses: guitar, harmonica, piano |
| Verse 3 | 12 | optional stop-time in bars 1–4 |
| Outro | 4–12 | last turnaround, end on I7 (♭II7–I7 slide) |
- Dynamics are the arrangement: drop the band under verse 2, lift it for the solo.

## 10. Mix targets
- Live-band balance: voice and lead guitar on top, one room reverb, little compression.
- Keep the low mids warm; don't brighten the cymbals.
- Loudness -12 to -9 LUFS.

## 11. Styles inside the genre
| Style | BPM | What defines it |
|---|---|---|
| Delta | free or 70–120 | one chord or free 12 bars; solo acoustic, slide, thumb bass |
| Piedmont | 90–140 | ragtime changes I–VI7–II7–V7; alternating-thumb fingerpicking |
| Chicago | 100–140 | 12-bar with 7ths and 9ths; electric band, amplified harmonica, piano |
| Texas | 100–150 | 9ths, double shuffle, fluid lead guitar |
| Jump | 150–200 | 6ths and 9ths, fast swing; tenor sax, trumpet, shouted voice |
| Boogie-woogie | 150–190 | solo piano, left hand in shuffled 8ths |
| Electric / modern | 70–140 | 12-bar and minor; expressive lead guitar, organ |
| Soul blues | 60–110 | 9, 13 and ii–V; soul groove or 12/8, horns, organ |
| Hill country | 90–130 | one-chord drone, hypnotic groove, raw guitar |
| West Coast | 90–150 | jazz influence, soft swing, 9ths and 13ths |
| British | 80–140 | 12-bar blues rock, driven guitar, harmonica |
| Swamp | 70–120 | simple 12-bar, lazy groove, tremolo guitar, echo |
| Contemporary | 60–150 | extensions, funk or rock feel, modern mix |

## 12. What ruins it
- Quantizing a shuffle to straight 8ths.
- maj7 chords (it becomes pop or jazz).
- Solos with no rests; answers on top of the voice.
- A lead in straight 8ths over a shuffle, or a lead that copies the walking bass.
- Metal-style gain; a form that loses its 12 bars.

## Workflow
1. Read the song or project first. Agree the style, tempo, key and progression in one line.
2. **If you have the tools `genre_guide` and `genre_pattern`**, call `genre_guide` `{ genre: "blues" }` and render each part
   with `genre_pattern`, passing `target` = the DAW you write to. Copy those notes exactly; don't retype the times.
   Without them, use the grids of this skill.
3. Write in this order: drums → bass → chords → hook (only for a song, see below) → fills. Load every sound before writing its notes.
4. In a DAW, follow the tool names of that DAW's compose skill. Convert beats to seconds (beats × 60 ÷ BPM) only if its note tool asks for seconds.
5. Turn the loop into sections (section 9): each one adds, removes or changes something, with a fill every 4 or 8 bars.
6. Rough levels, listen, fix, run the check below, then report the real values.

## Style request or song request
- **A style** ("make me a blues shuffle"): write only drums, bass and chords. At the end, ask if they want a melody.
- **A song** ("make me a blues song"): it can carry melody from the start. If you leave it out, ask at the end.

## Acoustic instruments (say it once per song)
Look first at the instruments and libraries the user already has (Kontakt or others) and use the best one for guitar, piano and harmonica.
- They have a good library: say which one you used, or suggest it for the organic parts.
- They don't: say that this is a guide for the song, and suggest an acoustic library or recording the real guitar, piano and harmonica.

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
  Its swing moves only the "&" 8ths, so keep it at 0.5 and write the triplet positions (0.667, 1.667…) exactly.
- **Drums:** `sessions_make_beat` has no style for this genre, so write the layers yourself from section 3.
  One sound per track (Kick, Snare, Hats, Perc…) in one Drums group. Kit: `drums:general_01` or `funk_01`. Use only notes the kit lists in
  `sessions_list_presets`; a pitch it lacks is silent. Without ride, crash, china, toms or hand percussion, move that part to
  the closest pad (51, 49 or 46 for cymbals; 43/45/47 for toms; 44 or 39 for tambourine and shaker) and say so.
- **Sounds:** `sessions_list_presets`: there is no Blues genre. Guitar: `"R&B"` or `"Pop"`; keys and horns: `"Jazz"`, `"Funk"` Brass; bass: `"Bossa"` or `"Funk"`. There is no harmonica: suggest recording it.
- **Notes:** `sessions_write_clip`, `start` and `duration` in beats from the clip start, with the positions above.
- **Structure and mix:** `sessions_set_sections` with section 9, `sessions_set_mix`, one reverb and one delay with `sessions_add_return`, and `sessions_add_insert` `saturation` (drive 5–9) on the guitar.
- **Deliver:** `sessions_render`, read the real LUFS and peaks, then `sessions_open_song`.

## Tell the user (short)
`Shuffle · 110 BPM · A · 12-bar quick change with 7ths · Chicago shuffle, walking bass, boogie guitar,
chromatic turnaround. Playing now. Do you want a lead guitar answering the voice, or AAB lyrics?`
