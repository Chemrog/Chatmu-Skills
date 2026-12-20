---
name: chatmu-social-featurefm-audiencia
description: >
  Lee fans, emails, Future Saves, segmentos, entregas a tiendas (Control Room),
  métricas de links y campañas de ads en feature.fm para armar un reporte de
  audiencia y rendimiento de un lanzamiento. Úsala SIEMPRE que pidan "reporte
  de audiencia", "cómo fue el smart link", "estado de entregas del último
  lanzamiento" en feature.fm, aunque no diga "skill".
compatibility: claude.ai
category: ops
subcategory: marketing
shortDesc: >-
  Reporte de audiencia, entregas y analítica en feature.fm.
tags: [marketing, feature-fm, smartlink, fans, lanzamiento, analitica, audiencia]
version: "1.0"
---

# feature.fm — Audiencia, entregas y analítica

> **Origen y alcance.** Rutas y etiquetas verificadas operando **una** cuenta real de feature.fm (2 dic 2026, consola en inglés, plan Marketer). Los planes cambian qué hay disponible: si aparece un paywall («Upgrade»), repórtalo y no sigas. El subdominio de los links es el de **tu** cuenta (`https://<tu-subdominio>.ffm.to/<slug>`). Lo marcado «(sin verificar)» no se probó.

## Resultado esperado
Un reporte en texto con números reales de la cuenta, cada uno con la pantalla de la que salió y la fecha. Si un bloque no cargó, dilo en vez de estimar.

## Reglas de oro
- Nunca inicies sesión ni escribas credenciales: si la consola pide login, pide al usuario que entre él (o `request_takeover` si tu herramienta lo ofrece).
- Solo lectura salvo pedido explícito. **Save / Activate publican algo visible para fans**: antes, resumen (artista, título, slug, fecha, tiendas) y «sí» explícito del usuario.
- No inventes URLs de tiendas, fechas ni links de artista: si falta un dato, pregunta.
- Los datos de una cuenta de label/agencia son compartidos entre artistas: opera solo sobre el artista pedido.
- Este flujo es **solo lectura**: no cambies segmentos ni campañas.

## Pasos
1. **Audiencia**: `/segments` (o `?artistId=<id>`). Lee el resumen (Fans / Emails collected / Future Saves Fans) y la tabla *Name / Number of Fans*. Segmentos por defecto que verás: Everyone, Email, Future Save, Spotify, YouTube, Apple Music, Influencers, Recent, Repeat, Top, Slipping away, Past, Premium Streamers.
2. **Entregas**: `/control-room` (o `?artistId=<id>`). Pestañas In Progress / Upcoming; por release: Delivered · Queued · Pending · Couldn't be delivered, con porcentaje. Anota el release y el estado literal.
3. **Rendimiento de un link**: `/analytics/{smartlinkId}/general` o `/analytics/short/{shortLinkId}`. Métricas: Page Visits · Service Clicks · Actions · Audience.
4. **Por artista**: `/dashboard?artistId=<id>` — canales (Direct, Instagram, YouTube, Facebook…), tipo de link, top links y top países.
5. **Campañas**: `/campaigns` — estado, fechas, served, results y spent; botón Results/Edit. Solo lectura.

## Cómo citar cifras
Siempre con fecha y sección. Los porcentajes de cambio (p. ej. `-99%`) son comparativos del rango de fechas visible: cítalos como tales.

## Errores conocidos
- Los contadores tardan: espera el texto `Total Matched` o el número del resumen antes de leer.
- `Create a Segment` no abrió un constructor visible y la creación de campañas no tiene botón de alta: ambos **(sin verificar)**. Si el usuario los pide, explóralos primero y reporta lo que veas.

## Pendiente de validar con otra cuenta
Creación de segmentos y de campañas de ads.
