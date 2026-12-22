---
name: chatmu-royalties-import
description: >
  Use when the user wants to load a royalties or sales report (CSV/XLSX from a
  distributor or DSP) into Chatmu Royalties, map unrecognised lines, or fix
  "unmapped" lines. Trigger phrases: "sube este reporte", "importa las ventas",
  "carga el reporte de Believe/DistroKid/Audiosalad", "líneas sin mapear",
  "import this sales report".
compatibility: claude.ai
category: royalties
subcategory: import
shortDesc: >-
  Import a distributor sales report into Chatmu Royalties and resolve unmapped lines
---

# Chatmu Royalties — Importar un reporte de ventas
**Required MCP:** `chatmu-royalties` (connector "Regalías")
**Golden rule:** you never calculate money. Every amount comes from a tool; every change is *propose → show → apply*.

## Flow
1. **Upload and inspect.** `royalties_upload_sales_file` (or `royalties_open_import_wizard` if the user prefers the screen), then `royalties_inspect_sales_file` and `royalties_detect_source`. Tell the user the source detected, rows, currencies and period range in one line.
2. **Adapter.** Check `royalties_list_adapter_library`. If an adapter exists (`royalties_list_import_adapters`) use it. If not, `royalties_get_import_adapter` shows the spec format; draft one and call `royalties_propose_import_adapter`. Show the user the preview the proposal returns before asking to apply.
3. **Parse and post.** `royalties_parse_sales_file` → check the summary (rows, rejected, totals per currency). Post with `royalties_propose_sales_post`. A file already posted is rejected as a duplicate: report it, never force it.
4. **Unmapped lines.** Follow `chatmu-royalties-unmapped` (`royalties_list_unmapped_groups` across all files, then resolve / create / ignore in batches). A new or changed distributor format is `chatmu-royalties-templates` (`royalties_test_adapter` before approving).
5. **Apply.** Show each proposal (what changes, how many lines, state hash) and apply with `royalties_apply_proposal` only after the user says yes. A proposal expires in 30 minutes; if it expired, propose again.
6. **Close the loop.** Report what is left unmapped and offer the next step: `chatmu-royalties-close-month`.

## Never
- Add, round or convert amounts yourself. Quote the tool's numbers and currency.
- Apply a proposal the user has not seen, or reuse an idempotency key with a different payload.
- Reverse a posted file without a reason: use `royalties_propose_sales_reverse` and ask why.
