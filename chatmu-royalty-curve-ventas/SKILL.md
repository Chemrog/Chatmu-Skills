---
name: chatmu-royalty-curve-ventas
description: >
  Revisa los archivos de ventas de las distribuidoras en Curve, resuelve líneas
  inválidas o sin mapear y prepara la carga del mes. Trigger phrases: "sube las
  ventas a Curve", "hay líneas inválidas", "ventas sin mapear", "qué distribuidora
  falta", "unmapped sales in Curve", "invalid lines".
compatibility: claude.ai
category: business
subcategory: royalties
shortDesc: >-
  Revisa ventas en Curve y resuelve lo que no se reconoció
tags: [royalties, regalias, curve, ventas, distribuidoras]
version: "1.0"
---

# Curve — Ventas
**Conector:** Curve Royalty Systems (con las llaves de API de tu propia cuenta). Las reglas generales están en `chatmu-royalty-curve`.

## Antes
Confirma que el catálogo del periodo ya está en Curve y ligado a su contrato. Si no, primero `chatmu-royalty-curve-catalogo`.

## Revisar lo que hay
1. `curve_list_sales_files`: qué distribuidoras y meses están. Compara con las que usa el usuario y di cuáles faltan.
2. `curve_get_sales_file`: estado, periodo objetivo y líneas inválidas.
3. Señales de alerta: líneas inválidas mayores que 0, totales que no cuadran con su validación, archivos sin incluir en un periodo.

## Cargar un archivo
1. Nombre claro y constante. Sigue el que ya usa la cuenta; si no hay, propón `DISTRIBUIDORA_AAAA_MM_SELLO`.
2. `curve_list_sales_templates`: la plantilla de esa distribuidora.
3. `curve_create_sales_file` con `name`; luego `curve_update_sales_file` con `salesTemplateId` y `targetPeriod`.
4. **El archivo en sí se sube en la web de Curve** (Sales). Por ahora el conector no puede subirlo: pide al usuario que lo haga o ayúdale con `chatmu-royalty-curve-navegador`.
5. Ya subido: `curve_ingest_sales_file` si no se procesó solo, y vuelve a leer el archivo.

## Líneas sin mapear
1. `curve_list_unmapped_tracks` con `salesFileIds`; también `curve_list_unmapped_releases`.
2. Busca cada una por ISRC y luego por título (`curve_list_tracks`).
3. Existe → `curve_update_unmapped_track` para ligarla. No existe → crear el track o `curve_create_tracks_from_unmapped`.
4. Si solo coincide el título, no la ligues sin que el usuario confirme: hay versiones, remixes y homónimos.
5. Agrupa por causa (falta el track, viene sin ISRC, ISRC distinto) y resuelve por lote.

## Entrega
Tabla: archivo, neto y moneda, inválidas antes y después, pendientes y causa.
No reproceses ni archives archivos de periodos ya cerrados: cambia cifras que ya se comunicaron.
