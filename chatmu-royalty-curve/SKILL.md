---
name: chatmu-royalty-curve
description: >
  Guía base para trabajar con Curve Royalty Systems desde el conector: qué
  herramienta usar para cada pregunta, qué no permite la API y cómo escribir sin
  duplicar ni dañar datos. Úsala siempre que el usuario mencione Curve o pida ver,
  cargar, editar o archivar contratos, payees, tracks, ventas, costos o periodos
  ahí. Trigger phrases: "qué tengo en Curve", "conecta Curve", "Curve da
  Forbidden", "check my Curve data", "use Curve".
compatibility: claude.ai
category: business
subcategory: royalties
shortDesc: >-
  Qué se puede hacer en Curve desde el chat y cómo hacerlo sin dañar datos
tags: [royalties, regalias, curve, guia]
version: "1.0"
---

# Curve — Guía base
**Conector:** Curve Royalty Systems. Cada cuenta entra con sus propias llaves (API Key, Secret Key y Application Token), que da Curve con el plan de API.

## Al empezar
1. `curve_auth_check`. Si no autentica, detente: 401 apunta al Application Token y 403 al par API Key / Secret Key. No reintentes con las mismas llaves; pide que las revise en Marketplace → Conectores → Curve.
2. No des por hecho cómo trabaja la empresa. Antes de cargar algo pregunta solo lo que falte: moneda base, periodicidad (mensual, trimestral, semestral), porcentaje habitual del artista y de dónde salen sus datos (Excel, Google Sheets, Notion, otro sistema o te los dicta).
3. Si ya hay datos en Curve, lee uno o dos registros reales del mismo tipo y copia su forma: nombres, moneda, términos y tipos de costo.

## Qué herramienta usar
| Necesito | Herramienta | Ojo |
|---|---|---|
| Contratos | `curve_list_contracts`, `curve_get_contract` | Viene por páginas: recórrelas todas antes de decir que no existe |
| Detalle de un contrato | `curve_contract_tracks`, `_releases`, `_works`, `_costs`, `_transactions` | |
| Payees | `curve_list_payees`, `curve_get_payee`, `curve_payee_balance` | Busca con `text` |
| Catálogo | `curve_list_tracks`, `curve_list_releases`, `curve_release_tracks` | Busca por ISRC o título con `text` |
| Ventas | `curve_list_sales_files`, `curve_get_sales_file`, `curve_list_unmapped_tracks` | |
| Costos de un contrato | `curve_contract_costs` | `curve_list_costs` sin contrato devuelve todos e ignora los demás filtros |
| ¿Ya existe esta factura? | `curve_find_costs_by_invoice` | |
| Quién cambió un costo | `curve_cost_history` | |
| Periodos | `curve_list_periods`, `curve_get_period` | |
| Reportes y cifras | `curve_fixed_reports`, `curve_fixed_report`, `curve_run_analytics` | |

`curve_list_clients` suele responder **Forbidden** aunque las llaves estén bien: es un permiso de Curve, no un fallo de la conexión. Sigue con las demás.

## Reglas al escribir
- Muestra qué vas a crear o cambiar (tabla corta) y espera el sí del usuario para ese lote.
- Si la respuesta dice `dry_run`, **no se guardó nada en Curve**: fue una simulación. Dilo así; nunca digas que quedó creado.
- Busca antes de crear. **Payees y tracks no se pueden borrar por API**: un duplicado se queda.
- Editar un contrato: Curve puede vaciar moneda y periodicidad si no se mandan. Revisa `unexpectedChanges` en la respuesta y avisa si trae algo.
- Un costo que sobra se archiva (`curve_archive_costs`), no se borra.
- Borrar pide confirmación con el ID exacto. Si responde `not_deleted`, no se borró: lee el motivo.
- No toques la configuración del cliente (`curve_update_client`).
- Después de escribir, vuelve a leer el registro y reporta ID y cambio.

## Límites
- La API tiene un tope diario de llamadas según el plan. Lee las listas una vez y trabaja sobre ellas.
- Nunca pidas ni repitas las llaves en el chat.
- No sumes importes de monedas distintas ni des cifras que las herramientas no devolvieron.

## Skills relacionadas
Rutina completa: `chatmu-royalty-curve-rutina`. Por paso: `-contratos`, `-catalogo`, `-ventas`, `-costos`, `-cierre`. Solo consultar: `-consultas`. En la web: `-navegador`.
