---
name: chatmu-social-featurefm-mapa
description: >
  Mapa de la consola de feature.fm (console.feature.fm): secciones, cómo entrar
  a un artista y qué se puede crear desde el botón «+», sin crear nada. Úsala
  SIEMPRE antes de cualquier tarea de SmartLinks, pre-save, audiencia o Control
  Room en feature.fm ("muéstrame feature.fm", "entra al artista X"), aunque no
  diga "skill".
compatibility: claude.ai
category: ops
subcategory: marketing
shortDesc: >-
  Mapa de secciones y activos de la consola de feature.fm.
tags: [marketing, feature-fm, smartlink, fans, lanzamiento, mapa]
version: "1.0"
---

# feature.fm — Mapa de la consola

> **Origen y alcance.** Rutas y etiquetas verificadas operando **una** cuenta real de feature.fm (2 dic 2026, consola en inglés, plan Marketer). Los planes cambian qué hay disponible: si aparece un paywall («Upgrade»), repórtalo y no sigas. El subdominio de los links es el de **tu** cuenta (`https://<tu-subdominio>.ffm.to/<slug>`). Lo marcado «(sin verificar)» no se probó.

## Resultado esperado
Saber dónde está cada cosa y entrar al artista correcto **sin crear ni editar nada**.

## Reglas de oro
- Nunca inicies sesión ni escribas credenciales: si la consola pide login, pide al usuario que entre él (o `request_takeover` si tu herramienta lo ofrece).
- Solo lectura salvo pedido explícito. **Save / Activate publican algo visible para fans**: antes, resumen (artista, título, slug, fecha, tiendas) y «sí» explícito del usuario.
- No inventes URLs de tiendas, fechas ni links de artista: si falta un dato, pregunta.
- Los datos de una cuenta de label/agencia son compartidos entre artistas: opera solo sobre el artista pedido.

## Pasos
1. Si ya hay una pestaña de `console.feature.fm`, úsala; si no, abre `https://console.feature.fm/artists`. Si pide login → el usuario entra.
2. Secciones (menú superior):
   | Sección | Ruta | Qué hay |
   |---|---|---|
   | Artists | `/artists` | Artist Name · Assets · Visitors · Fans · Future Save · Enter |
   | Ad Campaigns | `/campaigns` | estado, fechas, served, results, spent; Results / Edit |
   | SmartLinks | `/smartlinks` | filtros All Selected · Enabled · Archived; columnas Status · Created · Visits · CTR; acción **Get Link** |
   | Audience | `/segments` | fans, emails, future saves y segmentos por defecto |
   | Control Room | `/control-room` | entregas por release (Delivered / Queued / Pending / Couldn't be delivered) |
3. Entrar a un artista: **Enter** en su fila, o `/dashboard?artistId=<id>`. Las secciones conservan el contexto con `?artistId=<id>`.
4. El dashboard del artista trae métricas, su Bio Link y los botones *Customize Your Bio Link* / *Create Action Page*. **No trae botón de crear**: eso vive en el `+` flotante.

## Qué se puede crear (sin crear nada)
En `/smartlinks` hay un `button.floating-button` (círculo `+`) que abre el modal **«Start Marketing Your Music»**: Bio Link, Pre-Save Link, Music Smart Link, Future Save, Short Link, Tour, Action Page, Contest, Podcast y Scheduled Release.
Para solo leer el modal, ábrelo y ciérralo con la X o `Escape`. **No pulses Create/Configure**: cada uno abre un borrador nuevo.

## Cómo verificar que cargó
Texto con el contador (`Total Matched: N`) o el nombre del artista en la cabecera; en el dashboard, cuando aparecen *Page Visits* y *Top Channels*.

## Skills de cada tarea
Pre-save → `chatmu-social-featurefm-presave` · Smart Link → `-smartlink` · Future Save → `-futuresave` · Short/Bio Link → `-shortlink-biolink` · Reportes → `-audiencia`.
