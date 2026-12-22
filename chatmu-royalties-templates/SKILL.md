---
name: chatmu-royalties-templates
description: >
  Use to set up or fix how a distributor's file is read (the ingestion template
  or adapter) in Chatmu Royalties: test it on a sample, approve a new version,
  name or archive templates. Trigger phrases: "nueva distribuidora", "el formato
  cambió", "no lee el archivo", "plantilla de ingesta", "ingestion template".
compatibility: claude.ai
category: royalties
subcategory: import
shortDesc: >-
  Create, test and version ingestion templates for each source
---

# Chatmu Royalties — Plantillas de ingesta
**Required MCP:** `chatmu-royalties`. Spec format: `royalties_get_import_adapter` on an existing one.

## Is there already one?
`royalties_detect_source` with the uploaded file. `matches` = recognised; `changed` = looks like that source but the columns moved (needs a new version). No match → new template. Browse with `royalties_list_adapter_library` (source, version, status, files that used it, last use) and `royalties_get_adapter_detail` (full spec, recent files, other versions).

## Write and test (nothing is saved while testing)
1. `royalties_inspect_sales_file`: type, delimiter, sheets, first rows. Do not guess columns.
2. Draft the spec (period, currency, fields, control total cell).
3. `royalties_test_adapter` with `spec` or `adapterId`, and `fileId` or pasted `sampleText`: lines read, first 20 errors, control totals, reconciliation and header fingerprint. Iterate until `ok:true` (no errors and the total matches the control cell).
4. `royalties_propose_import_adapter` (with `fileId` the preview already runs it dry). **Approve only if the test is clean**; otherwise save as draft (`approve:false`).
5. `royalties_propose_adapter_meta` gives it a name and description; `royalties_propose_archive_items` with `entity: adapter` retires old ones (archived templates stop being detected).

## Rules
- A format change is a **new version**, never an edit of the old one: old files keep their reading.
- If the control total does not reconcile, stop and show the difference; never raise the tolerance to make it pass.
- Then continue with `chatmu-royalties-import`.
