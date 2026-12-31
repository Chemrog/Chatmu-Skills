---
name: chatmu-studio-genre-reggaeton
description: >
  Produces reggaetón in the user's Ableton Live set: straight dembow (3-3-2
  tresillo feel) at 88–100 BPM, minor-key i–♭VI–♭III–♭VII loops and variants,
  tresillo 808/sub bass, plucked or piano chords, Latin-urban vocal pockets,
  and the three flavours — perreo, romántico/pop and moombahton-leaning.
  Trigger phrases: "dembow dominicano", "reggaeton beat", "make a reggaeton", "dembow", "perreo",
  "Latin urban", "romantic reggaeton", "moombahton", "hazme un reggaetón",
  "beat de reggaetón", "dembow", "perreo duro", "reggaetón romántico",
  "música urbana", "algo tipo Bad Bunny", "ritmo de reggaetón".
compatibility: chatmu
category: creative
subcategory: studio
shortDesc: "Reggaetón: straight dembow, i–♭VI–♭III–♭VII loops, tresillo bass, perreo / romántico / moombahton flavours"
version: "1.2"
tags: [studio, ableton, genre, reggaeton, dembow, perreo, latin, urbano, moombahton, sessions, web]
requiresTools:
  - local_sound_status
  - local_ableton_snapshot
  - local_ableton_tracks
  - local_ableton_set_tempo
  - local_ableton_edit_track
  - local_ableton_create_clip
  - local_ableton_write_notes
  - local_ableton_fire
  - local_ableton_scene_name
  - local_music_theory
  - local_sound_find_preset
  - local_sound_set_preset
  - local_ableton_browser
  - local_ableton_load_device
  - local_ableton_mixer
  - local_ears_track_levels
  - local_harmony_map
  - sessions_create
  - sessions_add_track
  - sessions_write_clip
  - sessions_set_mix
  - sessions_render
---

# Chatmu Studio — Reggaetón

Reggaetón is a **hypnotic loop under a voice**: the dembow never stops, the 4-bar progression
repeats the whole song, and interest comes from the vocal, drops, percussion layers and
filter moves. It sounds fake when the dembow is quantized at one velocity with no timbal/perc
layer, when the bass ignores the tresillo, when the chords are bright pop changes, or when the
producer fills every pocket the singer needs.

Related: `chatmu-studio-hook-melody`, `chatmu-studio-afro-cuban-rhythms` (tresillo, clave
background), `chatmu-studio-bass-lines`, `chatmu-studio-drum-rack`, `chatmu-studio-humanize`,
`chatmu-studio-lyrics-prosody`, `chatmu-studio-arrangement`, `chatmu-mix-by-genre`.

## 1. Brief (ask only what is missing; propose defaults)
| Decision | Options | Default |
|---|---|---|
| Flavour | perreo (hard, club) · romántico/pop (melodic, softer) · old-school (2000s, sparse synth) · moombahton-leaning (108–112, house-ish synths) | perreo |
| Tempo | 88–100 (most hits 90–96) · moombahton 105–112 | 94 |
| Key | natural minor; harmonic minor if the hook wants a V | A minor or C# minor |
| Chord voice | pluck · piano · guitar (nylon/acoustic) · pad · bell | pluck |
| Vocal | rapped/flowed (needs space) · sung (melodic hook) | sung hook + flowed verse |

## 2. Tempo & feel
- **Kick, snare and 808 stay straight; hats and shaker swing lightly** (0.55–0.58). The feel is the dembow's 3-3-2 accent pattern (tresillo) against a
  four-on-the-floor kick.
- Each bar = two "dembow cells"; each cell of 2 beats accents 0, 0.75, 1.5 (3+3+2 sixteenths).
- Romántico sits at 88–92, perreo 92–100, old-school up to 100, moombahton 108–112 (it grew from
  slowing Dutch house to ~108 with a dembow-like kick).

## 3. Groove grid (1 bar; beats from bar start; steps 1–16)
Drum Rack: 36 kick, 38 snare, 37 rim, 39 clap, 42 closed hat, 46 open hat, 70 shaker.
`local_music_theory` `action: drum_pattern` `genre: reggaeton` returns this skeleton.

