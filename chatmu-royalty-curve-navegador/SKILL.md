---
name: chatmu-royalty-curve-navegador
description: >
  Se mueve por la web de Curve (app.curveroyaltysystems.com) para lo que el conector
  no hace: subir archivos de ventas, ver o descargar estados de cuenta y revisar
  pantallas. Trigger phrases: "abre Curve", "sube el archivo en Curve", "descarga el
  statement", "open Curve in the browser", "where is this in Curve".
compatibility: claude.ai
category: business
subcategory: royalties
shortDesc: >-
  Usa la web de Curve para subir ventas y ver estados de cuenta
tags: [royalties, regalias, curve, navegador, statements]
version: "1.0"
---

# Curve — En el navegador
Para lo que el conector no cubre. Si el conector puede hacerlo, úsalo primero.

## Entrar
`https://app.curveroyaltysystems.com`. La persona inicia sesión; no pidas ni escribas contraseñas. Si la cuenta tiene varios clientes, confirma en el selector de arriba a la derecha en cuál se trabaja.

## Pantallas por dirección
| Pantalla | Ruta |
|---|---|
| Contratos / payees / empresas | `/contracts`, `/payees`, `/companies` |
| Releases / tracks | `/releases`, `/tracks` |
| Archivos de ventas / sin mapear | `/sales`, `/sales/unmapped` |
| Detalle de ventas línea por línea | `/sales/salesdb` (pesada: usa filtros) |
| Plantillas de ventas | `/templates` |
| Costos | `/costs` |
| Periodos / estados de cuenta | `/periods`, `/statements` |
| Analytics / reportes | `/analytics`, `/reports` |

El detalle abre en `/<sección>/<id>/edit`; los estados de cuenta, en `/statements/<id>`. Muchas fichas tienen pestañas con `?tab=` (`overview`, `terms`, `rights`, `transactions`…).

## Leer una lista
- El buscador filtra por nombre; para lo demás usa **Filters**. **Actions** aparece al marcar filas y puede incluir borrado.
- El total está junto al título y hay varias páginas.

## Estados de cuenta
Hay uno por contrato y periodo. `overview` trae saldo inicial y final, ventas, costos y reservas; `includedSales` e `includedCosts`, el detalle. "Unpublished" y "Unsent" significan que el artista todavía no lo tiene.

## Subir ventas
Con el archivo y su plantilla a la vista, confirma nombre, plantilla y periodo antes de subir. Al terminar, revisa líneas inválidas (`chatmu-royalty-curve-ventas`).

## Reglas
- No guardes, publiques, envíes, reproceses ni borres nada sin un sí para esa acción.
- Si una página queda en blanco, recarga antes de concluir que falla.
