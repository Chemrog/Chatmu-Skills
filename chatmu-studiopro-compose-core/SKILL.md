---
name: chatmu-studiopro-compose-core
description: >
  Use in Co-Producer whenever you write MIDI for Fender Studio Pro / Studio
  One: a melody, chords, a bassline or a drum pattern. In Studio Pro notes go
  in as a NEW song (local_studioone_create_song: named tracks + notes + tempo,
  time signature and key), then each track gets its instrument. Covers beats,
  the pitch map, ranges, drum notes, instruments and presets, and what Chatmu
  can't do (edit notes of an open song). Load it BEFORE
  local_studioone_create_song. Trigger phrases: "hazme una melodía",
  "melodía", "melody", "escribe acordes", "acordes", "chords", "componer",
  "compose", "haz un loop", "make a beat", "progresión", "MIDI", "notas",
  "Studio One", "Studio Pro".
compatibility: chatmu
category: creative
subcategory: studio
shortDesc: "Compose MIDI for Studio Pro: parts as a new song in beats, pitch map, drums, instruments"
version: "1.0"
tags: ["studio", "studio-pro", "studio-one", "fender", "compose", "melody", "melodía", "midi", "co-producer"]
requiresTools: ["local_studioone_create_song", "local_studioone_session_state", "local_studioone_list_instrument_presets", "local_studioone_load_instrument"]
---

# Chatmu Studio Pro — Compose Core
**Version:** 1.0
**Requires:** Chatmu Desktop (Co-Producer) + Fender Studio Pro 8 / Studio One 6–7 with the
«Chatmu Bridge» surface added (Settings → External Devices) and «Permitir control» on.
**Load with:** `chatmu-studiopro-genre-guide` (genre defaults), `chatmu-studiopro-make-song`
(whole songs), `chatmu-studiopro-session` (names, colors, folders), `chatmu-studiopro-mix`.

Answer in the user's language (usually Spanish). Short.

## The one rule: notes enter as a NEW song

Studio Pro doesn't let Chatmu write notes into a song that is already open. So:

- Compose ALL the parts you need (drums, bass, chords, lead…) and send them in ONE
  `local_studioone_create_song` call. Chatmu writes a MIDI file and Studio Pro opens it as a
  **new song**: one named instrument track per part, with tempo, time signature and key.
- To change notes later, send the whole song again as a new version (say so to the user:
  "te abro la versión 2 como canción nueva"). Never promise to edit an open part.
- `local_studioone_add_part` only inserts an EMPTY part (for the user to play or draw in).

## Notes format

`tracks: [{ name, drums?, notes: [[pitch, startBeat, lengthBeats, velocity], …] }]`

- **Beats** (quarter notes) from the **start of the song**: bar N starts at `(N − 1) × 4` in 4/4
  (`× 3` in 3/4). Beat 0 = bar 1. A sixteenth = 0.25, an eighth = 0.5.
- `velocity` 1–127 (ghost notes 40–60, normal 90–105, accents 110–120).
- Length > 0; leave a tiny gap (−0.02) between repeated notes of the same pitch if you want
  them clearly re-triggered.
- Up to 32 tracks, 4000 notes per track. Names are what you'll use later to load instruments,
  color and group: keep them short and clear ("Drums", "Bass", "Chords", "Lead", "Pad").

## Pitch map and ranges

MIDI 60 = middle C (Studio Pro may display it as **C3**; say "Do central" to avoid confusion).

| Part | MIDI range |
|---|---|
| Sub / 808 | 24–40 |
| Bass | 28–48 |
| Chords / pads | 48–72 (keep voicings within one octave + a bit) |
| Lead / topline | 60–84 |
| Bells / plucks high | 72–96 |

## Drums

Mark the track `drums: true` (MIDI channel 10). General MIDI notes, which Studio Pro's Impact
kits follow: **36 kick, 38 snare, 39 clap, 42 closed hat, 46 open hat, 49 crash, 51 ride,
45/47/50 toms**. Put kick, snare and hats in the SAME drum track (one kit plays them all).

## Instruments after the song opens

1. `local_studioone_session_state` — check tempo and that your track names are there (the list
   also shows instrument channels like "Mai Tai 2": ignore those, use your names).
2. Find sounds: `local_studioone_list_instrument_presets` with a query —
   "Kit" (drum kits for Impact), "Bass", "Piano", "Pad", "Lead", "Rhodes"… It returns
   `instrument`, `preset` ("Folder/Title") and `cid`.
3. `local_studioone_load_instrument { track, cid, preset }` per track. Studio Pro is brought to
   the front and runs it; tell the user what you loaded.
4. Chatmu's own synth: `local_studioone_load_chatmu_sound { track }`, then the
   `local_sound_*` tools shape it (see `chatmu-studiopro-make-song`).
5. Third-party instruments (Analog Lab, Kontakt…): `local_studioone_list_plugins` with
   `kind: "instrument"` gives their `cid`; load without a preset.

If a kit query returns nothing, the Impact kits aren't installed: use Chatmu Sound or another
instrument and tell the user.

## Mistakes

- Wrong notes → send a corrected song (new version). Wrong instrument → load again with
  `replace: true`.
- The user can always undo in Studio Pro (⌘Z) or close the new song without saving.