| Element | Positions (beats) | Steps | Velocity |
|---|---|---|---|
| Kick (36) | 0, 1, 2, 3 | 1 5 9 13 | 105–120, beat 1 hardest |
| Snare (38) | 0.75, 1.5, 2.75, 3.5 | 4 7 12 15 | 95–115, accents on 0.75/2.75 |
| Rim or clap (37/39) | same as snare | 4 7 12 15 | 70–90, layered timbal colour |
| Closed hat (42) | 8ths 0, 0.5 … 3.5 (or 16ths) | odd steps | 60–80 (16ths: 45–70, on-beats louder) |
| Shaker (70) | 16ths | all | 35–60, accent the "&"s |
| Open hat (46) | 1.5 or 3.5, every 2 bars | 7 / 15 | 65–80 |
- **Timbal/perc layer** on its own track: high tom/timbale hits on 0.75, 2.75 and fills of 16ths
  in the last beat of every 4th bar (velocity 50–90 rising). This layer is what makes it Latin
  and not a preset loop.
- Variations every 4–8 bars: drop the kick on beat 1 (just snare cell), a snare roll in 16ths
  across beat 4 (velocity 60→110), or a half-bar with only kick.
- **Perreo**: harder kick, snare layered with a clap, louder rim, more drops (1 bar of only vocal +
  808 before the chorus).
- **Romántico**: softer snare (velocity 85–100), shaker/guitar carry the motion, fewer fills.
- **Old-school**: "Pounder" kit sound — brighter, drier snare, square-wave
  lead stabs, fewer layers.
- **Moombahton-leaning**: same dembow on top of the 4/4 kick at 108–112; bigger snare reverb,
  wobbly mid bass and house synths.
- Humanize the snare/rim layers ±5 ms and velocity ±6 (`local_music_theory` `action: humanize`);
  keep the kick on grid.

## 4. Harmony
- Default **i – ♭VI – ♭III – ♭VII** (Am – F – C – G), 1 chord per bar, 4-bar loop for the whole song.
  `local_music_theory` `action: progression` `genre: reggaeton`.
- Variants: **i – iv – ♭VII – ♭III** (Am – Dm – G – C); **i – ♭VII – ♭VI – ♭VII**; **♭VI – ♭VII – i – i**
  (start on the lift); **i – iv – v – i** (Am – Dm – Em – Am) old-school; harmonic minor
  **i – ♭VI – V** with E major for the hook's leading tone.
- Romántico allows add9 / maj7 colours (Fmaj7, Cadd9) and suspended chords; perreo uses plain
  triads or just a 2-note riff.
- Rhythm of chords: plucks/piano follow the dembow (stabs on 0, 0.75, 1.5, 2, 2.75, 3.5) or a 16th
  arpeggio; pads hold whole bars. Voicing MIDI 55–76, no notes under 50 (the bass owns that).
- **Avoid**: bright major I–IV–V, jazz ii–V, chords changing twice per bar, dense 7th voicings in
  perreo.

## 5. Hook / melody specifics
Build the motif with `chatmu-studio-hook-melody`; in reggaetón:
- **The hook is the vocal.** The instrumental riff (pluck, flute, bell, guitar) is a 1–2-bar motif
  that sets up the topline and then gets out of its way.
- **Syncopation from the tresillo**: melody notes on 0.75 and 1.5 within each 2-beat cell, often
  anticipating the bar by a 16th (start at 3.75 of the previous bar).
- **Vocal pockets**: Latin-urban flows ride 16ths with pickups; sung hooks use repeated notes on
  the 5th and 3rd, falling to the root at the cadence. Leave 4–8 kHz and 300 Hz–3 kHz clear for
  the voice; the riff sits above (MIDI 72–90) or answers between lines.
- Scale-tone choices: natural minor; ♭6–5 and 2–♭3 for the melancholic romántico colour; the
  raised 7th only when the chord is V.
- Call-and-response: vocal line (2 bars) → riff answer (1 bar) → vocal → riff.
- Spanish prosody: stressed syllables (aguda/llana) on strong 16ths — see
  `chatmu-studio-lyrics-prosody`.

## 6. Bass
- **Tresillo per 2 beats**: starts 0, 0.75, 1.5, 2, 2.75, 3.5; durations 0.75, 0.75, 0.5 (repeat);
  root of the bar's chord; octave on the 2nd hit optional.
