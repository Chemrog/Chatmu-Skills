---
name: chatmu-studio-genre-country
description: >
  Produces country music, story first: two-step, train beat, Texas shuffle, waltz and modern
  country-pop grooves, root–5th bass with walk-ups, open-string guitar progressions, Telecaster
  and steel answers around the voice. For acoustic folk without a band use
  chatmu-studio-genre-folk; for corridos and norteño use chatmu-studio-genre-regional-mx.
  Trigger phrases: "country song", "country beat", "honky tonk", "two-step", "train beat",
  "bluegrass", "western swing", "country pop", "outlaw country", "country trap", "hazme un
  country", "canción country", "música country", "balada country", "algo tipo Nashville".
compatibility: chatmu
category: creative
subcategory: studio
shortDesc: "Country: two-step, train beat, shuffle, waltz and country-pop, root–5th bass, twang guitars that answer the voice"
version: "1.1"
tags: [studio, genre, country, bluegrass, honky-tonk, country-pop, americana, sessions, web]
requiresTools:
  - sessions_create
  - sessions_list_presets
  - sessions_add_track
  - sessions_write_clip
  - sessions_set_sections
  - sessions_set_mix
  - sessions_render
---

# Chatmu Studio — Country

Country is **a story with a band that answers it**. The harmony is plain on purpose; the identity comes from the groove
(boom-chick), the twang (♭3 sliding into 3) and short fills in the gaps the singer leaves.

Works in Chatmu Sessions (web) and in any connected DAW. Related: `chatmu-studio-compose-core`,
`chatmu-studio-humanize`, `chatmu-studio-arrangement`, `chatmu-mix-by-genre`, `chatmu-studio-lyrics-prosody`, `chatmu-studio-genre-folk`.

## 1. Brief (ask only what is missing; propose defaults)
| Decision | Options | Default |
|---|---|---|
| Style | traditional · country-pop · outlaw · bluegrass · western swing · country-trap | country-pop |
| Tempo | ballad 65–80 · mid 90–110 · two-step 115–140 · bluegrass 100–200 in cut time | 100 |
| Key | guitar majors G, D, A, E, C; minor only for dark ballads | G major |
| Lead colour | Telecaster · pedal steel · fiddle · banjo | Telecaster + steel |
| Voice | conversational verse, rising chorus | verse low, chorus a 4th–5th up |

## 2. Tempo & feel
- Straight 8ths for two-step, train beat and modern; triplet shuffle (62–66%) only for Texas shuffle and western swing.
- The band sits relaxed: snare 5–10 ms late, bass exactly on the kick.
- Traditional songs breathe; modern ones lock to a loop.

## 3. Groove grids
Positions are **beats from the start of the pattern** (0 = first beat, 0.25 = one 16th); numbers after a name are GM notes.
Pick the groove of the style; don't merge them.

**Two-step / boom-chick** (112 BPM, 4/4, 1 bar)
- kick 36: 0, 2
- snare 38: 1, 3
- closed hat 42: every 8th
- Snare as cross-stick (37) in verses, full snare in choruses.

**Train beat** (108 BPM, 4/4, 1 bar)
- kick 36: 0, 2
- snare 38: 1, 3, ghosts (vel 25–45) on every other 16th
- Brushes or sticks: all 16ths on the snare, accents on 2 and 4 (vel 100), the rest ghosts.

**Texas shuffle** (120 BPM, 4/4, 1 bar)
- kick 36: 0, 2
- snare 38: 1, 3
- ride 51: shuffle: every beat and its last triplet (0, 0.667, 1, 1.667, …)
- Walking bass on top.

**Country waltz** (96 BPM, 3/4, 1 bar)
- kick 36: 0
- snare 38: 1, 2
- closed hat 42: every 8th
- Boom-chick-chick: bass on 1, chord on 2 and 3.

**Modern country / country-pop** (100 BPM, 4/4, 1 bar)
- kick 36: 0, 1.75, 2
- snare 38: 1, 3
- closed hat 42: every 16th
- clap/perc 39: the "&" of every beat
- Programmed hats, claps added to the snare, acoustic guitar in 16ths.

- Velocity: kick 95–110, backbeat 95–110, hats 50–80 with the on-beats louder.
- Fill every 8 bars, one beat long, never over a vocal line. Country-trap: hat rolls and an 808 under the same acoustic guitar.

