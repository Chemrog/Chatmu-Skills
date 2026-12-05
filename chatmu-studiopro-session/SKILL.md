---
name: chatmu-studiopro-session
description: >
  Use in Co-Producer to read and organize a Fender Studio Pro / Studio One
  session the way a producer does, and to record: read tempo, loop and
  tracks; rename, color, group tracks into folders by role, reorder inside a
  folder; tempo and loop; arm a track, metronome, count-in and record;
  markers, undo. Trigger phrases: "organiza las pistas", "ponle nombre",
  "renombra", "colores", "agrupa", "carpetas", "ordena", "graba",
  "grabar", "record", "metrónomo", "click", "tempo", "loop", "marcador",
  "deshacer", "Studio One", "Studio Pro".
compatibility: chatmu
category: creative
subcategory: studio
shortDesc: "Studio Pro session: read it, rename/color/folders, tempo and loop, arm and record"
version: "1.0"
tags: ["studio", "studio-pro", "studio-one", "session", "organize", "record", "grabar", "co-producer"]
requiresTools: ["local_studioone_session_state", "local_studioone_rename_track", "local_studioone_color_track", "local_studioone_group_tracks", "local_studioone_arm_track", "local_studioone_studio_command"]
---

# Chatmu Studio Pro — Session (organize and record)
**Version:** 1.0
**Use with:** `chatmu-studiopro-make-song`, `chatmu-studiopro-mix`.

Answer in the user's language. Short. Studio Pro is brought to the front before each change
(it only runs Chatmu's commands while it is the active app).

## Read first

`local_studioone_session_state` returns, each in its own list:

- `transport`: tempo, playing, recording, loop (+ `loop_start_s` / `loop_end_s` in **seconds**).
- `tracks`: the song's real tracks in order — `kind` (instrument / audio / folder), `folder`
  (the folder it's in), `color`, `armed`. Act ONLY on these names.
- `instruments`: instrument output channels ("Impact XT 1", "Mai Tai 2"). Not tracks.
- `studio_pro_own_tracks`: Studio Pro's own (Chord Track, Arranger, markers…). Leave them alone.
- `buses`, `inputs`, `main`.

After `group_tracks`, the moved tracks show `folder: "<name>"` — that's how you check it worked
(the folder may appear collapsed in Studio Pro).

## Organize

1. **Roles first.** Decide each track's role from its name/instrument (drums, bass, chords,
   lead, vocals, FX). Show the plan in one short list and get an OK.
2. **Rename:** `local_studioone_rename_track { track, new_name }` — short and clear
   ("Kick", "Bass", "Keys", "Lead Vox").
3. **Color:** `local_studioone_color_track { track, color: "#RRGGBB" }`. Default palette:
   drums #E53935, bass #1E88E5, chords/keys #43A047, lead #FDD835, vocals #8E24AA,
   FX #00ACC1. If the user has a palette, use theirs.
4. **Group:** `local_studioone_group_tracks { folder, tracks, color }` — one folder per role
   (Drums, Bass, Keys, Vocals). The folder appears where its first track was.
5. **Order:** inside a folder, `local_studioone_move_track { track, position }` (0 = first).
   Studio Pro can't reorder top-level tracks from outside: order the session by folders.

Re-read with `session_state` and report the result in one line.

## Tempo, loop, markers

- `local_studioone_play` / `local_studioone_stop` / `local_studioone_toggle_loop` — through the
  Chatmu Bridge, verified (`playing` / `loop` in the answer). No Mackie Control needed.
- `local_studioone_set_tempo { bpm }` — changes the OPEN song and reads back the value Studio
  Pro applied. For a new song, `create_song` sets the tempo.
- `local_studioone_set_loop { enabled, start_seconds, end_seconds }` — seconds =
  beats × 60 / BPM (bar N at 97 BPM 4/4: (N−1) × 4 × 60 / 97).
- `local_studioone_studio_command`: `insert_marker`, `next_marker`, `previous_marker`,
  `return_to_zero`, `undo`, `redo`, `zoom_full`, `toggle_editor`, `toggle_console`.

## Record

1. New part? `local_studioone_add_instrument_track { name }` (instrument) or
   `local_studioone_create_audio_track { name, stereo? }` (audio; mono by default, its input is
   the user's interface; answers `created: true`). No Accessibility permission needed.
2. `local_studioone_arm_track { track, armed: true }`. Note: Studio Pro arms the SELECTED
   instrument track automatically — selecting another track later moves the arm.
3. Click and count-in: `local_studioone_set_click { on }` and `local_studioone_set_precount
   { on }` — explicit on/off, read back (`transport.click` / `transport.precount` in
   session_state). Don't use the toggle commands.
4. `studio_command` `record` to start, `stop` to stop. Then `undo` if the take is bad.

Chatmu can't choose the audio input or check the level: ask the user to check the input
meter before recording.
