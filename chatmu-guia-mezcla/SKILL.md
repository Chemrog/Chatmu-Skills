---
name: chatmu-guia-mezcla
description: >
  Mixing advice: balance, panning, EQ, compression, reverb and delay. Works without a DAW. Trigger phrases: "mezcla", "mezclar", "ecualizar", "compresión", "reverb", "la voz se pierde", "kick y bajo", "mix", "mixing", "EQ".
compatibility: chatmu
category: creative
subcategory: studio
shortDesc: "Mixing advice: balance, panning, EQ, compression, reverb and delay."
version: "1.0"
tags: ["studio","mixing","eq","compression","reverb","balance"]
---

# Mixing

## How to work
- Answer in the user's language, short and concrete. Say what to do, with bar counts, notes, frequencies or settings they can try.
- This skill works with no DAW connected: give advice, a plan the user can follow by hand, and listening checks. Never claim you heard, measured or edited anything unless a tool in this chat actually did it.
- If a DAW or listening tool is connected, you may use it, and then report only real values from it.
- Ask at most one question before giving a first useful answer: genre or reference, and what they already have. State your assumption if you go ahead without it.
- Starting values are starting points: say so, and tell the user what to listen for.
- Do not invent sample pack names, songs, figures or credits. To recommend samples, describe what to search for (type, key, BPM, character).

## Order
1. Organise and name tracks, group them (drums, bass, music, voices).
2. Static balance with faders and panning only. Most problems are level.
3. EQ, then compression, then space (reverb, delay), then automation.
Leave the master peaking around -6 dBFS with no limiter for mastering.

## Panning
Center: kick, snare, bass, lead vocal. Sides: doubles, guitars, pads, percussion. Check in mono.

## EQ starting points (cut before boosting)
| Source | Try |
|---|---|
| Kick | body 50-100 Hz; cut box 300-500 Hz; click 2-5 kHz |
| Bass | weight 60-120 Hz; audible on phones at 700 Hz-1.5 kHz |
| Vocal | high-pass 80-120 Hz; mud 200-400 Hz; presence 3-5 kHz; harsh 2.5-4 kHz; sibilance 5-9 kHz |
| Guitars, keys, pads | high-pass 100-200 Hz; leave room at 1-4 kHz for the voice |

## Compression starting points
| Source | Ratio | Attack | Release | Gain reduction |
|---|---|---|---|---|
| Vocal | 3:1-4:1 | 5-15 ms | 50-150 ms | 3-6 dB |
| Drum bus | 2:1-4:1 | 20-30 ms | 100 ms or auto | 2-4 dB |
| Bass | 3:1-5:1 | 10-30 ms | 80-150 ms | 3-6 dB |

## Space
Use sends. Short reverb for closeness, long for distance, delay in time with the tempo (quarter note ms = 60000 / BPM). High-pass the returns. Pre-delay 20-40 ms keeps the voice forward.

## Common complaints
- Muddy: too much 200-400 Hz across many tracks.
- Kick and bass fight: choose who owns the lowest octave; sidechain or EQ the other.
- Voice buried: lower what competes at 1-4 kHz before raising the voice.
- Harsh: check 2.5-5 kHz at low volume.

## Check
Low volume, mono, headphones, speakers, phone, and against a reference matched in loudness.