## 4. Harmony
| Use | Roman (against the major scale) | Example | Rhythm |
|---|---|---|---|
| Traditional, honky-tonk, outlaw | I – IV – I – V | G – C – G – D (G major) | 2 bars each |
| Country-pop and stadium country | I – V – vi – IV | D – A – Bm – G (D major) | 1 bar each |
| Western swing, traditional (II7 = V of V) | I – II7 – V7 – I | G – A7 – D7 – G (G major) | 1–2 bars each |
| Choruses that lift off | IV – I – V – vi | D – A – E – F#m (A major) | 1 bar each |
| Southern, outlaw, country-rock | I – ♭VII – IV – I | D – C – G – D (D major) | 1 bar each |
| Modern Nashville acoustic | I – IVadd9 – vi – Vsus4 | G – Cadd9 – Em – Dsus4 (G major) | 1 bar each |
| Classic ballad, minor iv as the cry chord | I – I7 – IV – iv | E – E7 – A – Am (E major) | 1 bar each |
| Waltz | I – I – IV – IV – V7 – V7 – I – I | C – C – F – F – G7 – G7 – C – C (C major) | 1 bar of 3/4 each |
| Fast bluegrass | I – IV – I – V – I – II – V – I | A – D – A – E – A – B – E – A (A major) | 2 bars each |
| Dark country, murder ballad | i – ♭VI – ♭III – ♭VII | Am – F – C – G (A minor) | 1 bar each |

- Triads, sus4 and add9. No maj9 or m11 in traditional country.
- One or two bars per chord: the harmony serves the story.
- Classic lift: raise the last chorus 1 or 2 semitones.
- Voice guitars like open positions (G: 43 47 50 55 59 67); piano may slip a tone up into the 3rd.

## 5. Bass
R = root of the current chord, numbers = scale degrees over it, ↑/↓ = octave up/down, (n) = length in beats
(no number: short, or held up to the next note if the note after the line says so).
On a minor chord, play 3 as ♭3.
- **Boom-chick root–5th**: 0 R · 2 5↓. Hold each note about 1.5 beats
- **Walk-up to IV**: 0 R · 1 5↓ · 2 R · 2.5 2 · 3 3 · 3.5 4. G–A–B–C: play it in the last bar before the change
- **Western swing walk**: 0 R · 1 3 · 2 5 · 3 6. Quarters, triplet feel
- Range MIDI 28–48, round tone. The walk-up between sections is a signature: use it at least twice.

## 6. Chord parts
C = chord, c or x = muted or soft, D/U = down/up strum, numbers = chord notes (3 = ♭3 on a minor chord), (n) = length in beats.
- **Modern acoustic 16ths**: 0 D · 0.5 D · 0.75 U · 1.25 U · 1.5 D · 1.75 U · 2 D · 2.5 D · 2.75 U · 3.25 U · 3.5 D · 3.75 U. The motor of modern country; double it left and right
- **Telecaster chuck**: 0.5 C · 1 x · 1.5 C · 2.5 C · 3 x · 3.5 C. Short chord on every "&", muted chuck on the backbeat
- **Banjo forward roll**: 0 R · 0.25 5 · 0.5 R↑ · 0.75 R · 1 5 · 1.25 R↑ · 1.5 R · 1.75 5 · 2 R↑ · 2.25 R · 2.5 5 · 2.75 R↑ · 3 R · 3.25 5 · 3.5 R↑ · 3.75 3↑. Three-finger roll, continuous 16ths
- Mandolin chops on 2 and 4 replace the snare in bluegrass (no drum kit).

## 7. Melody and hook
Degrees count from the tonic of the key, not from the chord.
- **Telecaster lick** (G major): 0 ♭3 · 0.25 3 · 0.5 1 · 1 6↓ · 1.5 1 · 2 2 · 2.25 ♭3 · 2.5 3 · 3 5 · 3.5 6. Hammer ♭3 into 3, short staccato notes.
- **Chorus hook** (D major): 0.5 5 · 0.75 5 · 1 6 · 1.5 5 · 2 3 (0.75) · 3 2 · 3.5 1 · 4 2 · 4.5 3 · 5 5 (1) · 6 3 · 6.5 2 · 7 1 (0.75). Major pentatonic with a pickup.
- Verse almost spoken, repeated notes, narrow range. The chorus rises and lands a phrase with a twist of words.
- Fills (steel, fiddle, Telecaster) answer **after** each sung line, never on top of it.
- Chorus harmony: a diatonic 3rd above. Solo: 8 bars after the second chorus, pentatonic with the 6th.

## 8. Sounds
- Acoustic steel-string doubled left/right; Telecaster bridge pickup with compressor and slapback (80–120 ms).
- Pedal steel: slow swells and bends into the chord's 3rd. Fiddle: double-stops. Bass: electric or upright, clean.
- Traditional: brushes, upright piano slightly out of tune. Modern: big pop-rock kit, 808 only in country-trap.

## 9. Arrangement
| Section | Bars | What plays |
|---|---|---|
| Intro | 4–8 | the hook on guitar, fiddle or steel |
| Verse 1 | 16 | acoustic, bass, light drums; the scene |
| Pre (optional) | 4 | IV–V rise |
| Chorus | 8–16 | full band, harmonies, title line |
| Verse 2 | 16 | new fact in the story, one new fill instrument |
| Chorus | 8–16 | same, or with a new meaning |
| Solo | 8 | over the verse chords |
| Bridge | 8 | starts on IV or vi, reveals something |
| Last chorus | 8–16 | optional key lift; tag: repeat the last line |
- Total 2:45–3:45.

