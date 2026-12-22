---
name: chatmu-royalties-unmapped
description: >
  Use to clear the unmapped sales lines (tracks or releases the sales do not
  recognise) in Chatmu Royalties across all files: accept suggestions, create new
  catalog items, ignore noise. Trigger phrases: "líneas sin mapear", "pendientes
  de mapeo", "crea los que faltan", "ignora estos", "unmapped lines".
compatibility: claude.ai
category: royalties
subcategory: import
shortDesc: >-
  Resolve unmapped groups in bulk: map, create or ignore, with decisions remembered
---

# Chatmu Royalties — Pendientes de mapeo
**Required MCP:** `chatmu-royalties` (or the screen: `royalties_open_unmapped`).

## Read
`royalties_list_unmapped_groups`: groups by key and currency across **all** files (`isrc:…`, `upc:…` or `ta:title|artist`), with lines, net, files, sources. Filters: `kind` track|release (UPC keys are releases), `state` pending|ignored, `fileId`, `sourceName`, `q`; `sort` net (default), lines, title, artist; `withSuggestions:true` adds up to 3 catalog candidates with score. Biggest net first: clear those first.

## Decide per group (ask the user only about the ambiguous ones)
| Situation | Tool |
|---|---|
| Candidate score ≥ 0.9 (same ISRC/UPC, same title and artist) | `royalties_propose_unmapped_resolve` with the decisions in one batch (≤ 500) |
| Real item that does not exist in the catalog yet | `royalties_propose_unmapped_create` (≤ 200, all or nothing: creates the track/release, or links an existing one by ISRC/UPC, and maps all its lines in every file) |
| Noise: test lines, not ours, zero value | `royalties_propose_unmapped_ignore` (≤ 500; reversible with `ignored:false`); ignored keys stay ignored when a file is parsed again and do not block the period |
| One special case | `royalties_propose_mapping_decision` |

A decision is by **key**, so it also fixes the same key in other currencies and files, and is remembered for future imports. Posted lines are never touched; if a posted line was wrong, that is a reversal (`chatmu-royalties-import`).

## Verify
Read the list again: pending count and net before → after, per currency. Report what is still ignored and why.

## Never
Create a catalog item from a dirty title without showing the user the name (`title`/`artist` can be corrected in the create call), or ignore something with real net value without an explicit yes.
