---
name: chatmu-reaper-genre-guide
description: >
  Use in Co-Producer with REAPER when the user names a genre or a vibe
  ("reggaetón", "trap", "boom bap", "hip hop", "house", "techno", "pop",
  "R&B", "rock", "cumbia", "corridos", "afrobeats", "lo-fi"): tempo, key,
  chords, drum step patterns and bass ideas per genre, ready for the REAPER
  tools (create_drum_pattern strings, chord strings). Trigger phrases:
  "género", "genre", "estilo", "style", "un beat de", "a beat like".
compatibility: chatmu
category: creative
subcategory: studio
shortDesc: "Genre defaults for REAPER: BPM, key, chord strings, drum step patterns, bass ideas"
version: "1.0"
tags: ["studio", "reaper", "genre", "género", "beat", "co-producer"]
requiresTools: ["local_reaper_create_drum_pattern", "local_reaper_create_chord_progression"]
---

# Chatmu Reaper — Genre Guide
**Version:** 1.0
**Use with:** `chatmu-reaper-compose-core` (seconds, notes, instruments) and `chatmu-reaper-make-song`.

Defaults, not rules: the user's references win. Say the choice in one line
("Reggaetón · 94 BPM · La menor · Am–F–C–G") before writing.

## Drum patterns (for `local_reaper_create_drum_pattern`)

16 characters = one 4/4 bar in sixteenths (`beats: 4`). Letters: `k` kick, `s` snare, `h` closed
hat, `o` open hat, `c` crash, `r` ride, `t`/`m`/`f` toms, `.` rest. Use `repeats` = number of bars.

One letter per step, so a kick and a hat can't share a step in one string. Write the
kick/snare string on the «Drums» track and the hats string on a second track «Hats» with the
same drum plugin (same start, same repeats). Don't stack two items on one track: REAPER may
hide or trim the one underneath.

| Genre | BPM | Kick + snare item | Hats item |
|---|---|---|---|
| Reggaetón (dembow) | 88–100 (94) | `k..sk.s.k..sk.s.` | `h.h.h.h.h.h.h.h.` |
| Trap / dark trap (half-time) | 130–150 (140) | `k.....k.s.......` (snare on beat 3) | `hhhhhhhhhhhhhhhh` (add rolls as notes) |
| Boom bap / hip hop | 85–95 (90) | `k...s..kk.k.s...` | `h.h.h.h.h.h.h.h.` |
| Lo-fi | 70–85 (78) | `k...s...k.k.s...` | `h.h.h.h.h.h.h.h.` |
| House | 120–126 (124) | `k...k...k...k...` + clap item `....s.......s...` | `..h...h...h...h.` (offbeat) |
| Techno | 125–135 (130) | `k...k...k...k...` | `..o...o...o...o.` |
| Pop | 100–125 (110) | `k.......k.k.....` + `....s.......s...` | `h.h.h.h.h.h.h.h.` |
| R&B (contemporary) | 65–80 (70) | `k......k..k.....` + `....s.......s...` | `h.h.h.h.h.h.h.h.` |
| Rock | 110–140 (128) | `k.......k.k.....` + `....s.......s...` | `h.h.h.h.h.h.h.h.` |
| Afrobeats | 95–115 (104) | `k..k..k.....k...` + `....s.......s...` | `h.hhh.hhh.hhh.hh` |
| Amapiano | 110–115 (112) | `k...k...k...k...` | `..h...h...h...h.` (log drum bass as notes) |
| Cumbia | 85–100 (92) | `k.......k.......` + `....s.......s...` | `.h.h.h.h.h.h.h.h` (güira feel) |

Drum hits are fixed at velocity 100; for ghost snares, hat accents or trap rolls write extra
notes with `local_reaper_add_midi_note` on channel 9 (compose-core).

For 3/4 or 6/8 (corridos, son, waltz): set the time signature first and use `beats: 3` with
12 characters per bar (sixteenths) or 6 (eighths).

## Chords (for `local_reaper_create_chord_progression`)

| Genre | Key (default) | Chords string | beats_per_chord |
|---|---|---|---|
| Reggaetón | A minor | `Am,F,C,G` | 4 |
| Trap / dark trap | C minor | `Cm,Ab,Fm,G` (sparse; often one chord) | 8 |
| Boom bap | D minor | `Dm7,Bbmaj7` | 8 |
| Lo-fi | F major | `Fmaj7,Em7,Dm7,Cmaj7` | 4 |
| House | A minor | `Am7,Dm7` (stabs) | 8 |
| Pop | C major | `C,G,Am,F` | 4 |
| R&B | Db major | `Dbmaj7,Cm7,Fm7,Bbm7` | 4 |
| Rock | E minor | `Em,C,G,D` | 4 |
| Afrobeats | G major | `G,Em,C,D` | 4 |
| Cumbia | A minor | `Am,G,F,E` | 4 |
| Corridos (regional MX) | G major | `G,D7,G,C` | 3 (in 3/4) |

The tool voices every chord around middle C. Lower them for warm pads or raise them for
stabs by writing the notes yourself (compose-core ranges).

## Bass ideas (write with create_midi_item + add_midi_note)

- **Reggaetón:** root on beat 1, then the dembow rhythm (steps 1, 4, 7 of each half bar), MIDI 33–45.
- **Trap:** long 808 notes on the root following the kick, glide by stepping a note at the end
  of the bar; one note at a time, MIDI 24–40.
- **Boom bap / lo-fi:** roots and fifths on the kick hits, a passing note into the next chord.
- **House / techno:** offbeat eighths (between kicks) on the root, MIDI 36–48.
- **Pop / rock:** root eighths, octave jump on the last beat.
- **Afrobeats / amapiano:** syncopated root–fifth figures; amapiano's "log drum" is a pitched
  percussive bass with long decays — write it as short bass notes.
- **Cumbia:** root on 1, fifth on 3 (tumbao feel).

## Melody hint per genre

Reggaetón and pop: short repeated hooks, call and response. Trap: sparse, dark, minor pentatonic.
R&B: smooth, chromatic passing notes. House: one-bar riff repeated. Rock: riff on the guitar
range (MIDI 40–64). Regional MX: thirds in parallel (requinto style).