## 10. Mix targets
- Voice clearly on top, short plate; everything acoustic high-passed at 90–120 Hz.
- Acoustics wide, steel and fiddle on opposite sides, bass and kick mono.
- Loudness: modern -9 to -7 LUFS; traditional -12 to -10 and more dynamic.

## 11. Styles inside the genre
| Style | BPM | What defines it |
|---|---|---|
| Honky-tonk / traditional | 100–130 | I–IV–V with 7ths and II7; two-step, shuffle or waltz; fiddle, steel, bar piano |
| Bluegrass | 100–200 (cut time) | I–IV–V, major II; no drums, mandolin chop, bass on 1 and 3; banjo rolls, fiddle, dobro |
| Outlaw | 80–130 | I–IV–V with ♭VII and blues; raw groove, Telecaster, dry production |
| Western swing | 120–200 | 6 and 9 chords, ii–V; big-band swing, walking bass, twin fiddles, horns |
| Bakersfield | 110–140 | triads, stronger backbeat, very twangy Telecaster, no strings |
| Nashville sound | 70–110 | richer chords, key changes; brushes, strings, choir, slip-note piano |
| Neotraditional (90s) | 90–130 | traditional with clean modern mix; danceable two-step, final key lift |
| Country pop | 90–130 | I–V–vi–IV, add9; pop backbeat, loops, banjo as texture |
| Bro-country / country-trap | 70–110 (or 140 half-time) | 4-chord loops; trap hats, 808, claps, electric guitars, banjo loop |
| Red Dirt / Texas | 80–130 | I–♭VII–IV, minor; loose live band, raw guitars, fiddle |
| Stadium country | 75–125 | I–V–vi–IV, 6/8 ballads; big rock drums, half-time choruses |
| Country rock | 100–150 | I–♭VII–IV; rock backbeat, electric guitars, stacked harmonies |
| Alt-country | 70–130 | folk, modal and minor turns; organic band, raw production |

## 12. What ruins it
- Jazz extensions in a traditional song; melodies with no ♭3–3 twang (it becomes generic pop).
- Fills over the voice, or abstract lyrics with no concrete images.
- Swinging the two-step, or straightening the Texas shuffle.
- A chorus as low and small as the verse.

## Workflow
1. Read the song or project first. Agree the style, tempo, key and progression in one line.
2. **If you have the tools `genre_guide` and `genre_pattern`**, call `genre_guide` `{ genre: "country" }` and render each part
   with `genre_pattern`, passing `target` = the DAW you write to. Copy those notes exactly; don't retype the times.
   Without them, use the grids of this skill.
3. Write in this order: drums → bass → chords → hook → fills. Load every sound before writing its notes.
4. In a DAW, follow the tool names of that DAW's compose skill. Convert beats to seconds (beats × 60 ÷ BPM) only if its note tool asks for seconds.
5. Turn the loop into sections (section 9): each one adds, removes or changes something, with a fill every 4 or 8 bars.
6. Rough levels, listen, fix, run the check below, then report the real values.

## Acoustic instruments (say it once per song)
Look first at the instruments and libraries the user already has (Kontakt or others) and use the best one for acoustic guitar, banjo and fiddle.
- They have a good library: say which one you used, or suggest it for the organic parts.
- They don't: say that this is a guide for the song, and suggest an acoustic library or recording the real acoustic guitar, banjo and fiddle.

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
  Its swing moves only the "&" 8ths, so write the Texas shuffle with its real triplet positions (0.667, 1.667…).
- **Drums:** `sessions_make_beat` has no style for this genre, so write the layers yourself from section 3.
  One sound per track (Kick, Snare, Hats, Perc…) in one Drums group. Kit: `drums:general_01` or `general_02` (genre `"General"`). Use only notes the kit lists in
  `sessions_list_presets`; a pitch it lacks is silent. Without ride, crash, china, toms or hand percussion, move that part to
  the closest pad (51, 49 or 46 for cymbals; 43/45/47 for toms; 44 or 39 for tambourine and shaker) and say so.
- **Sounds:** `sessions_list_presets`: there is no Country genre. Guitar: `"Pop"` or `"Regional Mexican"` (acoustic); bass and electric: `"Indie"`; fiddle: `"World"` or `"Cinematic"` Strings; keys: `"Jazz"`. There is no pedal steel or banjo: say it is an approximation, or let the user record the part.
- **Notes:** `sessions_write_clip`, `start` and `duration` in beats from the clip start, with the positions above.
- **Structure and mix:** `sessions_set_sections` with section 9, `sessions_set_mix`, one reverb and one delay with `sessions_add_return`.
- **Deliver:** `sessions_render`, read the real LUFS and peaks, then `sessions_open_song`.
- Web songs are always 4/4. For a waltz, write 3-beat bars across the grid (4 waltz bars = 3 song bars) and tell the user.

## Tell the user (short)
`Country-pop · 100 BPM · G major · G–D–Em–C one bar each · modern groove with claps, acoustic 16ths L/R, root–5th bass with a
walk-up into the chorus, Telecaster answering the voice. Next: verse and chorus melody, or a two-step version at 112?`
