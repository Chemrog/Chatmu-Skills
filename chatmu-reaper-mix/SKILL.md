---
name: chatmu-reaper-mix
description: >
  Use in Co-Producer to mix in REAPER: balance levels and panning, load and
  set EQ/compression/reverb (ReaEQ, ReaComp, ReaVerbate…), bypass FX, master
  volume, and listen with Chatmu Ears. Trigger phrases: "mezcla", "mezclar",
  "mix", "balance", "volumen", "panea", "panning", "ecualiza", "EQ",
  "compresor", "compression", "reverb", "suena saturado", "escucha mi mezcla",
  "listen", "Reaper".
compatibility: chatmu
category: creative
subcategory: studio
shortDesc: "Mix in REAPER: levels, pan, ReaEQ/ReaComp/ReaVerbate, bypass, master, Chatmu Ears"
version: "1.0"
tags: ["studio", "reaper", "mix", "mezcla", "eq", "co-producer"]
requiresTools: ["local_reaper_list_tracks", "local_reaper_set_track_volume", "local_reaper_add_fx", "local_reaper_set_fx_parameter"]
---

# Chatmu Reaper — Mix
**Version:** 1.0
**Requires:** «Permitir control» on. Loading a plugin asks the user every time.

## 1. Read before touching

- `local_reaper_list_tracks`: index, name, volume (dB), pan, mute, solo, FX count.
- `local_reaper_list_track_fx` / `local_reaper_list_master_fx`: what is loaded.
- `local_reaper_list_sends`: existing sends (read only — Chatmu can't create sends or buses;
  ask the user to make one with the track's «Route» button if a shared reverb is needed).
- Listen first (section 4) when Chatmu Ears is available.

## 2. Levels and panning

- `local_reaper_set_track_volume` `{ track_index, volume_db }`: −150 = silence, 0 = unity, max +12.
  Move in small steps (1–3 dB); start by pulling the loud tracks down, not pushing others up.
- Rough starting balance: kick and bass the loudest low end, lead/vocal on top, pads and
  chords 4–8 dB under the lead, drums' hats and percussion low.
- `local_reaper_set_track_pan` `{ track_index, pan }`: −1 left … 1 right. Keep kick, bass,
  snare and lead in the centre; spread doubles, hats, percussion and pads (±0.2–0.6).
- `local_reaper_set_track_mute` / `local_reaper_set_track_solo` to compare; always undo a solo
  when done so the user doesn't think tracks vanished.
- Master: `local_reaper_set_master_volume` `{ volume_db }`. Leave headroom: peaks around
  −6 dBFS on the master before any limiting.

## 3. FX

Load with `local_reaper_add_fx` `{ track_index, fx_name }` (or `local_reaper_add_master_fx`); the
user approves each one. Exact names of REAPER's own plugins:

| Need | Plugin | First moves |
|---|---|---|
| EQ | ReaEQ | low cut on everything except kick/bass; cut mud 200–400 Hz; small presence boost 2–5 kHz on the lead |
| Compression | ReaComp | ratio 3–4:1, attack 10–30 ms, release 100–200 ms, 3–6 dB of reduction |
| Reverb | ReaVerbate | short room on drums, longer hall on pads/lead, low wet level |
| Delay | ReaDelay | 1/8 or 1/4 note synced, low feedback |
| Limiter | ReaLimit | master only, ceiling −1 dB |

Then:
1. `local_reaper_fx_parameters` `{ track_index, fx_index }`: names, normalized values (0–1) and the
   formatted value REAPER shows ("-12.0 dB", "4.0:1").
2. `local_reaper_set_fx_parameter` `{ track_index, fx_index, param_index, value }`: the value is
   NORMALIZED 0–1, not dB or Hz. Change it, read `fx_parameters` again and adjust until the
   formatted value is what you want. Never assume a linear mapping.
3. `local_reaper_bypass_fx` `{ bypassed: true/false }` for A/B comparisons; Chatmu can't remove an
   FX (bypass it, or ask the user to delete it).

## 4. Listen with Chatmu Ears

1. The Co-Producer Audio plugin must be on the master: `local_repair` with action
   'ensure_reaper_master_plugin' (asks the user). If REAPER can't find it, the user rescans
   plugins (Settings → Plug-ins → VST → «Re-scan»).
2. Start playback (`local_reaper_play`) at the part to judge, then `local_ears_listen`. With
   REAPER stopped there is nothing to hear: say so and ask to press play.
3. Report what Ears measured (loudness, balance, harsh/muddy ranges) and propose 1–2 moves.
   Never describe the sound without an Ears analysis.

## 5. Safety net

- Before a big change: `local_daw_checkpoint` `{ message: "mezcla antes de: …" }` (project saved
  with a name in a granted folder).
- Undo: `local_daw_undo` (one Chatmu call = one step) or `local_daw_restore`.
- Export the mix with `chatmu-reaper-render`.

## Don'ts

- Don't boost everything; don't push the master above 0 dB.
- Don't load plugins the user didn't ask for in bulk — each one is an approval.
- Don't promise automation, sidechain routing or mastering chains: Chatmu can't do them in
  REAPER yet. Explain the steps for the user to do by hand instead.
