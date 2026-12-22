---
name: chatmu-royalty-curve-rutina
description: >
  Lleva en orden la actualización periódica de Curve: catálogo nuevo, payees,
  contratos, tracks, releases, ventas y costos, y dice qué falta para el cierre.
  Úsala cuando pidan poner Curve al día o preparar el corte. Trigger phrases:
  "actualiza Curve del mes", "qué falta para el corte", "pon Curve al día",
  "monthly Curve update", "what is missing before we close the period".
compatibility: claude.ai
category: business
subcategory: royalties
shortDesc: >-
  La rutina del mes en Curve, en el orden que evita ventas sin reconocer
tags: [royalties, regalias, curve, rutina, cierre]
version: "1.0"
---

# Curve — Rutina del periodo
**Conector:** Curve Royalty Systems (con las llaves de API de tu propia cuenta). Las reglas generales están en `chatmu-royalty-curve`.

## El orden importa
Si una venta llega antes que su track, Curve no la reconoce y queda como línea inválida o sin mapear.

1. **Lanzamientos del mes.** Pide la lista (archivo, hoja de cálculo, calendario o dictada): título, artista, fecha, sello, ISRC, UPC y número de catálogo si lo usan. Lo que falte se marca pendiente; no inventes códigos.
2. **Payees y contratos nuevos** → `chatmu-royalty-curve-contratos`.
3. **Tracks y luego releases**, ligados a su contrato → `chatmu-royalty-curve-catalogo`.
4. **Ventas** de las distribuidoras → `chatmu-royalty-curve-ventas`.
5. **Costos** del mes → `chatmu-royalty-curve-costos`.
6. **Si toca cierre** → `chatmu-royalty-curve-cierre`.

## Cómo llevarla
- Confirma primero el mes o periodo a corte (normalmente el mes anterior).
- Compara la lista con lo que ya hay en Curve y enseña una sola tabla: ya está / falta / incompleto.
- Avanza paso por paso, con un sí del usuario por lote.
- Si falta el porcentaje de un contrato, no lo supongas: déjalo como pendiente y pregunta quién lo define.

## Entrega
Qué quedó hecho, qué quedó incompleto y por qué, y qué necesita decidir la persona. Separa lo guardado de lo que solo se simuló.
