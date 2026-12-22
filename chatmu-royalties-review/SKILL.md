---
name: chatmu-royalties-review
description: >
  Use for read-only questions and audits in Chatmu Royalties: what sold, where,
  why a balance is what it is, what changed, who has what pending. Trigger
  phrases: "cuánto se vendió", "por qué este saldo", "qué cambió", "muéstrame las
  líneas de", "top tracks", "audit".
compatibility: claude.ai
category: royalties
subcategory: review
shortDesc: >-
  Answer questions with tool numbers only, never changing anything
---

# Chatmu Royalties — Revisión y preguntas (solo lectura)
**Required MCP:** `chatmu-royalties`. Everything here is read-only; if the user wants a change, switch to the matching skill.

## Pick the right tool
| Question | Tool |
|---|---|
| How is the whole operation? | `royalties_get_overview` |
| Sales by month, source, territory, channel or track | `royalties_report_sales`, `royalties_report_top` |
| Specific lines (a track, a territory, a month, a status) | `royalties_search_sales_lines` (filters, totals **of the whole filter** per currency on the first page) and `royalties_sales_line_facets` for valid filter values |
| Is a file read and reconciled? | `royalties_get_sales_file` (stats, control total, reconcile) |
| What is open in the period? | `royalties_period_readiness`, `royalties_report_open_period` |
| Why is this balance X? | `royalties_explain_balance` (line by line) and `royalties_get_statement` |
| Who is owed what | `royalties_list_balances`, `royalties_get_contract_balance`, `royalties_list_payments` |
| What changed and who did it | `royalties_list_audit`, `royalties_list_proposals` |
| Report packs | `royalties_list_deliverables`, `royalties_get_deliverable` |

## How to answer
- One sentence with the answer, then a small table. Numbers, currencies and dates exactly as returned; never mix currencies in one total.
- Say the scope: which period, files, filters. If the result was truncated (`nextCursor`), say so or page on.
- If data is missing (no posted sales, no statement), say that instead of estimating.
- Offer the screen (`open_*`) when the user wants to explore.
