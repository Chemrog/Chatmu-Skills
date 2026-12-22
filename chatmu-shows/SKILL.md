---
name: chatmu-shows
description: >
  Use when the user wants to run shows or a tour with Chatmu Shows (Chatmu Live, live_* tools): routing, holds and offers, day sheets, schedules, travel, hotels, crew, advance with the venue, guest list and settlement. Trigger phrases: "mi gira", "crea una gira", "day sheet", "hoja del día", "hold", "oferta de show", "avance con el venue", "guest list", "lista de invitados", "liquidación", "settlement", "tour routing".
compatibility: claude.ai
category: business
subcategory: live
shortDesc: "Run shows and tours in Chatmu Shows: booking, day sheets, advance, guest list and settlement"
version: "1.0"
tags: ["shows","tour","live","day-sheet","settlement"]
---

# Chatmu — Shows and tours

**Required connector:** Chatmu Shows / Chatmu Live (`live_*` tools). If the tools are not available, tell the person to add it from Marketplace › Connectors and stop.
**Pairs with:** `chatmu-tour-routing` (choose cities), `chatmu-show-viability` (ticket forecast), `chatmu-sign-flow` (sign the contract).

## Start
1. `live_list_tours`. Reuse the right tour; do not create a duplicate. For one tour: `live_get_tour`.
2. New tour → you need artist, name and dates. Find the artist's Chatmu UUID with Chatmu Analytics (search by name or saved artists). Never invent a UUID. Then `live_create_tour`.
3. Several dates at once → `live_import_routing`. One date → `live_set_day` (day type show, travel, off, press, rehearsal, load_in).

## Booking
- `live_set_show`: status hold / offer / confirmed / cancelled, hold position, deal (guarantee, flat, door %, versus), price, capacity, promoter, contract reference, deposit.
- `live_list_shows` for the pipeline. Never mark a show confirmed unless the person says so.

## Before the show
- Schedule: `live_add_event`, `live_update_event`, `live_shift_schedule` ("push everything 30 minutes"), `live_copy_schedule`. Times are 24h, local to that city.
- Travel and stay: `live_add_flight`, `live_add_transfer`, `live_add_lodging`.
- People: `live_add_personnel`, `live_create_party` (A Party / B Party), `live_add_contact`, `live_add_note`, `live_add_document` (rider, stage plot, contract link).
- Advance: `live_get_advance`, then `live_update_advance` for each answer from the venue (pending, asked, done, n/a).
- Day sheet: `live_get_day_sheet` and show it. `live_share_day_sheet` creates a public link: ask first and say when it expires.

## Show night and after
- Guest list: `live_add_guest_request`, `live_review_guest_request` (only approve when told), `live_get_guest_list`.
- Settlement: ask tickets sold, comps, taxes, fees, expenses and merch, then `live_settle_show`. It only calculates; it moves no money. Show the math.
- Money across the tour: `live_tour_report`.

## Rules
- Confirm before deleting an event (`live_delete_event`) or cancelling a show.
- Missing dates, times or fees: ask. Never make them up.
- Do not send messages to venues or crew yourself unless the person asks and you have a sending tool.
