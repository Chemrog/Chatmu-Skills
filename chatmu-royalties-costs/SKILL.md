---
name: chatmu-royalties-costs
description: >
  Use to load or fix costs (marketing, videos, advances recoverable from
  royalties) in Chatmu Royalties without duplicates, one by one or in bulk.
  Trigger phrases: "carga estos gastos", "registra un costo", "factura
  repetida", "costos del mes", "load these expenses".
compatibility: claude.ai
category: royalties
subcategory: costs
shortDesc: >-
  Load costs safely: validate, dedupe, assign to a contract, then post once
---

# Chatmu Royalties — Costos
**Required MCP:** `chatmu-royalties`. Amounts are positive integers in minor units plus an ISO currency; a refund is an adjustment, not a negative cost.

## Rules learned in real operations
- **A cost with no artist or contract is not loaded.** Ask which contract it belongs to (by track or release named in the description, else ask who manages that artist).
- **Advances and royalty payments are not costs.** Payments go through `royalties_propose_payment_register`.
- **The invoice number is a weak key** (many internal expenses lack one, and one invoice can be split across artists). Before loading, `royalties_find_costs_by_invoice` and `royalties_list_costs` (`q`, `vendor`, `from`, `to`) to compare name, amount and date.
- Load **once per month**, at month end, in one batch.

## One cost
`royalties_propose_cost_create`: `name`, `costType`, `amountMinor`, `currency`, `date`, `scope` contract|release|track with `contractIds`/`releaseIds`/`trackIds`, `recoupable`, optional `vendor`, `invoiceNo`, `territory`, `targetPeriodId`.

## Many
1. Validate in read-only first: every contract, track and release exists and is unique; cost type exists (`royalties_get_settings` dimensions; add one with `royalties_propose_dimension_upsert`); currency, date and territory present; no duplicates against loaded costs.
2. `royalties_propose_costs_bulk` (≤ 5 000 rows). The preview lists exceptions (repeated invoices, missing contracts, invalid rows); on apply **only valid rows enter**. Report the excluded ones to the user with the reason.

## Fix
`royalties_propose_cost_update` / `royalties_propose_cost_archive` (restorable). A cost in a closed period cannot be archived: say so.

## Verify
`royalties_list_costs` for the month: count and total per currency as returned by the tool, vs. what the user gave you.

## Never
Load a cost without a contract, treat an advance or a payment as a cost, or force a duplicate invoice. If the user insists on a repeated invoice, show the existing cost first and let them decide.
