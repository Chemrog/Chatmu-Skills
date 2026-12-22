---
name: chatmu-royalties-catalog
description: >
  Use to create or fix payees (parties), tax profiles, companies, tracks and
  releases in Chatmu Royalties, import a catalog CSV, or find duplicates. Trigger
  phrases: "da de alta al artista", "nuevo track", "carga el catálogo", "hay
  duplicados", "add this release".
compatibility: claude.ai
category: royalties
subcategory: catalog
shortDesc: >-
  Create payees, tracks and releases without duplicates; import a catalog
---

# Chatmu Royalties — Catálogo y beneficiarios
**Required MCP:** `chatmu-royalties`. Rules in `chatmu-royalties-guide`.

## Search before creating (always)
`royalties_list_parties` (`q`), `royalties_list_tracks` (`q`), `royalties_list_releases` (`q`; ISRC and UPC are searchable), `royalties_find_catalog_duplicates`. Created-by-mistake items are only **archived**, so a duplicate costs time later.

## Payee
1. `royalties_propose_party_upsert`: `kind` person|company, `name`, `country` (ISO-2), optional `altName`, `supplierCode`, `categories`, `notes`. Without country the payee is flagged incomplete and is skipped in the payout file.
2. `royalties_propose_party_tax_profile`: tax id and withholding rate. The tax id is sensitive: never repeat it in chat or logs; the tool returns it masked.
3. A company that issues invoices or owns a label: `royalties_propose_company_upsert`.

## Tracks and releases
- Tracks first, then the release that groups them: `royalties_propose_track_upsert` (title, artist, ISRC unique per tenant), then `royalties_propose_release_upsert` with `trackIds` in order (UPC when known).
- Many at once: `royalties_propose_catalog_import` (CSV). The preview reports created, duplicated and invalid rows; apply only after the user reviews them.
- Link them to a contract's rights afterwards (`chatmu-royalties-contracts`).

## Clean-up
Wrong or duplicated item → `royalties_propose_archive_items` (`entity` party|company|release|track, up to 200, reversible with `archived:false`). It hides, it does not change calculations already made.

## Verify
Re-read what you created (`get_party`, `get_track`, `get_release`) and report: created / already existed / pending (missing country, missing tax profile).
