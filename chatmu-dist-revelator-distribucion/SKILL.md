---
name: chatmu-dist-revelator-distribucion
description: >
  Distribuye un release desde la consola white-label de Revelator: validación
  por tienda (Store-Specific), asistente de 5 pasos, confirmación legal, entrega
  por lote y lectura de estados. Úsala SIEMPRE que pidan "distribuye este
  release", "reintenta las tiendas rechazadas", "entrega en todas menos donde
  falle" en Revelator, aunque no diga "skill".
compatibility: claude.ai
category: ops
subcategory: distribution
shortDesc: >-
  Distribuye un release en Revelator y lee rechazos por tienda.
tags: [distribution, revelator, distribuir, dsp, white-label, label]
version: "1.0"
---

# Revelator — Distribución

> **Origen y alcance.** Rutas y etiquetas verificadas operando **una** instancia white-label de Revelator (2–3 dic 2026, interfaz en inglés). Es la consola de *administración* (distribuidor/label que gestiona clientes), no la cuenta de un artista suelto. Otra instancia puede tener menús, permisos o dominio distintos: abre `https://<tu-instancia>/en/home`, compara con lo que ves y, si no coincide, haz `browser_screenshot` + `browser_read` y sigue la pantalla. Lo marcado «(sin verificar)» no se probó.
> Complementa a `chatmu-dist-revelator` (distribución con la cuenta del propio artista).

**Distribuir publica en tiendas reales.** Solo con aprobación explícita; avisa si el artista está vinculado a perfiles reales (Spotify/Apple): el release puede aparecer ahí hasta un takedown.

## Reglas de oro
- Nunca inicies sesión ni escribas credenciales: si la página pide login, pide al usuario que entre él.
- Solo lectura salvo pedido explícito. Todo lo que publique, envíe a tiendas, borre o cobre necesita el «sí» explícito del usuario con el resumen delante.
- Las declaraciones legales (titularidad, origen de la pista, streaming artificial) las marca **solo el usuario**; el agente nunca las tilda.
- Antes de afirmar un estado, lee la pantalla y cita lo que muestra; si no aparece, di «no disponible».

## Requisitos
Release en *Distribution Ready* (ver `chatmu-dist-revelator-alta-release`), derechos/contratos activos y fecha decidida (ver `chatmu-dist-revelator-fechas`).

## Flujo
1. `/en/catalog/releases/details/{id}/distribution/activity?type=all` (pestañas Activity · Release Schedule · Territories · Pricing Tiers). Botones **Takedown All** / **Distribute All**.
2. **Distribute All** → validación **Store-Specific** («N of your M services won't accept this release»): **Cancel** / **Skip these services** (distribuye al resto) / **Fix Issues**. Algunas tiendas de alta definición (p. ej. Beatport) rechazan por audio HD.
3. Asistente **Distribute Release** de 5 pasos:
   1. **Select Services** (por defecto todos; agrupados en Streaming / UGC / Download).
   2. **Territory Clearances** (por defecto mundo; *Add Rule* restringe).
   3. **Opciones UGC** (Facebook Rights Manager, TikTok, YouTube Content ID: Claim Ad Earnings, Monetize). Son decisiones comerciales del usuario.
   4. **Precios de descarga** (Amazon, iTunes): decisión del usuario.
   5. **Distribution Details**: «As soon as possible» u «On a specific date» (+ Per-Service Release Schedule). **Ninguno viene marcado:** elige explícitamente lo que dijo el usuario.
4. **Distribute** → aviso «Consider a later release date» (recomienda 2–4 semanas de margen; las listas editoriales piden pitch ≥ 7 días antes) → **Continue Anyway** solo si el usuario ya lo decidió.
5. **Confirmation Required**: 3 casillas legales (titularidad de derechos y acuerdo de distribución; Track Origin/Properties veraces; aviso de streaming artificial). **Son declaraciones a nombre del cliente: las marca solo el usuario.** Después **Confirm**.
6. Pantalla «Release delivery in progress!» (pide una valoración: **Skip**) con los plazos que muestra: primera entrega en días (Apple y Spotify más; YouTube menos); updates y takedowns también.
7. Verifica en Activity: los servicios pasan por **In Inspection → Processing → Distributed** (Enqueued On / Delivered On). **No des nada por entregado hasta ver *Delivered On*.**

## Por lote
`/en/distribution/inspection` → **Batch Distribute**: Select Catalog Level*, Select Service*. Con aprobación y tras un piloto.

## Estados
Never Distributed · In Inspection · Processing · Issues · Distributed · Taken Down. Un rechazo aparece como *Issues* con una nota.

## Buenas prácticas
- No reenvíes a ciegas lo que está en *Processing*.
- Registra release, servicios, fecha y resultado.
- Confirma que UPC e ISRC no cambian entre intentos.

## Pendiente de validar con otra instancia
Número de servicios y precios por defecto (dependen de la instancia); texto exacto de los avisos.
