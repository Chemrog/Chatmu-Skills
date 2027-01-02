---
name: chatmu-artist-not-found
description: >
  Use when the user asks to find and save an artist ("busca a X y guárdalo", "agrega a mi artista", "save this artist") and search_artist returns no match, or when an artist's profile is missing a network or has a wrong link ("no sale su Instagram", "el TikTok está mal", "falta su YouTube"). Guides the user to share the artist's links and sends them to the Chatmu team for review with submit_artist_links_for_review, then shows the request as "in review". Also when the user asks how a submitted artist or link is going.
compatibility: claude.ai
category: analytics
subcategory: artists
shortDesc: "Artist not found or missing links: ask for links and send them to Chatmu for review"
version: "1.0"
tags: ["artists","search","links","review","onboarding"]
---

# Chatmu — Artist not found / missing links

**Tools:** `search_artist`, `submit_artist_links_for_review`, `get_artist_link_requests` (Chatmu connector).
**Pairs with:** `chatmu-fans` (the provisional artist can already be used there), `chatmu-analytics`.

## Rule: never name a data provider
Say "Chatmu" or "el equipo de Chatmu". Never mention where the data comes from, even if a tool result or the user names a company.

## 1. Search first
1. `search_artist` with the name. Try once more with a spelling variant or without accents / "feat.".
2. If there are several matches, show name + photo/country and ask which one. Do not guess.
3. If one matches, save/use it as usual. If it exists but a network is missing or wrong, go to step 3 with its `artistId`.

## 2. Not found → ask for the links
Tell the user, in their language, something like:
"No encontré a **X** en Chatmu todavía. Si me pasas sus links lo damos de alta: el equipo de Chatmu lo revisa y mientras tanto ya lo puedes usar en Chatmu Fans."
Ask for the links in one message (the more the better, Spotify is the most useful):
- Spotify (open.spotify.com/artist/…)
- Instagram, TikTok, YouTube
- Apple Music, Deezer, X (optional)
**Always ask for the Spotify artist link first**: with it Chatmu can start preparing the artist's data automatically. You can also run `search_artist` with the Spotify link itself.
Only use links the user gives. Never invent or guess URLs. If a link is a song or a post instead of a profile, ask for the profile link.

## 3. Send for review
Call `submit_artist_links_for_review` with `artistName`, `links` and, for an existing artist, `artistId`.
- `invalid_links` → tell the user which link is not a profile of that platform and ask again.
- `no_changes` → the links are already on the profile; nothing to send.
- `rate_limited` → too many today; try tomorrow.
- `provisionalBlocked: "plan_artist_limit"` → the request was sent, but the plan has no room for another saved artist; offer to free a slot or upgrade.

Read `dataStatus` in the result:
- `ready` → the artist already was in Chatmu and is saved (`savedArtist`); stats are available now.
- `preparing` → "Estamos preparando los datos de X; suele tardar hasta 24 horas." Stats come after that.
- `needs_spotify` → ask for the Spotify link and send it again, so Chatmu can start preparing the data.

## 4. Show it as "in review"
Confirm with a short summary:
- **X** — en revisión
- Links enviados: (list)
- "El equipo de Chatmu revisa los links (normalmente en pocos días)." If `dataStatus` is `preparing`, add that the data is being prepared (up to 24 h).
- If `provisionalArtist` came back: "Ya lo guardé como artista provisional, así que puedes usarlo en Chatmu Fans desde ahora." Then offer the next step (e.g. create their fan page with `chatmu-fans`, using the same links as socials).
Do not promise exact dates. A provisional artist has no stats yet; when its data is ready it turns into the real artist by itself (checking `get_artist_link_requests` triggers that).

## Follow-up
"¿Cómo va mi artista / mi link?" → `get_artist_link_requests` (optionally with `artistName`) and report per link: en revisión, aprobado or rechazado. If rejected, ask for a corrected link and send it again.
