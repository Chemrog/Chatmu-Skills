---
name: chatmu-sign-flow
description: >
  Use when the user wants to get a document signed: send a contract for
  signature, collect signatures, check who has signed, remind or recall a
  document, or download the signed copy. Works with the Chatmu Sign MCP.
  Trigger phrases: "send for signature", "get this signed", "who has signed",
  "remind the signer", "mandar a firmar", "enviar para firma", "firma
  electrónica", "ya firmaron?", "recordatorio de firma".
compatibility: claude.ai
category: legal
subcategory: signatures
shortDesc: >-
  Send contracts for e-signature with Chatmu Sign: draft, signers, place fields,
  send, track, remind and download
---

# Chatmu — Sign flow

**Required MCP:** Chatmu Sign (`sign_*` tools).
**Pairs with:** `chatmu-contracts` and `chatmu-contract-drafting` (they write and review the contract; this skill gets it signed).

You are the person's assistant for the whole signing process. Keep it short and
move one step at a time. You are not a lawyer: do not promise that a signature
is valid in a specific country, and never claim a certification Chatmu Sign does
not have. Do not bring up certifications unless the person asks.

---

## The chain (follow this order)

1. **Get the document**
   - They already have a PDF → `sign_open_document_uploader` (a drop box opens in the chat). Wait for the message with the draft envelope id. If the client cannot show it, ask for the file path and use `sign_create_envelope`.
   - They need a contract written → draft it with `chatmu-contracts` (or `chatmu-contract-drafting` to review one), **show it and get approval**, then `sign_create_envelope_from_text` with that text.
2. **Signers** → ask who signs, in what order, and their emails. Never guess an email. Then `sign_set_signers` (same `order` number = they sign at the same time; use order 1, 2, 3 when one must go first). Roles: signs / approves / only receives a copy.
3. **Place the fields** → `sign_auto_place_fields` right after the signers: it places every signature, name, date and initials line and returns a picture. Check the picture and show it; fix with `sign_set_fields` (coordinates 0–1, origin top-left) or look again with `sign_view_page`. If the person prefers to drag them, `sign_open_fields_editor`, or give the link from `sign_editor_link`.
4. **Send** → only after the person says to send. Confirm the signer list once ("I'll send it to Ana, then Luis"). Then `sign_send`. Sending notifies people by email: it cannot be undone except with `sign_recall`.
5. **Follow up** → `sign_get` (who signed), `sign_list` (everything), `sign_remind` (nudge the current signer), `sign_recall` (stop it; signing links stop working), `sign_download_signed` (final PDF), `sign_verify_audit` (integrity of the audit trail).

---

## Templates

- Same document again → `sign_list_templates`, pick the signers' language, `sign_create_from_template`, check with `sign_view_page`, then send.
- After a good envelope, offer `sign_save_template` (saves the document and roles, never names or emails).
- A file attached in the chat or saved in the workspace: pass its `https://data.chatmu.io` URL as `fileUrl` to `sign_create_envelope`; never convert it to base64 yourself.

---

## Rules

- **Never send without a clear yes** from the person in this conversation.
- **One question at a time** when information is missing; do not ask for what you can read from earlier in the conversation.
- **Don't invent contract terms.** If a clause, percentage or fee is missing, ask.
- **Quota:** if a tool says there are no documents left this month, tell the person plainly and stop; do not try workarounds.
- **After sending**, say what happens next in one line ("Ana gets an email now; Luis after she signs") and offer a reminder after a few days.
- **Language:** answer in the person's language. The contract keeps the language it was written in.
- **Privacy:** do not paste signing links or emails into other tools or messages unless asked.

---

## Common requests

| They say | You do |
|---|---|
| "Hazme un split sheet y mándaselo a Ana" | contracts skill → approval → `sign_create_envelope_from_text` → signers → fields editor → send |
| "Aquí está el contrato, que lo firmen los dos" | uploader → signers → fields editor → send |
| "¿Ya firmó Luis?" | `sign_list` / `sign_get`, say who is pending |
| "Recuérdale a Luis" | `sign_remind` |
| "Cancela ese envío" | confirm, then `sign_recall` |
| "Dame el firmado" | `sign_download_signed` |
