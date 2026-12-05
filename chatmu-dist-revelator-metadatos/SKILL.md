---
name: chatmu-dist-revelator-metadatos
description: >
  Edita metadatos y créditos de un release o track en la consola white-label de
  Revelator sin romper entregas: formulario de 3 pasos, créditos por rol y campos
  bloqueados tras distribuir. Úsala SIEMPRE que pidan "corregir el crédito del
  productor", "cambiar título, artista, género, sello o copyright", "arreglar
  créditos en Revelator", aunque no diga "skill".
compatibility: claude.ai
category: ops
subcategory: distribution
shortDesc: >-
  Corrige metadatos y créditos en Revelator sin romper entregas.
tags: [distribution, revelator, metadata, creditos, white-label, label]
version: "1.0"
---

# Revelator — Metadatos y créditos

> **Origen y alcance.** Rutas y etiquetas verificadas operando **una** instancia white-label de Revelator (2–3 dic 2026, interfaz en inglés). Es la consola de *administración* (distribuidor/label que gestiona clientes), no la cuenta de un artista suelto. Otra instancia puede tener menús, permisos o dominio distintos: abre `https://<tu-instancia>/en/home`, compara con lo que ves y, si no coincide, haz `browser_screenshot` + `browser_read` y sigue la pantalla. Lo marcado «(sin verificar)» no se probó.
> Complementa a `chatmu-dist-revelator` (distribución con la cuenta del propio artista).

Cambiar metadata de un release **ya distribuido** puede exigir takedown y re-entrega: avisa al usuario antes de tocar nada.

## Reglas de oro
- Nunca inicies sesión ni escribas credenciales: si la página pide login, pide al usuario que entre él.
- Solo lectura salvo pedido explícito. Todo lo que publique, envíe a tiendas, borre o cobre necesita el «sí» explícito del usuario con el resumen delante.
- Las declaraciones legales (titularidad, origen de la pista, streaming artificial) las marca **solo el usuario**; el agente nunca las tilda.
- Antes de afirmar un estado, lee la pantalla y cita lo que muestra; si no aparece, di «no disponible».

## Release: formulario de edición
1. Abre `/en/catalog/releases/details/{releaseId}/metadata` y luego **⋮ → Edit** (o ve directo a `/en/catalog/releases/manage/edit/{releaseId}`).
2. Wizard/página de 3 secciones:
   - **Tracks**: título, artista, ISRC, duración, flags (E explicit, Hi-Res); aquí se añaden o quitan pistas.
   - **Cover Artwork**: portada y formatos de video.
   - **Release Details**: Compilation, idioma, Title, Version, Localization, Description, «5+ Primary Artists», Main Primary Artist, Key Artists, Performer Credits (persona + rol), Producer & Engineer Credits, géneros, label, Release History (publicado antes / fecha previa), UPC/EAN (editable solo antes de distribuir), Catalog ID, Ⓟ/© con año.
3. **Save Changes** guarda (toast «Release has been updated», a veces seguido de «Worth a Look» con avisos: léelos y Close). **Discard** sale sin cambios.

Reglas del formulario:
- Los contribuidores se **eligen del catálogo** (nombre + ID: Add Artist / Add Performer / Add Credit). Si falta la persona, créala antes en Catalog; escribir el nombre a mano duplica contribuidores.
- Ⓟ y © se escriben «AÑO Titular».
- En releases distribuidos aparece el aviso de campos bloqueados: no lo fuerces; propón takedown + re-entrega.

## Track: créditos y metadata
1. `/en/catalog/audio/details/{trackId}/overview`; pestañas: Overview · Metadata · Credits · Rights · Audio Files · Appears on · Analytics.
2. Credits lista cada rol con su ID (Main Primary Artist, Primary Artist, Vocals, Producer, Mastering Engineer, Composer & Lyricist…).
3. La edición de créditos *desde el track* **no se verificó** (sin verificar). Lo verificado: editar los créditos desde el release, que es lo que se envía a las tiendas.

## Verificar
- Recarga el release y compara campo por campo lo que cambiaste (`/metadata`).
- Mira Distribution → Activity por si pasó a requerir re-distribución.
- Confirma que no hay el mismo nombre con dos IDs.

## Errores típicos
- Cambiar título/artista en un release vivo: las tiendas mantienen el anterior hasta la re-entrega.
- Editar créditos en el track pero no en el release.
- Tocar UPC/ISRC de algo ya entregado: obliga a re-entrega y puede duplicar el lanzamiento.

## Pendiente de validar con otra instancia
Edición de créditos desde el track; qué campos se bloquean exactamente tras distribuir.
