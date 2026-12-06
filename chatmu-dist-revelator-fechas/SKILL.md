---
name: chatmu-dist-revelator-fechas
description: >
  Consulta y fija la fecha de lanzamiento y los territorios de un release en la
  consola white-label de Revelator (Release Schedule vs asistente de
  distribución) y qué hacer si ya se entregó. Úsala SIEMPRE que pidan "mueve la
  salida al 15 de enero", "cuándo sale en cada tienda", "retrasar el
  lanzamiento" en Revelator, aunque no diga "skill".
compatibility: claude.ai
category: ops
subcategory: distribution
shortDesc: >-
  Fecha de lanzamiento y territorios en Revelator.
tags: [distribution, revelator, fecha, lanzamiento, territorios, white-label]
version: "1.0"
---

# Revelator — Fechas y territorios

> **Origen y alcance.** Rutas y etiquetas verificadas operando **una** instancia white-label de Revelator (2–3 dic 2026, interfaz en inglés). Es la consola de *administración* (distribuidor/label que gestiona clientes), no la cuenta de un artista suelto. Otra instancia puede tener menús, permisos o dominio distintos: abre `https://<tu-instancia>/en/home`, compara con lo que ves y, si no coincide, haz `browser_screenshot` + `browser_read` y sigue la pantalla. Lo marcado «(sin verificar)» no se probó.
> Complementa a `chatmu-dist-revelator` (distribución con la cuenta del propio artista).

## Reglas de oro
- Nunca inicies sesión ni escribas credenciales: si la página pide login, pide al usuario que entre él.
- Solo lectura salvo pedido explícito. Todo lo que publique, envíe a tiendas, borre o cobre necesita el «sí» explícito del usuario con el resumen delante.
- Las declaraciones legales (titularidad, origen de la pista, streaming artificial) las marca **solo el usuario**; el agente nunca las tilda.
- Antes de afirmar un estado, lee la pantalla y cita lo que muestra; si no aparece, di «no disponible».

## Consultar (solo lectura)
1. `/en/catalog/releases/details/{releaseId}/distribution/schedule` — pestaña **Release Schedule**: fecha o «As soon as possible», estado «Goes live» y lista de servicios con su fecha («See N more» muestra el resto). **No tiene botón de edición.**
2. `/en/catalog/releases/details/{releaseId}/distribution/territories?type=all` — «The territory availability shown below reflects only the most recent distribution attempt» + «Distribute worldwide».
3. Fecha del release como dato: pestaña **Metadata** (Release History → *Previous Release Date* para catálogo ya publicado antes).

## Fijar o cambiar la fecha
- **Nuevo (sin distribuir):** la fecha se elige en el **paso 5 del asistente Distribute Release** («As soon as possible» / «On a specific date» + Per-Service Release Schedule). Cambiarla antes de distribuir no tiene riesgo.
- **Ya entregado (Distributed):** mover la fecha requiere **re-entrega** y a veces takedown (ver `chatmu-dist-revelator-takedown`). Confirma con el usuario y avisa del retraso real en tiendas.
- No confundas *Release Date* con *Previous Release Date* (fecha original de un catálogo ya publicado).

## Reglas operativas
- Fechas en el pasado: las tiendas pueden publicar de inmediato o rechazar; evítalas.
- Para pitch editorial deja al menos 7 días (regla del sector; la app lo recomienda).
- Registra el cambio: fecha anterior, nueva, motivo y quién lo aprobó.

## Verificar
Schedule muestra la fecha nueva por servicio; si hubo re-entrega, Activity muestra Processing → Delivered con fecha.

## Pendiente de validar con otra instancia
Qué ocurre exactamente al redistribuir con otra fecha un release ya entregado.
