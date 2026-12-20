---
name: chatmu-social-featurefm-shortlink-biolink
description: >
  Crea links cortos con seguimiento y revisa el Bio Link del artista en
  feature.fm. Úsala SIEMPRE que pidan "acorta este link con tracking", "link
  corto para la campaña", "revisa el bio link del artista", aunque no diga
  "skill".
compatibility: claude.ai
category: ops
subcategory: marketing
shortDesc: >-
  Short Link con seguimiento y Bio Link en feature.fm.
tags: [marketing, feature-fm, smartlink, fans, lanzamiento, short-link, bio-link]
version: "1.0"
---

# feature.fm — Short Link y Bio Link

> **Origen y alcance.** Rutas y etiquetas verificadas operando **una** cuenta real de feature.fm (2 dic 2026, consola en inglés, plan Marketer). Los planes cambian qué hay disponible: si aparece un paywall («Upgrade»), repórtalo y no sigas. El subdominio de los links es el de **tu** cuenta (`https://<tu-subdominio>.ffm.to/<slug>`). Lo marcado «(sin verificar)» no se probó.

## Reglas de oro
- Nunca inicies sesión ni escribas credenciales: si la consola pide login, pide al usuario que entre él (o `request_takeover` si tu herramienta lo ofrece).
- Solo lectura salvo pedido explícito. **Save / Activate publican algo visible para fans**: antes, resumen (artista, título, slug, fecha, tiendas) y «sí» explícito del usuario.
- No inventes URLs de tiendas, fechas ni links de artista: si falta un dato, pregunta.
- Los datos de una cuenta de label/agencia son compartidos entre artistas: opera solo sobre el artista pedido.

## Short Link (verificado hasta la apertura del editor)
1. `/smartlinks?artistId=<artistId>` → `button.floating-button` → tarjeta **Short Link** → `Create`.
2. Se abre `manage.feature.fm/manage/<artistId>/sl/<id>` con el título **«Short Link Creation — Let's Make it Short and Sweet»**: «Enter any full URL and we'll create a clean, trackable Short Link».
3. Pega la URL completa, revisa el slug y guarda (**Save** = escritura: pide aprobación).
4. Verifica en `/smartlinks?artistId=<artistId>`: la fila aparece como **Short Link** con su URL `<tu-subdominio>.ffm.to/<slug>`.

Notas:
- En la carga inicial no se vieron los campos ni un botón Cancel; la salida es **Back**, que vuelve al listado sin dejar el link.
- El CTR de un Short Link aparece como `-`; las visitas sí se cuentan (`/analytics/short/<id>`).

## Bio Link
- En `/dashboard?artistId=<artistId>` está la tarjeta **Bio Link** con la URL pública (`ffm.bio/<slug>`) y el botón **Customize Your Bio Link**.
- El **editor del Bio Link no se verificó** (sin verificar): si el usuario pide cambiarlo, ábrelo, lee los campos y presenta el cambio antes de guardar.

## Errores conocidos
- El botón `+` aparece solo en listados de SmartLinks con contexto de artista: si no está, ve a `/smartlinks?artistId=<id>`.
- Un link creado se comprueba en el listado y abriendo la URL; no lo reportes por el toast.

## Pendiente de validar con otra cuenta
Campos del editor de Short Link y todo el editor del Bio Link.
