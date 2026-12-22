---
name: chatmu-royalty-curve-consultas
description: >
  Responde preguntas sobre los datos de Curve sin cambiar nada: cuánto lleva un
  artista, qué términos tiene un contrato, qué costos se le han cargado, por qué
  cambió su saldo y qué se vendió. Trigger phrases: "cuánto ganó", "saldo del
  artista en Curve", "qué dice el contrato", "por qué bajó su saldo", "artist
  balance in Curve", "explain this statement".
compatibility: claude.ai
category: business
subcategory: royalties
shortDesc: >-
  Pregunta por saldos, contratos, costos y ventas de Curve; solo lectura
tags: [royalties, regalias, curve, consultas, saldos, reportes]
version: "1.0"
---

# Curve — Consultas
**Conector:** Curve Royalty Systems (con las llaves de API de tu propia cuenta). Las reglas generales están en `chatmu-royalty-curve`. Solo lectura: aquí no se crea, edita ni archiva nada.

| Pregunta | Cómo |
|---|---|
| ¿Cuánto lleva X? | `curve_list_payees` → `curve_payee_balance`; di si el periodo está abierto o cerrado |
| ¿Qué términos tiene? | `curve_get_contract`: porcentaje, costos, vigencia, moneda, periodicidad, payees |
| ¿Qué canciones cubre? | `curve_contract_tracks`, `curve_contract_releases` |
| ¿Qué se le ha descontado? | `curve_contract_costs`, agrupado por tipo y moneda |
| ¿Por qué cambió el saldo? | `curve_contract_transactions` del rango: saldo inicial, ventas, costos, pagos, cierre |
| ¿Cuánto generó en un periodo? | `curve_run_analytics` o un reporte de `curve_fixed_reports` |
| ¿Qué falta o está incompleto? | Payees sin contrato, tracks sin ISRC, ventas sin mapear |

## Al responder
- Empieza por la cifra, con moneda y periodo. Distingue bruto, neto y saldo.
- Di de dónde sale cada número. Si algo no aparece, dilo; no estimes.
- Si hay varios contratos o nombres parecidos, enséñalos y pregunta cuál.
- Recorre todas las páginas antes de sumar o de decir que no existe. Una lista vacía puede significar que la cuenta no usa ese módulo.
- Si no cuadra con un estado de cuenta, revisa primero periodo, contrato y si la venta ya se incluyó.
- Son datos confidenciales: no mezcles artistas en un mensaje que se vaya a compartir.
