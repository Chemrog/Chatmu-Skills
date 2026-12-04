---
name: chatmu-studiopro-genre-guide
description: >
  Use in Co-Producer with Fender Studio Pro / Studio One when the user names a
  genre or a vibe ("reggaetón", "trap", "boom bap", "hip hop", "house",
  "techno", "pop", "R&B", "rock", "cumbia", "corridos", "afrobeats", "lo-fi"):
  tempo, key, chords, drum grids and bass ideas per genre, in the compact
  format local_studioone_create_song takes (drum_grid, chords by name,
  short note loops). Trigger phrases: "género", "genre", "estilo", "style", "un beat de",
  "a beat like", "Studio Pro".
compatibility: chatmu
category: creative
subcategory: studio
shortDesc: "Genre defaults for Studio Pro: BPM, key, chords, 16-step drum grids, bass ideas as notes"
version: "1.0"
tags: ["studio", "studio-pro", "studio-one", "genre", "género", "beat", "co-producer"]
requiresTools: ["local_studioone_create_song"]
---

# Chatmu Studio Pro — Genre Guide
**Version:** 1.0
**Use with:** `chatmu-studiopro-compose-core` (notes format, ranges, instruments) and
`chatmu-studiopro-make-song`.

Defaults, not rules: the user's references win. Say the choice in one line
("Reggaetón · 94 BPM · La menor · Am–F–C–G") before writing.

## Drums: use `drum_pattern` first

`create_song` has the real groove of each style built in: give the drum track
`drum_pattern: "dembow" | "trap" | "boom_bap" | "house" | "techno" | "pop" | "rock" | "rnb" |
"lofi" | "afrobeats" | "cumbia" | "dnb"` (a 4-bar phrase with a fill, repeated to 16 bars unless
you set loop_bars/times). Reggaetón = `dembow`, never a generic pop/ballad beat. Add
`drum_grid` rows only for variations on top.

## Drum grids → `drum_grid` (variations)

Each grid below is one 4/4 bar in sixteenths. Send it as-is with `create_song`'s `drum_grid`,
one row per sound (`k` → `kick`, `s` → `snare` or `clap`, `h` → `closed_hat`, `o` →
`open_hat`): write the letter as `x` in that sound's row, `.` elsewhere. Example (dembow):
`[{sound:"kick", steps:"x...x...x...x..."}, {sound:"snare", steps:"...x..x....x..x."}]`.
Write 1–4 bars (put a fill in bar 4) and repeat with `loop_bars` + `times`; never write every
bar out by hand.

| Genre | BPM | Kick + snare | Hats |
|---|---|---|---|
| Reggaetón (dembow) | 88–100 (94) | `k..sk.s.k..sk.s.` | `h.h.h.h.h.h.h.h.` |
| Trap / dark trap (half-time) | 130–150 (140) | `k.....k.s.......` (snare on beat 3) | `hhhhhhhhhhhhhhhh` + rolls (1/32 = 0.125) |
| Boom bap / hip hop | 85–95 (90) | `k...s..kk.k.s...` | `h.h.h.h.h.h.h.h.` |
| Lo-fi | 70–85 (78) | `k...s...k.k.s...` | `h.h.h.h.h.h.h.h.` |
| House | 120–126 (124) | `k...k...k...k...` + clap `....s.......s...` | `..h...h...h...h.` |
| Techno | 125–135 (130) | `k...k...k...k...` | `..o...o...o...o.` |
| Pop | 100–125 (110) | `k.......k.k.....` + `....s.......s...` | `h.h.h.h.h.h.h.h.` |
| R&B | 65–80 (70) | `k......k..k.....` + `....s.......s...` | `h.h.h.h.h.h.h.h.` |
| Rock | 110–140 (128) | `k.......k.k.....` + `....s.......s...` | `h.h.h.h.h.h.h.h.` |
| Afrobeats | 95–115 (104) | `k..k..k.....k...` + `....s.......s...` | `h.hhh.hhh.hhh.hh` |
| Amapiano | 110–115 (112) | `k...k...k...k...` | `..h...h...h...h.` |
| Cumbia | 85–100 (92) | `k.......k.......` + `....s.......s...` | `.h.h.h.h.h.h.h.h` |

Velocities: kick 110, snare 100–105, hats alternate 95 / 70 (humanize ±5), ghost snares 45.

For 3/4 or 6/8 (corridos, son, waltz): `time_signature: { numerator: 3, denominator: "4" }`, 12 sixteenths per bar,
bar N starts at `(N − 1) × 3`.

## Chords

| Genre | Key (default) | Progression (1 chord = beats) |
|---|---|---|
| Reggaetón | A minor | Am–F–C–G (4 each) |
| Trap / dark trap | C minor | Cm–Ab–Fm–G (8 each, sparse) |
| Boom bap | D minor | Dm7–Bbmaj7 (8) |
| Lo-fi | F major | Fmaj7–Em7–Dm7–Cmaj7 (4) |
| House | A minor | Am7–Dm7 stabs (8) |
| Pop | C major | C–G–Am–F (4) |
| R&B | Db major | Dbmaj7–Cm7–Fm7–Bbm7 (4) |
| Rock | E minor | Em–C–G–D (4) |
| Afrobeats | G major | G–Em–C–D (4) |
| Cumbia | A minor | Am–G–F–E (4) |
| Corridos (regional MX) | G major | G–D7–G–C (3 each, in 3/4) |

Voice chords in MIDI 48–72 with smooth voice leading (keep common tones, move the rest by
step). Pass `key: { tonic, mode }` to `local_studioone_create_song` so Studio Pro shows it.

## Bass ideas

- **Reggaetón:** root on beat 1, then the dembow rhythm (steps 0, 3, 6 of each half bar), MIDI 33–45.
- **Trap:** long 808 notes on the root following the kick, MIDI 24–40, one note at a time.
- **Boom bap / lo-fi:** roots and fifths on the kick hits, a passing note into the next chord.
- **House / techno:** offbeat eighths (between kicks) on the root, MIDI 36–48.
- **Pop / rock:** root eighths, octave jump on the last beat.
- **Afrobeats / amapiano:** syncopated root–fifth figures; amapiano's log drum = short pitched
  bass notes with long decay.
- **Cumbia:** root on 1, fifth on 3 (tumbao feel).

## Melody hint per genre

Reggaetón and pop: short repeated hooks, call and response. Trap: sparse, dark, minor
pentatonic. R&B: smooth, chromatic passing notes. House: one-bar riff repeated. Rock: riff in
the guitar range (MIDI 40–64). Regional MX: parallel thirds (requinto style).

## Sounds to look for (`local_studioone_list_instrument_presets`)

Drums: query "Kit" (Impact kits). Bass: "Bass". Keys: "Piano", "Rhodes", "Organ". Pads:
"Pad". Leads: "Lead". Or Chatmu Sound with a genre preset (`local_sound_find_preset`).
