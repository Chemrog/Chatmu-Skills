---
name: chatmu-reaper-compose-core
description: >
  Use in Co-Producer whenever you write MIDI into REAPER: a melody, chords, a
  bassline or a drum pattern. Covers the composing flow (create_midi_item +
  add_midi_note, chord and drum shortcuts), SECONDS vs beats, the pitch map
  (MIDI 60 = C4 in Reaper), instruments, ranges and how to fix a mistake.
  Load it BEFORE local_reaper_create_midi_item / local_reaper_add_midi_note.
  Trigger phrases: "hazme una melodía", "melodía", "melody", "escribe
  acordes", "acordes", "chords", "componer", "compose", "haz un loop",
  "make a beat", "progresión", "MIDI", "notas", "Reaper".
compatibility: chatmu
category: creative
subcategory: studio
shortDesc: "Compose MIDI in REAPER: seconds vs beats, items and notes, chords, drums, pitch map"
version: "1.0"
tags: ["studio", "reaper", "compose", "melody", "melodía", "midi", "co-producer"]
requiresTools: ["local_reaper_project_info", "local_reaper_create_midi_item", "local_reaper_add_midi_note", "local_reaper_read_midi"]
---

# Chatmu Reaper — Compose Core
**Version:** 1.0
**Requires:** Chatmu Desktop (Co-Producer) + REAPER prepared for Chatmu, with «Permitir control» on.
**Load with:** `chatmu-reaper-genre-guide` (genre defaults), `chatmu-reaper-make-song` (whole songs),
`chatmu-reaper-mix` (levels and FX).

## The flow (in this order)

1. **Brief.** Genre, tempo, key, mood, length. If two or more are missing ask ONE short
   question; otherwise use the defaults in `chatmu-reaper-genre-guide`.
2. **Read the project:** `local_reaper_project_info` (tempo, time signature, length, markers) and
   `local_reaper_list_tracks`. To match existing parts read their notes with
   `local_reaper_read_midi` (only the beats you need: `from_beat` / `to_beat`).
3. **Tempo:** change it only with the user's OK (`local_reaper_set_tempo`). Set it BEFORE writing:
   every position you send is in seconds, computed from the tempo.
4. **Write in this order:** chords → bass → drums → melody → listen.
5. **One track per part:** `local_reaper_create_track` `{ name, track_type: "instrument" }`, named
   clearly ("Chords", "Bass", "Drums", "Lead"). The new track is at the end: its index is
   the track count before you created it (check with `local_reaper_list_tracks`).
6. **An instrument on it** (or it stays silent): see «Instruments» below.

Write at most 8 bars per idea; let the user react before writing more.

## Seconds, not beats (critical)

REAPER's MIDI tools take **seconds**. Convert every musical position:

```
seconds_per_beat = 60 / bpm
beats_per_bar    = numerator × 4 / denominator      (4/4 → 4, 3/4 → 3, 6/8 → 3)
bar N starts at  = (N − 1) × beats_per_bar × seconds_per_beat   (bar 1 = 0 s)
```

Example at 90 BPM in 4/4: 1 beat = 0.6667 s, 1 bar = 2.6667 s, bar 5 starts at 10.6667 s,
an eighth note = 0.3333 s, a sixteenth = 0.1667 s. Round to 4 decimals; never guess.

- `local_reaper_create_midi_item` `{ track_index, start_position, length }`: both in seconds from
  the PROJECT start. It returns `item_index` — use that one.
- `local_reaper_add_midi_note` `{ track_index, item_index, pitch, start, length, velocity, channel }`:
  `start`/`length` in seconds from the ITEM start. One call = one note; a chord = several calls
  with the same `start`. Keep notes inside the item (start + length ≤ item length).
- `local_reaper_read_midi` answers in **beats** (quarter notes from the project start). Convert
  back with the same formulas before comparing.

## Shortcuts (fewer calls, same result)

