---
name: chatmu-royalties-contracts
description: >
  Use to create or edit a royalties contract in Chatmu Royalties: payees and
  shares, sales terms, cost terms, rights over the catalog, dates, minimum
  payout, flags and attached documents. Trigger phrases: "crea el contrato",
  "cambia el porcentaje", "aplica el contrato a todo el catálogo", "fin de
  cobro", "adjunta el contrato firmado".
compatibility: claude.ai
category: royalties
subcategory: contracts
shortDesc: >-
  Build a complete contract and understand what each field does to the money
---

# Chatmu Royalties — Contratos
**Required MCP:** `chatmu-royalties`. Rules in `chatmu-royalties-guide`.

## Before
`royalties_list_contracts` with `q` (name, external id or project id) to avoid duplicates. Ask for anything not given (shares, rates, currency); never assume a "usual" value for an artist.

## Build in this order
1. **Header:** `royalties_propose_contract_create` — `name`, `currency` (ISO, cannot be chosen lightly: statements use it), `kind` (artist|producer|license|distribution|publishing|summary), `periodType` (monthly|quarterly|half_yearly|annual), optional `companyId`.
2. **Payees and terms:** `royalties_propose_contract_terms` replaces payees (`shareBp` sum **10 000 = 100 %**), sales terms (rate in basis points over net receipts or gross; filters by territory, source, channel, configuration, product type) and cost terms (recoup rate). Send only what you change.
3. **Rights:** `royalties_propose_contract_rights` replaces the rights list (track or release, sales % and costs %, validity). To **add** rights to many items without touching existing ones use `royalties_propose_contract_apply_rights` (`all`, `artistName`, `releaseIds`, `trackIds`, percentages, validity). It is idempotent and reports what it skipped.
4. **Other data:** `royalties_propose_contract_update` accepts `externalId`, `projectId`, `startDate`, `endDate`, `retentionEndDate`, `collectionEndDate`, `minPayoutMinor`, `withholdingMode`, `categories`, `notes`, `paymentConditions` and the flags `selfBilling`, `commissionInvoice`, `autoPayment`. The preview shows only the differences.
5. **Documents:** `royalties_attach_contract_file` (up to 10 MB; same content twice → `conflict`), list with `royalties_list_contract_files`, remove with `royalties_propose_contract_file_remove`.
6. Read it back with `royalties_get_contract`: status must be `complete`; each `issues` item says what is missing.

## What the dates and flags really do (decision D-014)
- **collectionEndDate:** sales in months after that date earn **no royalty**; the statement warns how many lines were left out.
- **retentionEndDate:** until that date the balance is owed but **not included in the payout file**; it does not change the calculation.
- `selfBilling`, `commissionInvoice`, `autoPayment` only record how the contract works. They never pay anything: payments always need approval.
- Changing a term that already produced published statements makes the next calculation a restatement with a visible difference. Tell the user before proposing it.

## Never
Edit a published statement's numbers, pick percentages "from experience", or archive a contract to stop calculations (archive hides; set it inactive with `royalties_propose_contract_archive` and say what it means).
