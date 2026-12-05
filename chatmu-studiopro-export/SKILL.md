---
name: chatmu-studiopro-export
description: >
  Use in Co-Producer to save or export a Fender Studio Pro / Studio One song:
  save it, open Export Mixdown or Export Stems for the user to confirm, then
  check the exported WAV with Chatmu Ears (loudness, true peak, dynamics) and
  against a reference. Trigger phrases: "guarda", "save", "exporta",
  "exportar", "render", "bounce", "mixdown", "stems", "bájalo a WAV", "mp3",
  "revisa el master", "Studio One", "Studio Pro".
compatibility: chatmu
category: creative
subcategory: studio
shortDesc: "Save/export in Studio Pro (Mixdown/Stems dialog), then check the WAV with Chatmu Ears"
version: "1.0"
tags: ["studio", "studio-pro", "studio-one", "export", "mixdown", "stems", "co-producer"]
requiresTools: ["local_studioone_save_or_export"]
---

# Chatmu Studio Pro — Save and Export
**Version:** 1.0
**Use with:** `chatmu-studiopro-mix`.

## Save

`local_studioone_save_or_export { command: "save" }` — the user approves each time. A song
Chatmu created (from create_song) was never saved: plain `save` does nothing there, use
`{ command: "save_as" }` — Studio Pro's Save As dialog opens and the USER picks the name and
folder and presses Save. Dialog commands answer at once (`dialog: true`); don't wait on them.

## Export

1. Before exporting, set the range: loop over the whole song with
   `local_studioone_set_loop` (seconds) if the user wants "loop range", or leave it to the
   dialog's "Between song start/end markers".
2. `local_studioone_save_or_export { command: "export_mixdown" }` or `"export_stems"` — opens
   Studio Pro's dialog (the user approves). Chatmu can't press Export: give the settings in one
   line and let the user confirm:
   - Streaming master: WAV 24-bit, 44.1 or 48 kHz, "Between Song Start/End".
   - Stems: one file per track or per folder, same format.
3. Ask where they saved it. If the folder isn't granted to Chatmu, ask them to grant it.

## Check the file

- `local_ears_analyze_file { path }` — integrated LUFS, true peak, dynamics. Typical
  streaming targets: −14 LUFS (Spotify/YouTube), true peak ≤ −1 dBTP.
- Compare with a reference the user gives: analyze both and report 3 concrete differences.
- If it's too quiet or clips, go back to `chatmu-studiopro-mix` (limiter preset on the Main
  bus) and export again.