- Example Am–F–C–G, roots A=45, F=41, C=48 (or 36 for a lower sub), G=43; bar 1: (45, 0, 0.75),
  (45, 0.75, 0.75), (45, 1.5, 0.5), (45, 2, 0.75), (57, 2.75, 0.75), (45, 3.5, 0.5); velocity 100–115.
- Sub/808 range MIDI 33–48; tonic around 33–45. Short notes in perreo for punch; longer sustained
  808 in romántico with an occasional glide into the next chord's root (overlap 0.125 beat +
  glide enabled on the device).
- The kick hits every beat: kick short (≤ 120 ms) and the bass sidechained 2–4 dB, or tune the kick
  to the key.

## 7. Sounds
**Chatmu Sound first (house rule).** Every bass and melodic part (bass/808, keys, pads, plucks,
leads, brass, strings…) gets **Chatmu Sound with a factory preset of this genre**, not Live's
stock instruments (Operator, Grand Piano, Electric…), which sound like generic MIDI:
1. `local_sound_find_preset` with `genre: "Reggaeton"`, the `instrument` and a `character`. If it
   returns `fallback: true`, say it's the closest genre.
2. Load the plugin on the track: searching the browser by name does NOT find plugins, so use
   `local_ableton_browser` `path: "plugins"` (then its VST3 folder) to get Chatmu Sound's `uri`,
   and `local_ableton_load_device` with that `uri`.
3. Right after loading, `local_sound_set_preset { file }` (it goes to the newest instance), then
   `local_sound_status`: that track's instance must show the `preset_name`. An empty
   `preset_name` means no preset is loaded yet — never tweak or write on top of that.
Load every synth track first, then write notes. Live's instruments only when the library has
nothing for that part (say so). **Drums are not Chatmu Sound** (no noise source, no percussion
presets): use a Live Drum Rack / kit or samples; a Chatmu Sound 808 can sit under it as the low end.

- `local_sound_find_preset` with `query: "reggaeton pluck"`, `"reggaeton 808"`,
  `"guitar warm"`, `"keys"`, `"flute"`, `"bell"`, `"synth bright"`, `"brass"`. If the genre returns
  `fallback: true`, say so.
- Browser fallbacks (`local_ableton_browser`): `reggaeton kit`, `dembow`, `timbale`, `perc`,
  `nylon guitar`, `marimba`. Load with `local_ableton_load_device`.
- Old-school: square/saw lead with short decay. Romántico: nylon guitar, Rhodes-ish keys, soft pad.
  Moombahton: detuned saws, horns-like synth stabs.

## 8. Arrangement (bars at 94 BPM; 1 bar ≈ 2.55 s; ~3 min ≈ 70 bars)
| Section | Bars | What plays |
|---|---|---|
| Intro | 4–8 | riff + pad, filtered (low-pass 800 Hz → open), no kick; artist/producer tag |
| Verse 1 | 16 | dembow + bass, chords reduced; vocal flow |
| Pre-chorus | 4–8 | drop kick or bass, risers of snare 16ths, filter opens |
| Chorus | 8–16 | everything + perc layer + riff answers |
| Verse 2 | 16 | variation: different perc, half-bar drops |
| Chorus | 8–16 | full |
| Bridge | 8 | strip to chords + voice, or a perreo break (only drums + bass) |
| Chorus | 8–16 | full, extra layer |
| Outro | 4–8 | riff + vocal tags, filter closes |
- The main transition is the **drop-out**: 1 beat to 1 bar of silence or vocal only, then the
  dembow slams back on beat 1. Name scenes with `local_ableton_scene_name`.

## 9. Mix targets
- Low end: sub/808 at 40–80 Hz, kick punch 60–100 Hz, everything else high-passed (chords 150 Hz,
  hats/perc 300 Hz+).
- Relative levels (bass = 0 dB): kick -1 to -3, snare -2 to -4, rim -6 to -9, hats -12 to -15,
  shaker -16 to -20, chords -8 to -12, riff -6 to -9 (drops under the vocal).
- Space: short plate on the snare (0.6–1.2 s), delay throws (1/8 dotted) on the riff and vocal ends;
  bass and kick mono and dry.
- Loudness: master **-8 to -6 LUFS** integrated, true peak ≤ -1 dBTP; mixdown at -14 to -10 LUFS
  before mastering (`chatmu-master-chain`).
