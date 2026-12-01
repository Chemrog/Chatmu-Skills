---
name: chatmu-studiopro-mix
description: >
  Use in Co-Producer to mix in Fender Studio Pro / Studio One: listen with
  Chatmu Ears (Co-Producer Audio on the Main bus), insert EQ, compressor,
  reverb, delay or a mastering chain as presets on tracks or the Main bus,
  third-party plug-ins, and balance with faders, mute, solo and pan. Trigger
  phrases: "mezcla", "mezclar", "mix", "balance", "volumen", "panea",
  "ecualiza", "EQ", "compresor", "reverb", "delay", "masteriza", "master",
  "escucha mi mezcla", "listen", "Studio One", "Studio Pro".
compatibility: chatmu
category: creative
subcategory: studio
shortDesc: "Mix in Studio Pro: Ears on the Main bus, effect presets on tracks/Main, faders and pan"
version: "1.0"
tags: ["studio", "studio-pro", "studio-one", "mix", "mezcla", "eq", "master", "co-producer"]
requiresTools: ["local_studioone_insert_effect", "local_studioone_list_instrument_presets", "local_studioone_session_state", "local_studioone_set_track_volume"]
---

# Chatmu Studio Pro — Mix
**Version:** 1.0
**Use with:** `chatmu-studiopro-session`, `chatmu-studiopro-export`.

Answer in the user's language. Short. One change at a time, then listen again.

## 1. Ears on the Main bus (once per song)

`local_repair { action: "ensure_studioone_master_plugin" }` — loads Co-Producer Audio on the
Main bus (the user approves); if it already streams to Ears it does nothing. Studio Pro must
be **playing** for audio to arrive. Then `local_studioone_play` + `local_ears_listen`, and
`local_ears_track_levels` / `local_ears_analyze_file` when you need numbers.

## 2. Effects = presets

Chatmu inserts effects but **can't move their knobs**: pick the preset that is closest.

1. `local_studioone_list_instrument_presets { kind: "effect", query }` — e.g. "Pro EQ",
   "Compressor", "Room Reverb", "Analog Delay", "Limiter", "Fat Channel". Returns
   `effect`, `preset` and `cid`.
2. `local_studioone_insert_effect { track, cid, preset }` for a track, or
   `{ main: true, cid, preset }` for the Main bus (mastering chain: EQ → compressor → limiter).
3. Third-party plug-ins: `local_studioone_list_plugins { kind: "effect", query }` → insert by
   `cid` without a preset.
4. After inserting, tell the user exactly what went where, and that fine-tuning knobs is a
   manual step (open the plug-in in Studio Pro).

Typical starting points: vocals → "Pro EQ" + "Compressor" vocal presets, a reverb on the
track; drums bus → compressor "glue"; Main → limiter preset last.

## 3. Balance (Mackie Control, not confirmed back)

- `local_studioone_set_track_volume { track_number, volume_db }` — track_number is the
  position in Studio Pro's **Console** (left to right, 1–64), not the name. Approximate dB.
- `local_studioone_set_master_volume`, `local_studioone_toggle_track_mute` /
  `local_studioone_toggle_track_solo` (TOGGLES: ask the current state first),
  `local_studioone_nudge_track_pan` (relative ticks).
- These are blind: after each one, say what you sent and ask the user to confirm, or listen
  with Ears.

## Limits

No plug-in parameters, no automation, no sends/sidechain routing from Chatmu. Offer the
manual steps when the mix needs them.
