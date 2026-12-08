---
name: chatmu-social-featurefm-futuresave
description: >
  Activa o revisa el Future Save de un artista en feature.fm (pre-save
  automático de lanzamientos futuros) y sus links de artista por tienda. Úsala
  SIEMPRE que pidan "activa el future save", "captar fans para todos los
  lanzamientos", "revisa el future save de X", aunque no diga "skill".
compatibility: claude.ai
category: ops
subcategory: marketing
shortDesc: >-
  Activa o revisa el Future Save de un artista en feature.fm.
tags: [marketing, feature-fm, smartlink, fans, lanzamiento, future-save]
version: "1.0"
---

# feature.fm — Future Save del artista

> **Origen y alcance.** Rutas y etiquetas verificadas operando **una** cuenta real de feature.fm (2 dic 2026, consola en inglés, plan Marketer). Los planes cambian qué hay disponible: si aparece un paywall («Upgrade»), repórtalo y no sigas. El subdominio de los links es el de **tu** cuenta (`https://<tu-subdominio>.ffm.to/<slug>`). Lo marcado «(sin verificar)» no se probó.

## Resultado esperado
El artista con «Pre Save future releases» activo y los links de artista correctos por tienda, verificado en la misma pantalla.

## Reglas de oro
- Nunca inicies sesión ni escribas credenciales: si la consola pide login, pide al usuario que entre él (o `request_takeover` si tu herramienta lo ofrece).
- Solo lectura salvo pedido explícito. **Save / Activate publican algo visible para fans**: antes, resumen (artista, título, slug, fecha, tiendas) y «sí» explícito del usuario.
- No inventes URLs de tiendas, fechas ni links de artista: si falta un dato, pregunta.
- Los datos de una cuenta de label/agencia son compartidos entre artistas: opera solo sobre el artista pedido.

## Antes de empezar
- Artista y `artistId`.
- El link de artista en cada tienda que se quiera activar. Suelen venir **vacías** Audiomack («Enter Audiomack Artist link») y Boomplay («Enter Boomplay Artist link»); las demás se precargan desde el DSP.
- Aprobación del usuario si hay que activar o cambiar algo.

## Pasos (verificado; **Save no se pulsó**)
1. `/smartlinks?artistId=<artistId>` → `button.floating-button` → tarjeta **Future Save** → **Configure** (hoja con texto exacto `Configure` cuyo ancestro contenga «Future Save»).
2. Se abre `manage.feature.fm/manage/<artistId>/future_save` — **«Future Save Setup»**.
3. **Future Save Status** → check **«Pre Save future releases»**.
4. **Future Save Services**: Spotify · Apple Music · TIDAL · Deezer · Amazon Music (Streaming) · Audiomack · Boomplay. Cada fila muestra el artista enlazado o pide el link.
5. **Save es escritura**: presenta el resumen (artista, tiendas activas, links que faltan) y pide aprobación.
6. Tras guardar, relee la pantalla y confirma el estado; luego verifica que el artista muestre fans de Future Save en `/artists` (columna *Future Save*) o en `/segments` (*Future Save Fans*).

## Errores conocidos
- Una fila de servicio vacía no es un error de la página aunque la tienda tenga al artista: es un campo por completar.

## Pendiente de validar con otra cuenta
Que Save realmente activa el estado y el efecto en el primer lanzamiento posterior (no se guardó nada en la prueba).
