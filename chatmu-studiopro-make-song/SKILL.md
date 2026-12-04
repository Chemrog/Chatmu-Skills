---
name: chatmu-studiopro-make-song
description: >
  Use in Co-Producer when the user wants a whole song, beat or demo built in
  Fender Studio Pro / Studio One ("haz una canción", "full song", "hazme un
  beat", "make a beat", "arma la canción", "song structure"): plan in bars,
  write every part, open it as a new song with tempo and key, load
  instruments and presets (or Chatmu Sound), organize the tracks, put Chatmu
  Ears on the Main bus and listen. Trigger phrases: "canción", "song",
  "beat", "demo", "Studio One", "Studio Pro".
compatibility: chatmu
category: creative
subcategory: studio
shortDesc: "Build a full song in Studio Pro: plan, parts as a new song, instruments, organize, listen"
version: "1.0"
tags: ["studio", "studio-pro", "studio-one", "song", "canción", "beat", "co-producer"]
requiresTools: ["local_studioone_create_song", "local_studioone_session_state", "local_studioone_load_instrument", "local_studioone_list_instrument_presets", "local_studioone_group_tracks"]
---

# Chatmu Studio Pro — Make a Song
**Version:** 1.0
**Load with:** `chatmu-studiopro-compose-core` (REQUIRED before writing notes),
`chatmu-studiopro-genre-guide`, `chatmu-studiopro-session`, `chatmu-studiopro-mix`,
`chatmu-studiopro-export`.

## 1. Plan first, in one short message

Agree on genre, BPM, key, time signature, length and the section plan in **bars**:

```
Pop · 97 BPM · 4/4 · Do mayor · C–G–Am–F
Intro 4 · Verso 8 · Coro 8 · Verso 8 · Coro 8 · Outro 4   (40 compases ≈ 1:39)
```

Ask for an OK. Build the loop (one chorus, 8 bars) first, let them hear it, then the whole
song as version 2.

## 2. Write and open the song

1. Compose every part in the **compact format** (compose-core): `drum_grid`, `chords` by name,
   1–4 bars of notes + `loop_bars`/`times`. Never send hundreds of notes.
2. Pick each track's sound FIRST with `local_studioone_list_instrument_presets` ("drums",
   "Bass", "Pad", "Lead"…) and put it on the track: `instrument: { cid, preset }`.
3. `local_studioone_create_song { tempo, time_signature, key, title, tracks }` — Studio Pro
   opens it as a NEW song with that tempo (the user's current song stays as it was; don't
   call `set_tempo` first). Chatmu waits until it is open: `ready: true`. If `ready: false`,
   Studio Pro is probably asking «Load General MIDI sounds?» — ask the user to press **No**
   and read `session_state`; never create the song twice. With `instrument` on the tracks,
   Chatmu loads every sound right after the song opens and answers `sounds[]` (which
   instrument each track got) — no separate load calls.
4. `local_studioone_session_state` — confirm your names are in `tracks`, each with its `instrument`.

## 3. Sounds

Sounds normally come with `create_song` (step 2). To change one later:
`local_studioone_load_instrument { track, cid, preset }` (it replaces the track's sound; one
call per track). If a `sounds[]` row has no `instrument`, load that one with it.

Chatmu Sound for synths: `local_studioone_load_chatmu_sound { track }`, then
`local_sound_find_preset` / `local_sound_set_preset` (genre factory presets) and
`local_sound_character` to shape it. One Chatmu Sound per track; tell the user which preset.

## 4. Organize (chatmu-studiopro-session)

Color by role (`local_studioone_color_track`: drums red #E53935, bass blue #1E88E5, chords
green #43A047, lead yellow #FDD835) and group with `local_studioone_group_tracks`
(e.g. «Rhythm»: Drums + Bass; «Keys»: Chords + Pad).

## 5. Listen

1. Chatmu Ears on the Main bus: `local_repair { action: "ensure_studioone_master_plugin" }`
   (the user approves; it checks while playing and does nothing if the plugin is already
   there — call it ONCE).
2. `local_studioone_set_loop` over the chorus (seconds = beats × 60 / BPM),
   `local_studioone_play`, then `local_ears_listen`. Describe what you hear in one or two
   lines and propose ONE change.

## 6. Iterate

Note changes = a new version of the song (`create_song` again, title "… v2"); sound, level
and organization changes happen on the open song. Save with `local_studioone_save_or_export`
`{ command: "save" }` (the user approves).

## Limits to say upfront (once)

Chatmu can't edit the notes of a song that's already open, can't move plugin knobs (only
load presets), and can't reorder top-level tracks (folders yes). Play/stop/loop and
volume/pan/mute/solo go through the Chatmu Bridge and are confirmed back (no Mackie Control).
Studio Pro never needs the Accessibility permission for this.
