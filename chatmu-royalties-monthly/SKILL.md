---
name: chatmu-royalties-monthly
description: >
  Use for the whole monthly routine of a label in Chatmu Royalties, in the right
  order: catalog, payees, contracts, sales, costs, then the period. Trigger
  phrases: "cierre mensual", "actualiza las regalías del mes", "qué falta para
  cerrar", "monthly royalties routine".
compatibility: claude.ai
category: royalties
subcategory: routine
shortDesc: >-
  The ordered monthly routine and the checklist of what is missing
---

# Chatmu Royalties — Rutina mensual
**Required MCP:** `chatmu-royalties`. Load `chatmu-royalties-guide` first. This skill only orders the others; each step keeps its own propose → show → apply.

## Why the order
A sale that arrives before its track is **unmapped**; a track without contract rights **earns nothing**; a cost without contract **cannot be recouped**. So catalog first, money last.

## Steps (each with the user's yes)
1. **Where are we.** `royalties_get_overview`, `royalties_list_periods`. Start a short checklist: *done / missing / blocked* per step. Report it at the end.
2. **New releases → catalog** (`chatmu-royalties-catalog`): parties and tax profiles, then tracks, then releases.
3. **Contracts** (`chatmu-royalties-contracts`): new artist or catalog → contract with payees, terms, rights. Use "apply rights to catalog" for whole catalogs.
4. **Sales files** (`chatmu-royalties-import`): one file per source and month. Then `chatmu-royalties-unmapped` until nothing important is pending.
5. **Costs, once, at month end** (`chatmu-royalties-costs`).
6. **FX rates** if there are several currencies: `royalties_list_fx_rates`; add what is missing with `royalties_propose_fx_rate_set`.
7. **Readiness and calculation** (`chatmu-royalties-close-month`). Publishing and closing only at period end (`chatmu-royalties-close-period`), normally every quarter or half year per contract settings.
8. **Report.** A table: file, source, net per currency, unmapped before → after, costs loaded, blockers. Numbers only as the tools returned them.

## Checklist before a period end
- Every month of the period has its files posted (`royalties_list_sales_files` status `posted`).
- No unmapped groups, or each remaining one is **ignored with a reason** (`royalties_list_unmapped_groups` with `state: ignored`).
- Last month's costs are in; no contract is `incomplete` (`royalties_list_contracts` `status: incomplete`, read its `issues`).
- Retention and collection end dates reviewed (they change payouts and earnings).

## Never
Skip a step silently, publish or close from here, or tell the user "all good" without the readiness result.