- Check `local_ears_track_levels` for kick/bass masking and the riff vs vocal band; `local_ears_listen`
  for the full mix.

## 10. What ruins it
- Swing on the kick or snare, or the snare on 2 & 4 instead of 0.75/1.5/2.75/3.5.
- No percussion layer: a bare 3-element loop sounds like a demo preset.
- Bass on straight 8ths or holding whole notes in perreo.
- Major pop progressions; chord changes every 2 beats.
- A riff that plays over every vocal line.
- Over-long reverb on the dembow; a kick with a long boomy tail fighting the bass every beat.

## Styles inside the genre
| Style | BPM | What defines it |
|---|---|---|
| Classic (2000s) | 90–100 | i–♭VI–♭III–♭VII, raw dembow, timbales, orchestral synths, gang vocals |
| Modern / urban pop | 85–105 | minor with m7 and maj7, soft spaced dembow, plucks, nylon guitar, clean 808 |
| Dominican dembow | 115–130 | 1–2 chords or none, frantic and repetitive, chopped samples, raw kick and snare |
| Latin trap | 130–150, half-time | harmonic minor or phrygian, trap hats, gliding 808 (see `chatmu-studio-genre-dark-trap`) |

## More grooves
Positions in beats from the start of the bar (0 = first beat, 0.25 = one 16th).
- **Dominican dembow** (125 BPM): kick 0, 1, 2, 3 · snare 0.75, 1.5, 2.75, 3.5, 3.75 · perc on 0, 0.5, 0.75 of each beat · hat on the &.
- **Latin trap** (140 BPM): kick and 808 0, 2.5 · snare 2 · hat 8ths plus 1.25 and a roll at 3.25.

## Exact notes with the genre engine
If you have the tools `genre_guide` and `genre_pattern`, call `genre_guide` `{ genre: "latin" }` and render the parts with
`genre_pattern`, passing `target` = the DAW you write to. Copy the notes as they come; don't retype the times. Without them, use the
grids of this skill.

## Workflow with the tools
1. `local_ableton_snapshot`; `local_ableton_set_tempo` (94 default).
2. Tracks (`local_ableton_edit_track` `create_midi`): Dembow, Perc, Bass, Chords, Riff;
   `local_ableton_tracks` to confirm indices.
3. Dembow: `local_music_theory` `drum_pattern` `reggaeton` → add rim layer, shaker, velocities →
   `local_ableton_create_clip` (4 bars) → `local_ableton_write_notes` → `local_ableton_fire`.
4. Perc layer (timbal fills) → bass tresillo on the chord roots → fire with drums.
5. Chords from `progression` `reggaeton`, rhythm following the dembow; check with `local_harmony_map`.
6. Riff last, leaving vocal space. Fire after each layer so the user can stop you.
7. Rough levels with `local_ableton_mixer`; `local_ears_track_levels` for masking; name scenes.

## Check before you say it is ready
- **Every track sounds.** Load an instrument on each track before writing its notes, and check that it plays across the range of
  that part: some presets are a single sample and answer to one note only.
- **No copied lines.** Two instruments never play the same line by accident (bass and lead is the usual one). A unison is a
  decision: say it.
- **One feel.** Bass, chords and lead use the same swing or triplet grid as the drums. With `genre_pattern`, ask for all the parts
  in one call; if you ask for one alone, pass the `swing` of the groove, or it comes back straight.
- **Phrases, not loops.** A riff or bass line of 1 bar plays 3 times and the 4th time changes to close (A A A B), with a stronger
  ending in bar 8. A 2-bar riff changes its last time. No empty bars by accident. Hats, kick and arpeggios may stay constant.
- **In Ableton Live:** with the first thing you create, call `local_ears_ensure_plugin` so Co-Producer Audio sits last on the Main;
  if it can't be loaded, say it in one line and go on. When the idea is written, fire the scene yourself (`local_ableton_fire`,
  `action: "scene"`) and read each track with `local_ears_track_levels`. Don't end with "press play", and never say that a track
  sounds without its level.
- The dembow itself stays constant: the change every 4 bars goes in the timbal layer, the bass and the melody.

