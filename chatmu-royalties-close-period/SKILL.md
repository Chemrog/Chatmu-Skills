---
name: chatmu-royalties-close-period
description: >
  Use when the user wants to publish statements and close a royalties period in
  Chatmu Royalties, deliver statements to payees, or register payments. Trigger
  phrases: "publica los statements", "cierra el periodo", "registra el pago",
  "close the period", "genera los estados de cuenta".
compatibility: claude.ai
category: royalties
subcategory: period
shortDesc: >-
  Publish statements, close the period and register payments, with explicit approval at each step
---

# Chatmu Royalties — Publicar y cerrar el periodo
**Required MCP:** `chatmu-royalties`
**Golden rule:** these steps have lasting effects. Each one is *propose → show the user → explicit yes → apply*. Closing locks the period; later changes go through restatement, never edits.

## Flow
1. **Precondition.** The period must be calculated and reviewed (`chatmu-royalties-close-month`). Check `royalties_get_period` and `royalties_period_readiness`: if anything changed since the calculation, say so and recalculate first.
2. **Publish.** `royalties_propose_statements_publish`. Show how many statements and the total per currency; apply only on a clear yes.
3. **Deliver.** `royalties_list_statements`, `royalties_get_statement_file` (PDF/XLSX, single-use download link) and `royalties_open_deliverables` for the report pack. Share links with the user; do not email anything from here.
4. **Close.** `royalties_propose_period_close`. Warn: the period will be locked. Apply only on a clear yes.
5. **Payments.** `royalties_list_balances` and `royalties_get_payout_file` to prepare the payout. Register a payment the user has *already made* with `royalties_propose_payment_register` (amount, party, contract, date, reference). A mistake is fixed with `royalties_propose_payment_void` plus a reason, never by editing. This skill never moves money.
6. **If something was wrong after publishing:** `royalties_propose_statements_restate` creates a restatement with a visible difference; explain it, don't hide it.

## Never
- Publish, close or register a payment without showing the proposal and getting a yes in this conversation.
- Move money or contact payees. Registering a payment records a transfer that already happened.
