---
name: chatmu-royalty-curve-catalogo
description: >
  Da de alta tracks y releases en Curve (desde Spotify, en lote o uno por uno), los
  liga a su contrato y encuentra duplicados o fichas incompletas. Úsala antes de
  subir ventas. Trigger phrases: "sube el catálogo a Curve", "importa de Spotify a
  Curve", "agrega este track", "liga el track al contrato", "add releases to
  Curve", "missing ISRC in Curve".
compatibility: claude.ai
category: business
subcategory: royalties
shortDesc: >-
  Sube tracks y releases a Curve y los liga a su contrato
tags: [royalties, regalias, curve, catalogo, isrc, spotify]
version: "1.0"
---

# Curve — Catálogo
**Conector:** Curve Royalty Systems (con las llaves de API de tu propia cuenta). Las reglas generales están en `chatmu-royalty-curve`.

## 1. Buscar primero
`curve_list_tracks` y `curve_list_releases` con `text` = ISRC, y luego título. Si ya existe, solo revisa sus derechos. Un track creado de más **no se puede borrar por API**.

## 2. Crear: tracks y después releases
| Caso | Cómo |
|---|---|
| Ya salió en Spotify | `curve_spotify_search` (artista + título; `type` track o album) → confirma artista, fecha e ISRC con el usuario → `curve_import_spotify` con los elegidos |
| Son muchos o aún no salen | Pide su lista y usa `curve_create_tracks` / `curve_create_releases` |
| Uno suelto | `curve_create_track` / `curve_create_release` |

- Track: `title`, `artist`, `isrc`. Sin ISRC, Curve lo marca inválido.
- Release: `title`, `artist`, `barcode` (UPC) y `catNo` (número de catálogo interno).
- Número de catálogo: sigue el patrón que ya usa la cuenta. Mira los últimos del mismo sello, propón el siguiente y pide confirmación. No reutilices uno.
- Si Spotify trae canciones que no están en la lista del usuario, avísale: puede ser un faltante.

## 3. Derechos: a qué contrato va cada track
`curve_update_track` / `curve_update_release` con las dos listas:
```json
{ "salesReturnsRights": [{ "contractId": "<contrato>", "percentage": 100 }],
  "costsRights": [{ "contractId": "<contrato>", "percentage": 100 }] }
```
Con productor o colaboradores, la suma y quién carga los costos salen del split sheet o del contrato: pregúntalo. También se pueden mandar al crear.

## 4. Verificar
`curve_contract_tracks` y `curve_contract_releases`. Reporta: creados, ya existían, sin ISRC, sin contrato.
