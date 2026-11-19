---
name: chatmu-reaper-render
description: >
  Use in Co-Producer to export (render / bounce) the REAPER project to an
  audio file: WAV, FLAC, MP3 or OGG, into a folder the user granted, never
  overwriting a file. Also covers checking the export with Chatmu Ears.
  Trigger phrases: "exporta", "exportar", "render", "renderiza", "bounce",
  "bájalo a WAV", "mp3", "mándame la mezcla", "export the song", "Reaper".
compatibility: chatmu
category: creative
subcategory: studio
shortDesc: "Export the REAPER project to WAV/FLAC/MP3/OGG in a granted folder, then check it"
version: "1.0"
tags: ["studio", "reaper", "export", "render", "bounce", "co-producer"]
requiresTools: ["local_reaper_render_project"]
---

# Chatmu Reaper — Render (export)
**Version:** 1.0

## What the tool does

`local_reaper_render_project` renders the **whole project** (start to end) to ONE new file. The
user approves every render. Arguments:

| Arg | Values | Default |
|---|---|---|
| `output_path` | absolute path of a NEW file, extension = format | — |
| `format` | wav, flac, mp3, ogg | wav |
| `sample_rate` | 44100, 48000, 88200, 96000 | 48000 |
| `bit_depth` | 16, 24, 32 | 24 |
| `channels` | 1, 2 | 2 |

It refuses: a folder the user didn't grant with **write** access (Chatmu app → Acceso local),
a path whose extension doesn't match the format, and a file that already exists (Chatmu never
overwrites a render).

Not available: stems (one file per track), a time selection or a region only, normalizing,
mastering. To export one part, the user mutes/solos tracks first
(`local_reaper_set_track_mute` / `local_reaper_set_track_solo`) and you render once per version —
say so and undo the solos afterwards.

## Flow

1. **Where:** ask (or reuse) a granted folder. Name the file after the song and version, with
   a date: `/Users/<them>/Music/Exports/mi-cancion_mix-v2_2026-11-18.wav`. If a file with that
   name exists, add `-2`, `-3`.
2. **Format:** WAV 48 kHz / 24-bit for mixing or mastering elsewhere; WAV 44.1 kHz / 16-bit for a
   CD-style master; MP3 to share quickly; FLAC for lossless and smaller.
3. **Before rendering:** check the master isn't clipping (`chatmu-reaper-mix`, Chatmu Ears) and
   that no track is soloed or muted by mistake (`local_reaper_list_tracks`).
4. **Render:** `local_reaper_render_project`. Long projects take a while; wait for the answer.
5. **Tell the user** the exact file path.
6. **Check it (optional):** `local_ears_analyze_file` with that path for loudness (LUFS), true
   peak and spectrum — these numbers ARE valid for delivery (the live Ears stream is only
   indicative).

## Warn the user once

The tool leaves the project's render settings (output folder/name, format, sample rate,
channels, bounds = entire project) set to what Chatmu used; REAPER keeps them if the project
is saved. If they rely on their own render presets, tell them to check File → Render next time.

## Don'ts

- Don't invent folders: only paths inside a granted folder.
- Don't render repeatedly to "test": every render is an approval and a new file.
- Don't promise stems or region renders: not available in REAPER yet.
