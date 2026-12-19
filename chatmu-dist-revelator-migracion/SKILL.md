---
name: chatmu-dist-revelator-migracion
description: >
  Migra el catálogo de un artista o sello desde otro distribuidor a Revelator
  conservando ISRC y UPC, con piloto, validación y corte sin duplicados. Úsala
  SIEMPRE que pidan "migra el catálogo de X a Revelator", "cambiar de
  distribuidor conservando ISRC", "mover 12 releases desde DistroKid", aunque no
  diga "skill".
compatibility: claude.ai
category: ops
subcategory: distribution
shortDesc: >-
  Migración de catálogo a Revelator conservando ISRC/UPC, con piloto.
tags: [distribution, revelator, migracion, isrc, upc, catalogo, white-label]
version: "1.0"
---

# Revelator — Migración de catálogo

> **Origen y alcance.** Rutas y etiquetas verificadas operando **una** instancia white-label de Revelator (2–3 dic 2026, interfaz en inglés). Es la consola de *administración* (distribuidor/label que gestiona clientes), no la cuenta de un artista suelto. Otra instancia puede tener menús, permisos o dominio distintos: abre `https://<tu-instancia>/en/home`, compara con lo que ves y, si no coincide, haz `browser_screenshot` + `browser_read` y sigue la pantalla. Lo marcado «(sin verificar)» no se probó.
> Complementa a `chatmu-dist-revelator` (distribución con la cuenta del propio artista).

Plan verificado solo en parte (alta de release probada; lo marcado **[SIN VERIFICAR]** hay que probarlo con un release piloto antes del lote). No distribuyas ni pidas bajas en el distribuidor anterior sin aprobación humana explícita.

## Reglas de oro
- Nunca inicies sesión ni escribas credenciales: si la página pide login, pide al usuario que entre él.
- Solo lectura salvo pedido explícito. Todo lo que publique, envíe a tiendas, borre o cobre necesita el «sí» explícito del usuario con el resumen delante.
- Las declaraciones legales (titularidad, origen de la pista, streaming artificial) las marca **solo el usuario**; el agente nunca las tilda.
- Antes de afirmar un estado, lee la pantalla y cita lo que muestra; si no aparece, di «no disponible».

## Qué da cada fuente
- **MCP de Chatmu** (`search_chatmu_artists_db`, `artist_details`, `get_artist_albums`, `get_album_metadata`, `get_released_song_metadata`, `get_artist_songs`, `song_identity_resolver`): títulos, artistas, fechas originales, géneros, ISRC y enlaces de tiendas. **[SIN VERIFICAR]** que devuelva UPC siempre; si falta, sale del export.
- **Distribuidor anterior** (descarga manual o con el navegador del usuario): UPC, WAV originales, portadas, créditos/splits, fecha original y estado de cada release. Es la fuente de verdad de UPC y audio.
- **Cliente/sello**: confirmación de titularidad, compositores (nombre legal) y contratos previos.

## Flujo
1. **Inventario**: una fila por pista con `release, tipo, UPC, fecha_original, track#, título, versión, ISRC, artistas, featuring, compositores+%, productor, género, idioma, explicit, línea P/C, archivo WAV, portada`. Cruza export vs Chatmu: ISRC y fechas deben coincidir; anota las diferencias, no las corrijas en silencio.
2. **Piloto**: un release sencillo, cargado completo en Revelator sin distribuir, y validado.
3. **Alta por release** (ver `chatmu-dist-revelator-alta-release`):
   - Cliente correcto desde el inicio (no se cambia luego).
   - Audio Asset: «Do you have an ISRC for this audio?» → **Yes** y escribe el ISRC original en «Audio ISRC *» (formato `ABXYZ#######`). **Nunca dejes que Revelator genere uno nuevo.**
   - Release Details: **UPC/EAN/JAN** = UPC original (campo editable, vacío por defecto; también en `/en/catalog/releases/manage/edit/{id}` antes de distribuir). **Release History = Yes** con la fecha original de salida, para que no parezca lanzamiento nuevo.
   - Mismos títulos, versiones, artistas (usa el artista ya vinculado a Spotify/Apple), créditos y splits.
   - Portada original ≥ 3000×3000 y WAV 16–24 bit sin recomprimir.
4. **Validar antes de distribuir**: Overview en *Distribution Ready*; ISRC/UPC iguales al export; duración del archivo = declarada; splits suman 100 %; sin contribuidores duplicados.
5. **Corte sin duplicados** (con aprobación): entrega en Revelator con la fecha original, espera *Distributed* en las tiendas clave y **solo entonces** pide la baja en el distribuidor anterior, para evitar huecos de catalogación. **[SIN VERIFICAR]** cómo reaccionan Spotify/Apple al cambiar de distribuidor con el mismo ISRC/UPC: compara streams y playlists tras el cambio.
6. **Cierre**: compara ISRC/UPC antes y después (`get_released_song_metadata`), mantén una tabla por release (estado, errores por tienda) y reporta.

## Reglas
- Lotes de 10–20 releases, siempre después de un piloto aprobado.
- Si un ISRC ya existe en Revelator, **para**: puede ser un duplicado.
- Rechazos de tienda: ver `chatmu-dist-revelator-distribucion`.
- Nada se envía a artistas o sellos sin instrucción del usuario.

## Pendiente de validar con otra instancia
Todo el corte de distribuidor; comportamiento de las tiendas con ISRC/UPC repetidos; lotes (solo hay prueba de un release).
