---
name: chatmu-royalty-curve-cierre
description: >
  Acompaña el cierre de un periodo de regalías en Curve: lista de revisión, ventas y
  costos que faltan por incluir, cálculo y revisión de saldos antes de publicar.
  Trigger phrases: "cierra el periodo en Curve", "calcula las regalías", "corre el
  semestre", "close the royalty period in Curve", "run statements".
compatibility: claude.ai
category: business
subcategory: royalties
shortDesc: >-
  Revisa, calcula y comprueba un periodo de Curve antes de publicarlo
tags: [royalties, regalias, curve, cierre, statements]
version: "1.0"
---

# Curve — Cierre de periodo
**Conector:** Curve Royalty Systems (con las llaves de API de tu propia cuenta). Las reglas generales están en `chatmu-royalty-curve`.

Calcular genera estados de cuenta reales. Hazlo con la persona responsable y con un sí explícito en cada paso que escribe.

## 1. ¿Está listo?
- `curve_list_periods`: ubica el periodo, su rango de fechas y su estado.
- `curve_period_unincluded_sales_files` y `curve_period_unincluded_costs`: lo que falta por incluir.
- `curve_list_unmapped_tracks`: ventas sin reconocer.
- `curve_period_qa_report`: revisión de Curve.
- Contratos nuevos sin porcentaje o sin payee.

Entrega una lista de bloqueos y de avisos. No sigas con bloqueos abiertos salvo que la persona los acepte.

## 2. Preparar
- Si el periodo no existe, `curve_create_period`: `name`, `year`, `accountingPeriod`, `accountingPeriodType`, `startDate`, `endDate`. Copia la forma de un periodo anterior y confirma las fechas.
- `curve_update_period_include_sales_files` y `curve_update_period_include_costs` con los IDs que la persona aprobó.

## 3. Calcular
`curve_update_period_calculate`, solo después de un sí para ese periodo en concreto.

## 4. Revisar antes de publicar
- `curve_payee_balance` de los artistas con más movimiento.
- Compara con el periodo anterior: saldos negativos, cambios grandes, contratos en cero que antes tenían ventas.
- Explica cada sorpresa con sus transacciones (`curve_contract_transactions`), sin inventar causas.

Publicar y enviar los estados de cuenta se hace en la web de Curve y lo decide la persona. No recalcules un periodo ya enviado sin avisar que cambia cifras comunicadas.
