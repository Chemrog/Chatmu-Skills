---
name: chatmu-royalty-curve-costos
description: >
  Pasa gastos a costos recuperables en Curve sin duplicar, ligados a su contrato,
  release o track, desde un Excel, una hoja de cálculo, facturas o un gasto dictado.
  Trigger phrases: "sube los gastos a Curve", "registra este costo", "qué costos
  faltan en Curve", "add a cost in Curve", "recoupable expenses".
compatibility: claude.ai
category: business
subcategory: royalties
shortDesc: >-
  Carga gastos en Curve sin duplicar y ligados a su contrato
tags: [royalties, regalias, curve, costos, gastos, recoupment]
version: "1.0"
---

# Curve — Costos
**Conector:** Curve Royalty Systems (con las llaves de API de tu propia cuenta). Las reglas generales están en `chatmu-royalty-curve`.

## 1. Pide los gastos
Acepta cualquier formato: archivo, hoja compartida, fotos de facturas o texto. Necesitas fecha, importe, moneda, concepto, artista o proyecto y, si hay, número de factura.

La primera vez, entiende su formato con el usuario y acuerden estas reglas:
- Qué columna es cada dato y cómo viene escrita la fecha (día/mes o mes/día).
- Qué filas **no** son costos recuperables. Suelen quedar fuera los ingresos, los pagos de regalías y los gastos generales de la empresa. Los adelantos se tratan aparte: pregunta cómo los registran.
- A qué tipo de costo de Curve corresponde cada categoría. Mira los tipos que ya usa la cuenta.
- Qué gastos se recuperan al 100 % y cuáles en parte. Eso lo define el contrato.

## 2. Evita duplicados
- Con número de factura único: `curve_find_costs_by_invoice`.
- Si no hay factura, o en ese campo ponen otra cosa: compara fecha + importe + concepto contra los costos que ya están. Lee la lista una sola vez.
- Para gastos sin factura, propón una clave propia y repetible, por ejemplo `GASTO-AAAAMMDD-importe-n`.
- Dos gastos iguales el mismo día pueden ser reales: pregunta.

## 3. A qué se liga
En este orden: el track o release si el gasto es de una canción; si no, el contrato del artista. Lo que no encuentres va a excepciones, no a un contrato parecido.

## 4. Cargar
1. Enseña total por moneda, conteo por tipo y lista de excepciones. Espera el sí.
2. `curve_create_cost`: `contractIds`, `invoiceNo`, `name`, `type`, `amount`, `date` (AAAA-MM-DD); opcionales `description`, `releaseIds`, `trackIds`, `targetPeriod`, `territory`, `currency`.
3. Prueba con uno, reléelo y sigue con el resto.
4. Corrige con `curve_update_cost`; quita con `curve_archive_costs`.

## 5. Entrega
Creados, ya existían, excepciones con su motivo. Que un costo recién creado cambie solo de "Unreported" a "Complete" es normal.
