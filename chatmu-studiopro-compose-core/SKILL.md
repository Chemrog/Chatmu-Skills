---
name: chatmu-studiopro-compose-core
description: >
  Use in Co-Producer whenever you write MIDI for Fender Studio Pro / Studio
  One: a melody, chords, a bassline or a drum pattern. A whole new song goes
  in with local_studioone_create_song (named tracks + notes + tempo, time
  signature and key, sounds); new parts for the OPEN song go in with
  local_studioone_add_notes. Covers beats, the pitch map, ranges, drum notes,
  instruments and presets, and what Chatmu can't do (edit or delete notes
  that are already there). Load it BEFORE local_studioone_create_song or
  local_studioone_add_notes. Trigger phrases: "hazme una melodía",
  "melodía", "melody", "escribe acordes", "acordes", "chords", "componer",
  "compose", "haz un loop", "make a beat", "progresión", "MIDI", "notas",
  "Studio One", "Studio Pro".
compatibility: chatmu
category: creative
subcategory: studio
shortDesc: "Compose MIDI for Studio Pro: parts as a new song in beats, pitch map, drums, instruments"
version: "1.1"
tags: ["studio", "studio-pro", "studio-one", "fender", "compose", "melody", "melodía", "midi", "co-producer"]
requiresTools: ["local_studioone_create_song", "local_studioone_add_notes", "local_studioone_session_state", "local_studioone_list_instrument_presets", "local_studioone_load_instrument"]
---

# Chatmu Studio Pro — Compose Core
**Version:** 1.1
**Requires:** Chatmu Desktop (Co-Producer) + Fender Studio Pro 8 / Studio One 6–7 with the
«Chatmu Bridge» surface added (Settings → External Devices) and «Permitir control» on.
**Load with:** `chatmu-studiopro-genre-guide` (genre defaults), `chatmu-studiopro-make-song`
(whole songs), `chatmu-studiopro-session` (names, colors, folders), `chatmu-studiopro-mix`.

Answer in the user's language (usually Spanish). Short.

## Two ways in: a new song, or a new part in the open song

- **New song:** compose ALL the parts (drums, bass, chords, lead…) and send them in ONE
  `local_studioone_create_song` call. Chatmu writes a MIDI file and Studio Pro opens it as a
  **new song**: one named instrument track per part, with tempo, time signature and key.
- **Open song:** `local_studioone_add_notes { track, start_bar, …same note formats… }` adds a
  NEW part with those notes on an existing track, starting at that bar (1 = song start). The
  song keeps its tempo and key. For a new instrument, first `local_studioone_add_instrument_track`
  and load its sound, then add its notes. Use it for a variation, a fill, a new section, a
  countermelody, or the user's «agrégale un bajo».
- Pick **empty bars**: a part that overlaps an existing one goes ON TOP of it (the part below
  is hidden where they overlap). Chatmu can't edit or delete notes that are already there; one
  `studio_command undo` removes the last part added.
- `local_studioone_add_part` only inserts an EMPTY part (for the user to play or draw in).

## Keep the call small (compact format)

A big `create_song` gets cut off by the output limit. Write each part **once** (1–4 bars) and
let Chatmu repeat it:

```json
{ "tempo": 97, "key": {"tonic": "C", "mode": "major"}, "title": "Pop 97",
  "tracks": [
    { "name": "Drums", "loop_bars": 1, "times": 8, "drum_grid": [
        { "sound": "kick",       "steps": "x.......x.x....." },
        { "sound": "snare",      "steps": "....x.......x..." },
        { "sound": "closed_hat", "steps": "x.x.x.x.x.x.x.x." } ] },
    { "name": "Chords", "loop_bars": 4, "times": 2, "chords": { "progression": "C G Am F" } },
    { "name": "Bass", "loop_bars": 4, "times": 2, "notes": [[36,0,1.5,100], [36,2,1,90], …] } ] }
```

- `drum_grid`: one row per sound, **16 steps per 4/4 bar** (sixteenths): `x` hit, `X` accent,
  `o` soft, `.` rest; `|` and spaces are ignored. Sounds: kick, snare, rim, clap, closed_hat,
  pedal_hat, open_hat, tom_low, tom_mid, tom_high, crash, ride, tambourine, cowbell, shaker
  (or `note` for any MIDI note). A track with `drum_grid` goes to the drum channel by itself.
