---
name: chatmu-royalties-close-month
description: >
  Use when the user wants to prepare and calculate a monthly royalties period
  in Chatmu Royalties: check readiness, include files and costs, run the
  calculation and review the result before publishing. Trigger phrases: "cierra
  el mes", "calcula el periodo", "prepara las regalías de noviembre", "run the
  royalties for this month", "está listo el periodo?".
compatibility: claude.ai
category: royalties
subcategory: period
shortDesc: >-
  Prepare, calculate and review a royalties period (no publishing)
---

# Chatmu Royalties — Preparar y calcular el mes
**Required MCP:** `chatmu-royalties`
**Golden rule:** the engine calculates; you read and explain. Never do arithmetic on money.

## Flow
1. **Where are we?** `royalties_get_overview` and `royalties_list_periods`. If there is no open period for the month, `royalties_propose_period_create`.
2. **Readiness.** `royalties_period_readiness` lists blockers: unmapped lines, missing FX rates, contracts without terms, parties without tax profile. Fix each blocker with the matching skill/tool (`chatmu-royalties-import` for lines, `royalties_propose_fx_rate_set` for rates). Do not continue with blockers open unless the user explicitly accepts the warning.
3. **Include.** `royalties_propose_period_include` with the sales files and costs of the month. Confirm the list with the user first.
4. **Calculate.** `royalties_propose_period_calculate`, apply after approval. The result carries per-contract balances and totals per currency.
5. **Review.** `royalties_report_open_period`, `royalties_list_balances`, and for any surprise `royalties_explain_balance` (explains a balance line by line from stored data). Flag: negative balances, large changes vs. the previous period, contracts at zero.
6. **Hand off.** Offer `chatmu-royalties-close-period` to publish and close. Calculating is reversible (recalculate); publishing is not silent: say so.

## Never
- Publish or close from this skill.
- Say a number the tools did not return. If asked "why is X this amount", use `royalties_explain_balance`.