## Hard rules
- Kick and snare on the straight grid (swing only hats/shaker); snare at 0.75, 1.5, 2.75, 3.5; kick on every beat.
- Never a flat loop: every section sounds different, a variation or fill every 4 bars (a bigger one at each
  section end), percussion in the chorus, and the 808 slides (overlap two notes of different pitch).
- Bass follows the tresillo and the chord root.
- One 4-bar chord progression for the song; drums and 808 change with the arrangement, not the chords.
- Always add a perc/timbal or shaker layer with real velocity movement.
- Leave the vocal's pockets; the riff answers, it doesn't duet.
- Say the flavour, key, tempo and progression.

## Tell the user (short)
`Reggaetón perreo · 94 BPM · A minor · Am–F–C–G one bar each · dembow (kick every beat, snare +
rim on 0.75/1.5/2.75/3.5) + shaker 16ths + timbal fill every 4 bars · tresillo sub on the roots ·
pluck stabs on the dembow, 1-bar riff answering the vocal. Tracks: Dembow, Perc, Bass, Chords,
Riff. Next: arrange intro/verse/chorus, or make it romántico at 90?`

## In Chatmu Sessions (web)
**The beat first, in one call:** `sessions_make_beat` `{ song_id, style: "reggaeton" }` writes the whole arrangement
(one track per sound: kick, snare, clap, rim, swung hats, percussion, shaker, gliding 808; intro, verses, pre-chorus,
choruses, bridge, outro; fills) **and Chords, Riff and Pad with Chatmu Sound's reggaeton presets**, in key, on the
dembow and already mixed. Pass `progression` with your chords (`["Am","F","C","G"]`). If its result lists Chords, Riff and
Pad, do NOT add another chord, melody or synth track on top: render and let the user listen, then change those tracks
if asked (another `seed` = another riff). Only if they are missing, write chords and riff with `sessions_write_clip`.
Create the song with `swing: 0.5`. Without that tool, write those layers yourself.
On the web (Co-Producer in the browser) there is no Ableton: the song lives in **Chatmu Sessions**. Keep every musical decision above (BPM, grid, harmony, bass, sounds, arrangement, mix targets) and swap the tools:
| Step | Ableton tools above | Chatmu Sessions |
|---|---|---|
| Song, tempo, key, swing | `local_ableton_set_tempo` | `sessions_create` with `bpm`, `key`, `bars`, `genre: "reggaeton"` (loudness target) and `swing` (0.5 straight, 0.55–0.62 swung, 0.66 triplet) |
| Tracks and sounds | `local_ableton_edit_track`, `local_sound_find_preset`/`set_preset`, browser | `sessions_list_presets` with `genre: "Reggaeton"`, `instrument` and `character` → `sessions_add_track` / `sessions_set_instrument` with the preset id. Drums: `drums:chatmu_basic` (36 kick, 38 snare, 39 clap, 37 rim, 42 closed hat, 46 open hat). If the genre filter returns nothing, call it without `genre` and pick the closest; say so. |
| Notes (drums, bass, chords, melody) | `local_ableton_create_clip` + `write_notes`, `local_music_theory` | `sessions_write_clip` with the same pitches, beats (start/duration in beats from the clip start) and velocities from the grids above; humanize by nudging `start` ±0.01–0.04 beats and varying velocity yourself |
| Mix | `local_ableton_mixer`, devices | `sessions_set_mix` (`hp_hz`, `lp_hz`, `bell`, `comp`, `sends`, `target_lufs`), `sessions_add_insert` (saturation, chorus…), `sessions_add_return` (one reverb + one delay) |
| Structure | scene names | `sessions_set_sections` with the arrangement above (bars from 0, end exclusive) |
| Listen and deliver | fire / export | `sessions_render`, read LUFS/peaks, `sessions_open_song` to show it, `sessions_share_master` for links |
- Sidechain: `sessions_set_sidechain` on the bass/pads with `source` = the drum track (keys on the kick), using the depth/release this skill gives in its sidechain or mix section.
- Not on the web: microphone recording into Sessions, live MIDI, external plugins and `.als` export (that is Chatmu Desktop). Audio from the user arrives as an `upload:` reference from the chat's «+» or «Grabar».
- Work in few calls: create the song, add all tracks with their sounds, write all clips, then mix and render once. Report the real values `sessions_get` returns.
