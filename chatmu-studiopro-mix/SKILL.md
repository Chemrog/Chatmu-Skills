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

## 3. Balance (through the Chatmu Bridge, verified)

All by **track name** (from `session_state`), absolute values, and each answer shows what
Studio Pro now displays (e.g. `"-3.0"`, `"L50"`):

- `local_studioone_set_track_volume { track, volume_db }` — 0 = unity, -6 ≈ half as loud.
  For an instrument track it moves its instrument's output fader (a multi-output drum kit:
  all its outputs).
- `local_studioone_set_master_volume { volume_db }` — the Main fader.
- `local_studioone_set_track_pan { track, pan }` — -1 left, 0 center, 1 right.
- Each track's `mixer.effects` in session_state = how many effects it has (names aren't
  exposed); after `insert_effect` check it went up by one.
- `local_studioone_set_track_mute { track, muted }`, `local_studioone_set_track_solo
  { track, soloed }` — explicit states (unsolo when done).

Clipping (true peak above 0 dBTP in Ears): lower the loudest tracks a few dB and listen again;
report the new numbers. **Never use the Main fader for it**: Chatmu Ears is an insert on the
Main and listens before its fader, so it measures nothing new and the user just hears
everything quieter. Touch the Main only when the user asks. New songs start every track at
-6 dB. Only report a level change that the answer confirmed.

## Limits

No plug-in parameters, no automation, no sends/sidechain routing from Chatmu. Offer the
manual steps when the mix needs them.
