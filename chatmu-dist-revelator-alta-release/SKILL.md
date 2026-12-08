---
name: chatmu-dist-revelator-alta-release
description: >
  Da de alta un cliente nuevo y un release (single) con audio, portada, artista,
  créditos y compositor en la consola white-label de Revelator, sin distribuir.
  Úsala SIEMPRE que pidan "crear el cliente X y cargar este single", "subir el WAV
  y la portada a Revelator", "preparar un release para distribuir", aunque no
  diga "skill". Para enviar a tiendas usa chatmu-dist-revelator-distribucion.
compatibility: claude.ai
category: ops
subcategory: distribution
shortDesc: >-
  Alta de cliente y release (single) en Revelator, dejándolo Distribution Ready.
tags: [distribution, revelator, release, alta, metadata, white-label, label]
version: "1.0"
---

# Revelator — Alta de cliente y release

> **Origen y alcance.** Rutas y etiquetas verificadas operando **una** instancia white-label de Revelator (2–3 dic 2026, interfaz en inglés). Es la consola de *administración* (distribuidor/label que gestiona clientes), no la cuenta de un artista suelto. Otra instancia puede tener menús, permisos o dominio distintos: abre `https://<tu-instancia>/en/home`, compara con lo que ves y, si no coincide, haz `browser_screenshot` + `browser_read` y sigue la pantalla. Lo marcado «(sin verificar)» no se probó.
> Complementa a `chatmu-dist-revelator` (distribución con la cuenta del propio artista).

Esta skill **no distribuye**: deja el release en *Distribution Ready*. Distribuir = `chatmu-dist-revelator-distribucion`.

## Reglas de oro
- Nunca inicies sesión ni escribas credenciales: si la página pide login, pide al usuario que entre él.
- Solo lectura salvo pedido explícito. Todo lo que publique, envíe a tiendas, borre o cobre necesita el «sí» explícito del usuario con el resumen delante.
- Las declaraciones legales (titularidad, origen de la pista, streaming artificial) las marca **solo el usuario**; el agente nunca las tilda.
- Antes de afirmar un estado, lee la pantalla y cita lo que muestra; si no aparece, di «no disponible».

## 0. Datos previos (pídelos si faltan)
- WAV (16–24 bit, ≥ 41 kHz) y portada PNG/JPG ≥ 3000×3000.
- Título (y versión), artista principal, compositor/productor como **persona legal**, género(s), sello, año y titular de Ⓟ y ©, idioma, explícito/instrumental.
- Opcional: país, géneros e IDs de Spotify/Apple del artista (con el MCP de Chatmu: `search_chatmu_artists_db`, `artist_details`).

## 1. Cliente (si no existe)
`/en/clients` → **New Client**: Client Name*, Owner Email*, Payout Rate % (por defecto 100), «Add myself as admin». **Continue** → resumen (Services, territorios) → **Invite**. Esto **envía una invitación** al Owner Email: confírmalo con el usuario y usa un buzón que controle. También crea un Label con el nombre del cliente.

## 2. Release
1. `/en/catalog/releases/list` → **New Release** → elige el Client (por nombre; **no se puede cambiar después**) → «Start from scratch» → **Continue**.
2. Página única `.../releases/manage/create?enterpriseId=…` con 3 secciones:
   - **Tracks**: sube el WAV en el primer input file (con `browser_upload`). Aparece una fila *Pending / Fix Issues*; al hacer clic en su celda de estado se abre **Create Audio Asset** (§3).
   - **Cover**: segundo input file (el texto «Unsupported file format» es estático).
   - **Release Details**: Compilation (No), idioma, Title (con una sola pista debe ser **igual** al título/versión de la pista), Main Primary Artist (Add → Select Artist → si no existe «Create a new Artist»: Official Name y, opcional, enlace de perfil Spotify/Apple), Performer Credits (rol + persona), Producer & Engineer Credits, géneros, «On a record label» (Yes → label del cliente), Release History (No si es inédito), Ⓟ y © (año + titular). El **UPC se genera solo** al distribuir.
3. **Create** valida. Errores típicos: «finish saving your tracks», título del release ≠ pista, Release History sin marcar.

## 3. Audio Asset (3 pasos)
1. **Audio Files**: Stereo cargado; ISRC «No» = lo genera Revelator (para catálogo que ya tiene ISRC, ver `chatmu-dist-revelator-migracion`).
2. **Audio Details**: idioma, Title, artista principal, performer, productor, géneros, **Origin** (Original Work / Public Domain / Cover), Ⓟ año + titular, **Properties** (incluye «Includes AI»; «None of the above apply» si corresponde), **Parental Advisory** (Not Explicit / Clean / Explicit), Lyrics: Contains Lyrics o Instrumental. *Origin y Properties son declaraciones del titular: pregúntalas, no las supongas.*
3. **Publishing**: **Add Writer** → Select writer; si no existe «New Writer» → Legal Name*; luego Role* (Composer, Composer & Lyricist, Lyricist, Arranger…), Share % (suma 100) y Publishing* (Copyright control / Public domain / Published). Los writers son distintos de los performers y tienen ID propio.
4. **Create** → puede salir un aviso «Worth a Look» (p. ej. nombre del artista en el título, pista muy corta): léelo y **Close**. El release queda *Distribution Ready*.

## 4. Verificar
En la lista de releases aparece el ID nuevo; `/en/catalog/releases/details/{id}/overview` muestra el estado *Distribution Ready* y el UPC en «—» hasta distribuir.

## Trampas de automatización
- Los dropdown (PrimeNG): ábrelos, espera ~1 s, escribe en `[role=searchbox]` (si dice «not focusable», reintenta) y elige `[role=option]`.
- Puede haber varios `[role=dialog]` apilados: opera siempre sobre el último; el botón «Add Artist» puede ser el del formulario de fondo.
- **Cancelar un sub-diálogo puede cerrar todo el panel del asset y perder los datos.**
- Comparar opciones con `===`, no con regex que contenga «/» (p. ej. «Hip Hop/Rap»).

## Pendiente de validar con otra instancia
- Que los pasos y etiquetas coincidan fuera de la instancia donde se verificó.
- Releases con varias pistas (solo se probó un single).
