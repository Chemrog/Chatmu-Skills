---
name: chatmu-reaper-make-song
description: >
  Use in Co-Producer when the user wants a whole song, beat or demo built in
  REAPER from scratch ("haz una canción", "full song", "hazme un beat",
  "make a beat", "arma la estructura", "song structure") — tempo and key,
  tracks, sections with markers, then each part. Plans the song in bars and
  converts to seconds for the REAPER tools.
compatibility: chatmu
category: creative
subcategory: studio
shortDesc: "Build a full song in REAPER: plan in bars, tracks, markers, parts, checkpoints"
version: "1.0"
tags: ["studio", "reaper", "song", "canción", "beat", "arrangement", "co-producer"]
requiresTools: ["local_reaper_project_info", "local_reaper_create_track", "local_reaper_create_chord_progression", "local_reaper_create_drum_pattern"]
---

# Chatmu Reaper — Make a Song
**Version:** 1.0
**Load with:** `chatmu-reaper-compose-core` (REQUIRED before any MIDI), `chatmu-reaper-genre-guide`,
`chatmu-reaper-mix`, `chatmu-reaper-render`.

## 1. Plan first, in one short message

Agree on: genre, BPM, key, time signature, length and the section plan in **bars**. Use the
genre defaults when the user doesn't care. Example:

```
Reggaetón · 94 BPM · 4/4 · A minor · Am–F–C–G (1 bar each)
Intro 4 · Verse 8 · Pre 4 · Chorus 8 · Verse 8 · Chorus 8 · Outro 4   (44 bars ≈ 1:52)
```

Ask for an OK, then build. Build the loop (one chorus) first and let them hear it before the
rest of the song.

## 2. Set up the project

1. `local_reaper_project_info` and `local_reaper_list_tracks`: never write over the user's parts.
2. If the project is saved with a name, keep a point before you start:
   `local_daw_checkpoint` `{ message: "antes de: <song>" }`. (Chatmu also saves one automatically
   before the first change of each request.)
3. Tempo and time signature (with the user's OK): `local_reaper_set_tempo`,
   `local_reaper_set_time_signature`. Do it now — every later position is computed from them.
4. Tracks, in order, each `track_type: "instrument"`: Drums, Bass, Chords, Lead (only the
   parts the genre needs). Color them so the session reads at a glance
   (`local_reaper_set_track_color`): drums red, bass blue, chords green, lead yellow.
5. Instruments: `local_reaper_add_fx` per track (user approves). See
   `chatmu-reaper-compose-core` → Instruments.

## 3. Bars → seconds (every call)

```
spb = 60 / bpm ; bpb = numerator × 4 / denominator
start_of_bar(N) = (N − 1) × bpb × spb
length_of(bars) = bars × bpb × spb
```

Write the table once in your reasoning (section → first bar → seconds) and reuse it.
Example 94 BPM 4/4: 1 bar = 2.5532 s → bar 5 = 10.2128 s, bar 13 = 30.6383 s.

## 4. Sections

There is no tool to add markers. Tell the user where each section starts (bar and time) and
suggest adding markers (key **M** in REAPER at the cursor, double-click to name them
"Verso", "Coro"…): `local_harmony_map` and `local_reaper_read_midi` then use them as sections.

## 5. Parts, one section at a time

- **Chords:** `local_reaper_create_chord_progression` per section (`beats_per_chord` = bpb for one
  chord per bar). For a rhythm or voicing of your own, write notes (compose-core).
- **Drums:** `local_reaper_create_drum_pattern` with `repeats` = bars of the section (one-bar
  pattern, `beats` = bpb). Vary the last bar of a section (fill) with its own pattern call.
- **Bass and melody:** `local_reaper_create_midi_item` for the section +
  `local_reaper_add_midi_note` per note (compose-core). Melody last.
- Leave space: intro and outro with fewer parts; the chorus is the fullest section.

Many notes = many calls. Keep each idea ≤ 8 bars and reuse patterns via the shortcut tools.

## 6. Check, listen, iterate

- `local_reaper_read_midi` per section; `local_harmony_map` (source "daw") to confirm the chords.
- `local_reaper_set_cursor_position` + `local_reaper_play`, then ask for feedback.
- Balance with `chatmu-reaper-mix`; export with `chatmu-reaper-render`.
- To go back: `local_daw_versions` → `local_daw_restore` (confirm date + message with the user).

## Don'ts

- Don't build the whole song before the user has heard the loop.
- Don't change tempo mid-build.
- Don't delete or rewrite the user's tracks; add new ones.