- `chords`: names separated by spaces (C, Cm, C7, Cmaj7, Cm7, Cdim, Caug, Csus2, Csus4, C6,
  C9, Cadd9, C5, C/E). One bar each unless `beats_per_chord`; `octave` 4 = roots around C4.
- `loop_bars` = length of what you wrote (in bars); `times` = how many times it plays.
  Anything written past `loop_bars` is dropped. Use explicit `notes` only for melodies and
  bass lines, and only for the bars that differ.
- Sections that change (verse vs chorus) → a separate track per section, or a v2 song later.

## Notes format

`notes: [[pitch, startBeat, lengthBeats, velocity], …]`

- **Beats** (quarter notes) from the **start of the pattern** (= the song start when there is
  no `loop_bars`): bar N starts at `(N − 1) × 4` in 4/4 (`× 3` in 3/4). Beat 0 = bar 1.
  A sixteenth = 0.25, an eighth = 0.5.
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

Use `drum_grid` (above), or explicit notes with `drums: true` (MIDI channel 10). General MIDI notes, which Studio Pro's Impact
kits follow: **36 kick, 38 snare, 39 clap, 42 closed hat, 46 open hat, 49 crash, 51 ride,
45/47/50 toms**. Put kick, snare and hats in the SAME drum track (one kit plays them all).

## Instruments (best: in the same create_song call)

Give each track `instrument: { cid, preset }` inside `create_song` and Chatmu loads them all
as soon as the song opens (answer: `sounds[]`). Look the presets up first (step 2 below).
To change a sound later, use `local_studioone_load_instrument`.

The new song brings its own tempo: **don't** call `set_tempo` before `create_song` (it would
change the user's previous song).

1. `local_studioone_session_state` — check `tracks` has your names. `instruments` lists the
   instrument OUTPUT channels ("Mai Tai 2"): they are not tracks and not duplicates.
   `studio_pro_own_tracks` (e.g. «Pista de acordes» / Chord Track) belong to Studio Pro:
   never try to delete or load sounds on them.
2. Find sounds: `local_studioone_list_instrument_presets` with a query —
   "drums" (drum kits), "Bass", "Piano", "Pad", "Lead", "Rhodes"… It returns
   `instrument`, `preset` ("Folder/Title") and `cid`.
   **Drums = an Impact kit** (`drum_kit: true`, e.g. "Base Kit", "Modern Kit", "Future Pop Kit").
   Never put a synth patch named like a drum (Mai Tai "Dusty Drum") on the drum track: it is a
   synth, not a kit. Impact follows the General MIDI drum map, so `drum_grid` plays right.
3. `local_studioone_load_instrument { track, cid, preset }` — **one call per track**, one after
   another (don't announce four and make one). It REPLACES what the track had, so loading again
   swaps the sound (no «Mai Tai 2, 3…» pile-up). Tell the user what you loaded.
4. Chatmu's own synth: `local_studioone_load_chatmu_sound { track }`, then the
   `local_sound_*` tools shape it (see `chatmu-studiopro-make-song`).
5. Third-party instruments (Analog Lab, Kontakt…): `local_studioone_list_plugins` with
   `kind: "instrument"` gives their `cid`; load without a preset.

Only presets whose sounds are installed are listed. If the answer has a `note` saying the
Presence library is missing, Studio Pro has no real piano/organ/guitar/strings: for keys use Mai
Tai "Poly" presets or "Mai Rhodorgan", Chatmu Sound, or a third-party plug-in
(`local_studioone_list_plugins`), and tell the user once they can install Presence from Studio
Pro's Sound Sets. If a kit query returns nothing, the Impact kits aren't installed: same idea.

## Mistakes

- Wrong notes in a part you just added → `studio_command undo` and add it again. In a new song
  → send a corrected song (new version). Wrong instrument → just load again on the same track
  (it replaces).
- The user can always undo in Studio Pro (⌘Z) or close the new song without saving.
