---
name: chatmu-royalties-guide
description: >
  Read FIRST whenever a task touches Chatmu Royalties (the "Regalías" connector):
  how the tools are organised, how money, filters and proposals work, and which
  skill to load next. Trigger phrases: "regalías", "royalties", "statement",
  "contrato de regalías", "qué puedo hacer con Chatmu Royalties".
compatibility: claude.ai
category: royalties
subcategory: reference
shortDesc: >-
  Map of the Chatmu Royalties tools, rules and traps; load before any other royalties skill
---

# Chatmu Royalties — Guía de uso (leer primero)
**Required MCP:** `chatmu-royalties`. Check it with `royalties_whoami` (tenant and role) and `royalties_ping`. A `viewer` can only read; writes need `editor` or `admin`.

## Three rules that never bend
1. **You never calculate money.** The engine does (integers in minor units + currency). Quote `display`/`minor` + currency exactly as returned. No sums, rounding, FX conversion or "about" in your own words.
2. **Every change is propose → show → apply.** Each `propose_<action>` tool (full name with the `royalties_` prefix) returns `proposalId`, a preview (what changes, only the differences) and `warnings`. Show them in plain words, wait for a clear yes, then `royalties_apply_proposal`. `royalties_reject_proposal` cancels. A proposal expires in 30 minutes; propose again if it did.
3. **Nothing is deleted.** Lists hide archived items (`archived: exclude|include|only`; bulk with `royalties_propose_archive_items`). Mistakes in published data are fixed by restatement or void with a reason, never by editing history.

## Tool families (find the exact tool by the verb; every real name has the `royalties_` prefix, shortened here)
| Need | Read tools | Change tools |
|---|---|---|
| Overview and state | `get_overview`, `get_settings`, `list_audit` | `propose_settings_update`, `propose_dimension_upsert`, `propose_fx_rate_set`, `propose_fx_rates_import` |
| People and catalog | `list_parties`, `get_party`, `list_companies`, `list_tracks`, `get_track`, `list_releases`, `get_release`, `find_catalog_duplicates` | `propose_party_upsert`, `propose_party_tax_profile`, `propose_company_upsert`, `propose_track_upsert`, `propose_release_upsert`, `propose_catalog_import`, `propose_archive_items` |
| Contracts | `list_contracts`, `get_contract`, `list_contract_rights`, `list_contract_files`, `get_contract_file`, `get_contract_balance` | `propose_contract_create/update/terms/rights/apply_rights/archive`, `attach_contract_file`, `propose_contract_file_remove` |
| Sales | `list_sales_files`, `get_sales_file`, `search_sales_lines`, `sales_line_facets`, `list_sources`, `detect_source`, `inspect_sales_file` | `upload_sales_file`, `parse_sales_file`, `propose_sales_post`, `propose_sales_reverse`, `propose_source_create` |
| Unmapped | `list_unmapped_groups`, `list_unmapped_lines`, `suggest_mappings` | `propose_unmapped_resolve/create/ignore`, `propose_mapping_decision` |
| Ingestion templates | `list_adapter_library`, `get_adapter_detail`, `list_import_adapters`, `get_import_adapter`, `test_adapter` | `propose_import_adapter`, `propose_adapter_meta` |
| Costs | `list_costs`, `get_cost`, `find_costs_by_invoice` | `propose_cost_create/update/archive`, `propose_costs_bulk` |
| Periods and statements | `list_periods`, `get_period`, `period_readiness`, `list_statements`, `get_statement`, `get_statement_file`, `explain_balance` | `propose_period_create/include/calculate/close`, `propose_statements_publish/restate` |
| Payments | `list_balances`, `list_payments`, `get_payout_file` | `propose_payment_register`, `propose_payment_void` |
| Reports | `report_sales`, `report_top`, `report_open_period`, `list_deliverables`, `get_deliverable` | — |
| Screens | `open_overview`, `open_import_wizard`, `open_unmapped`, `open_contract_editor`, `open_period_center`, `open_statement`, `open_balances`, `open_deliverables` | — |

## Listing conventions (all lists)
`q` (literal text, no wildcards), `sort` (`field`, `field:desc`, `-field`; the error message lists the valid fields), `archived`, `limit` (≤ 200) and `cursor` (repeat the same `sort` with it). `fields` trims the answer; `locale` (`es`/`en`) sets the language of `display`.

## Traps
- Order matters: **catalog before sales.** A sale that arrives before its track is unmapped; before a contract has rights it earns nothing.
- Dates on a contract are not decoration: see `chatmu-royalties-contracts` (collection end, retention end).
- Posted sales, published statements and closed periods are locked. Say so before proposing.
- A tool error is data: read `error` and `message`, fix the input, don't retry blindly. `conflict` means "already exists"; report it, don't force.
- Never ask for or paste secrets; never send emails or move money from here.

## Which skill next
`chatmu-royalties-monthly` (the whole routine) · `chatmu-royalties-catalog` · `chatmu-royalties-contracts` · `chatmu-royalties-import` · `chatmu-royalties-templates` · `chatmu-royalties-unmapped` · `chatmu-royalties-costs` · `chatmu-royalties-close-month` · `chatmu-royalties-close-period` · `chatmu-royalties-review` (read-only audit).