- **Chords:** `local_reaper_create_chord_progression`
  `{ track_index, chords: "Am,F,C,G", start_position, beats_per_chord }` — one item, every
  chord voiced around middle C, all at velocity 100. Types: maj, m/min, dim, aug, maj7, m7/min7,
  7/dom7, dim7, hdim7, sus2, sus4 ("Cm7,Fm7,Bb7,Ebmaj7"). Use it for block chords; write
  the notes yourself for voicings, inversions, rhythms or arpeggios.
- **Drums:** `local_reaper_create_drum_pattern`
  `{ track_index, pattern, start_position, beats, repeats }` — General MIDI notes on channel 9
  (10 in REAPER's 1-based display). One character per step, the whole string spread over
  `beats` beats (16 characters over 4 beats = sixteenth notes). `k` kick 36, `s` snare 38,
  `h` closed hat 42, `o` open hat 46, `t` low tom 41, `m` mid tom 45, `f` high tom 48,
  `c` crash 49, `r` ride 51, `.` rest. Velocity is fixed at 100: for ghost notes or accents
  write those hits with `add_midi_note` (channel 9) in a second item.

## Pitch map

REAPER names **MIDI 60 as C4** (middle C). `MIDI = 12 × (octave + 1) + pitch class`, with
C=0, C#=1, D=2, D#=3, E=4, F=5, F#=6, G=7, G#=8, A=9, A#=10, B=11. Always reason in MIDI
numbers; when you quote a note name, say "C4 = middle C".

| Part | MIDI range | Notes |
|---|---|---|
| Sub / 808 | 24–43 | one note at a time |
| Bass | 28–55 | roots, fifths, octaves |
| Chords / keys / pads | 48–79 | no 3rds or 7ths below ~52 (mud) |
| Lead / melody | 60–84 | singable span ≈ an octave and a half |
| GM drums (channel 9) | 35–59 | see the drum letters above |

## Instruments

A MIDI track with no instrument makes no sound. Load one with `local_reaper_add_fx`
(the user approves) using the exact name from REAPER's FX browser:
- **ReaSynth** (comes with REAPER): quick bass, lead or pad to hear the idea.
- Drums need a drum plugin that follows General MIDI (the user's own kit, or a free one
  such as MT-PowerDrumKit). Ask which one they have; never invent a plugin name.
- If the plugin is not found, ask the user to check the name in REAPER's FX browser.
Check what is loaded with `local_reaper_list_track_fx`.

## Melody rules (short)

- Stay in the key; land on chord tones on strong beats, passing notes on weak ones.
- Mostly steps, few leaps; after a leap, step back the other way.
- Repeat a 1–2 bar motif and vary its ending; leave rests so it can breathe.
- Velocity 70–110: accent the downbeats, softer passing notes.

## Check and listen

1. `local_reaper_read_midi` with the beats you just wrote and compare with what you meant.
2. `local_reaper_set_cursor_position` to the start of the part, then `local_reaper_play`;
   stop with `local_reaper_stop`.
3. For chords per bar: `local_harmony_map` with source "daw" (REAPER markers and regions
   are the sections).
4. Offer 1–2 concrete changes, not ten.

## Fixing a mistake

There is no tool to edit or delete single notes or items. Choose:
- **Undo the whole request** (best): `local_daw_restore` with which="last_change" — Chatmu saved
  a restore point before the first change of this request (needs the project saved with a
  name in a granted folder).
- **Undo the last few calls:** `local_daw_undo` `{ steps }` — every Chatmu call is ONE undo
  step in REAPER, so 8 notes = 8 steps (max 50).
- **Start the part over:** `local_reaper_delete_track` (the user approves it by name) and write it again.

## Don'ts

- Don't send beats where seconds are expected (the part would come out at the wrong place).
- Don't change the tempo after writing without warning the user: depending on the project's
  timebase the items can move off the bar grid. If it happened, check with
  `local_reaper_read_midi` and offer to restore the point from before.
- Don't write on a track that has audio or someone else's part; make a new track.
- Don't claim you heard something unless Chatmu Ears returned an analysis (`chatmu-reaper-mix`).
