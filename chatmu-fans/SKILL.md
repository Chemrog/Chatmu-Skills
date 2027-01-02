---
name: chatmu-fans
description: >
  Use when the user wants to build or talk to their direct fan base with Chatmu Fans (fans_* tools): smart links, pre-release "notify me" pages, show pages with RSVP and tickets, artist bio page, audience by city and country, segments and fan emails. Trigger phrases: "smart link", "link de mi canción", "avísame cuando salga", "página de fans", "mis fans", "lista de fans", "RSVP", "mandar correo a mis fans", "fan page".
compatibility: claude.ai
category: business
subcategory: marketing
shortDesc: "Smart links, fan pages, audience and fan emails with Chatmu Fans"
version: "1.0"
tags: ["fans","smart-link","audience","email","release"]
---

# Chatmu — Fans

**Required connector:** Chatmu Fans (`fans_*` tools). If the tools are not available, tell the person to add it from Marketplace › Connectors and stop.
**Pairs with:** `chatmu-release` (release plan), `chatmu-fan-dna` (understand who listens), `chatmu-shows` (show dates).

## Start
1. `fans_list_artists`. If the artist is missing, `fans_upsert_artist` (name, photo, bio, color, social links). If the artist does not exist in Chatmu yet, use `chatmu-artist-not-found` to send their links for review; the provisional artist works here meanwhile.
2. The public address is fans.chatmu.io/<handle>/<artist>/<page>. If there is no handle yet, propose one and set it with `fans_set_handle` after they agree.

## Create a page
`fans_create_page` with the right type:
| Goal | Type | Ask for |
|---|---|---|
| Released song | release | any Spotify, Apple Music or YouTube link (fills stores, title, cover) |
| Coming song | notify or release with a future date | release date; fans get an email that day automatically |
| Concert | show | date, venue, city, tickets link |
| All links | bio | links |
Create it as a draft, show the link, and publish only when they approve (`fans_update_page`, status live). Edit or archive with `fans_update_page`; see all with `fans_list_pages`.

## Read the results
- `fans_page_stats`: views, clicks by platform, signups, conversion, countries and cities.
- `fans_audience` and `fans_list_fans`: totals, reachable, cities, pages. Say the real numbers; with few data, say so.
- `fans_tag_fans` to save a segment (for example everyone in one city).

## Email the fans
1. `fans_create_broadcast` drafts and returns the number of recipients. It does not send.
2. Show subject, text, audience and count.
3. `fans_send_broadcast` only after an explicit yes to that exact text and audience. Then report with `fans_list_broadcasts`.

## Privacy
- Only contact people who gave consent on a page. Never import or invent contacts.
- `fans_delete_fan` is permanent: use it when a fan asks to be removed, after confirming who.
- Do not paste fan emails or phones into other tools.
