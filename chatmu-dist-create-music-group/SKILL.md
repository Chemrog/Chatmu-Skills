---
name: chatmu-dist-create-music-group
description: >
  Distribuye un lanzamiento (single, EP o álbum) en Create Music Group usando el navegador
  del propio artista con la extensión Chatmu Browser. Úsala SIEMPRE que el
  usuario pida "subir mi canción a Create Music Group", "distribuir en Create Music Group", "lanzar
  mi sencillo", "publicar mi EP", "subir el master", o cuando ya tenga cuenta en
  Create Music Group y quiera hacer el release sin llenar formularios a mano, aunque no
  mencione la palabra "skill".
compatibility: claude.ai
category: ops
subcategory: distribution
shortDesc: >-
  Sube y publica un release en Create Music Group con el navegador del artista.
tags: [distribution, release, upload, distributor, spotify, apple-music, dsp, distribuir, lanzamiento, create-music-group, global]
version: "1.1"
---

# Create Music Group — Distribución de un lanzamiento

**Tipo:** both · **Región:** global · **API:** none · **Riesgo ToS:** medium

- Web: https://createmusicgroup.com
- Login ("Client Login" en la web): https://portal.create.tv/ (enlace visto en el menú de createmusicgroup.com)
- Dashboard: el del portal tras iniciar sesión (sin confirmar)
- Precio/plan: sin datos fiables; **no prometas un precio**.
- Notas: También Content ID/claims.
- Perfil de flujo: label_workflow (por aplicación/invitación; antes figuraba como `self_serve_upload`; ver "Estado del flujo")
- Auth detectado: formulario en el portal (sin confirmar)
- Verificación: dominio confirmado en la barra de direcciones (dic 2026): `https://createmusicgroup.com/` carga el sitio corporativo.

## Estado del flujo (léelo antes de actuar)

**No hay un flujo de subida directa verificado.** En dic 2026 se buscaron tutoriales de los últimos 12 meses y
**no apareció ninguno** que muestre cómo subir un release en Create Music Group (los resultados eran de otras
distribuidoras, de lanzamientos musicales o de noticias). Por eso la sección **Flujo** de abajo es la plantilla
genérica antigua: **no está respaldada por ninguna fuente**; úsala solo como guía y **sigue lo que veas en pantalla**
(`browser_screenshot` + `browser_read`).

Lo que sí se vio (página pública, no hay sesión):
- El sitio `createmusicgroup.com` es corporativo (secciones About, Portfolio, News) y **no ofrece alta ni subida
  de autoservicio**. Tiene **Client Login** (lleva a `https://portal.create.tv/`) y **Get In Touch** (`/contact`).
- `/contact` es un **formulario de solicitud**: tipo (Artist, Record Label, Producer, Other), servicio de interés
  (entre ellos Music Distribution, Distribution w/ CMA and CPA, Content Monetization, Publishing Administration, Sync),
  nombre del artista/sello, correo, nombre legal y enlaces a redes y plataformas. Es decir, **el acceso es por
  aplicación/invitación**: el artista pide ser cliente y la empresa decide.
- Una fuente de noticias (ARKANE, 2026-10-29, https://www.youtube.com/watch?v=1p-HS0Z4IX8) cuenta que Create Music Group
  tomó una participación minoritaria en DistroKid junto a CVC Capital Partners; no cambia nada del acceso ni de las
  regalías de los artistas. Es solo contexto.

**Qué hacer:** si el usuario **no es ya cliente** (no tiene acceso al portal), no intentes subir nada: explícale que
hay que solicitar el alta en `https://createmusicgroup.com/contact` (lo envía él) o usar otra distribuidora de
autoservicio. Si ya tiene acceso al portal, entra por el flujo de abajo con cautela.

## Regla de oro

Trabajas **en la sesión del propio artista**, con su permiso, **un release a la vez**.
Nunca tipos contraseñas ni datos de tarjeta. Nunca haces acciones masivas.
Cada clic que envíe, guarde, publique o pague **espera el Allow del usuario** en
la página (salvo que haya activado "Let the agent decide"). Si el usuario no está
presente para dar Allow, detente y pídeselo.

## Pre-flight (antes de abrir el navegador)

1. `browser_status`. Si no está conectado: dile "Conecta Chatmu Browser en Chrome
   (icono → Connect this browser)" y espera. No sigas sin navegador.
2. Reúne del usuario o del catálogo de Chatmu:
   - Artista principal (nombre exacto como debe aparecer).
   - Tipo: Single / EP / Album.
   - Título del release y de cada track.
   - Género principal y secundario, idioma.
   - Fecha de lanzamiento (el plazo mínimo varía por plataforma y plan; usa el primer día que permita el selector y avisa si es muy pronto).
   - Sello o "Independiente", línea © y línea ℗ (año + titular).
   - ISRC (opcional; si no hay, se asigna), UPC (si aplica).
   - Créditos: compositores, letristas, productores, intérpretes y rol.
   - Explicit / clean, letra (opcional).
   - Audio master **WAV** 44.1/48 kHz, 16/24-bit, estéreo.
   - Portada JPG/PNG cuadrada ≥3000×3000, RGB, sin logos de plataformas.
3. Verifica que tengas **URLs públicas HTTPS** de audio y portada para
   `browser_upload`.

> **`browser_upload` ya no tiene tope de 10 MB.** Con Chatmu Browser 0.1.6 o más reciente, la
> extensión descarga el archivo y lo pasa a la página por partes, así que un WAV master grande
> sube bien **si está en el almacenamiento de Chatmu** (`data.chatmu.io`, `*.chatmu.io` o R2). Si el
> archivo está solo en el disco del usuario, primero hay que subirlo a Chatmu (Chatmu Desktop lo hace
> solo; en la web, el usuario lo adjunta al chat y usas esa URL). Si la extensión es anterior, pide
> al usuario que arrastre el WAV al campo y sigues con el resto.

### Perfil: autoservicio

El artista sube su propio release. Sigue el flujo tal cual; si el dashboard cambia, prioriza las etiquetas visibles.

**Login:** formulario detectado. Si hay contraseña, el usuario entra; el agente espera.

## Flujo

### 1. Permisos y apertura
1. `browser_allow_sites` con `["https://createmusicgroup.com", "https://portal.create.tv"]`
   (máx. 20). Pide al usuario que apruebe en Chrome.
2. `browser_open` en `https://portal.create.tv/` (si ya es cliente) o, si no, en `https://createmusicgroup.com`.

### 2. Detectar sesión (sin tocar contraseñas)
1. `browser_read`.
2. Si ves "Sign in", "Log in", "Iniciar sesión", un campo `password` o la URL de
   login: **DETENTE**. Dile: "Inicia sesión tú en Create Music Group; cuando estés dentro,
   dime 'listo' y sigo." No escribas credenciales.
3. Cuando confirme, `browser_read` otra vez. Si ya está el dashboard, continúa.

### 3. Crear el release
1. Busca el botón de crear: el botón de 'New release', 'Upload', 'Create release' o equivalente.
2. `browser_read` (interactiveOnly) para ubicar el ref y `browser_click`.
3. Si pide tipo de release, elige el que corresponda (both).
4. Selecciona el artista. Si no existe, créalo con los datos exactos.

### 4. Metadata
Llena en el orden en que la página los pida. Usa `browser_read` antes de cada
`browser_type`/`browser_select` porque **los refs cambian en cada lectura**.
- Título, versión, artista, feat.
- Género, subgénero, idioma, explicit.
- Fecha de lanzamiento, sello, ©, ℗.
- ISRC/UPC si el formulario los pide (no inventes).
- Créditos y splits (si la plataforma los pide).

Onboarding.

### 5. Archivos
1. Portada: `browser_upload` con la URL pública (en el almacenamiento de Chatmu).
2. Audio: `browser_upload` con la URL pública del WAV en el almacenamiento de Chatmu (sin tope de 10 MB
   desde Chatmu Browser 0.1.6). Si la extensión es anterior, pide al usuario que arrastre el WAV
   manualmente y espera a que confirme.
3. Espera a que termine el procesamiento (`browser_wait` con el texto de
   "uploaded"/"processing"/"complete").
4. Si hay waveform/preview, verifica que el track correcto quedó asociado.

### 6. Tiendas y opciones
- Selecciona todas las tiendas que el usuario quiera (por defecto todas).
- Configura Content ID / YouTube si la plataforma lo ofrece y el usuario acepta.
- Revisa territorios y fecha.

### 7. Revisión humana (obligatoria)
1. `browser_read` de la pantalla de resumen.
2. Resume al usuario en 5 líneas: título, artista, tracks, fecha, tiendas.
3. Pregunta: "¿Lo envío así?" y espera un sí explícito.

### 8. Submit
1. `browser_click` en **Submit**.
2. Avisa antes: "Voy a enviar el release; te va a pedir Allow en la página."
3. Espera el Allow. Si el usuario lo niega, no reintentes: pregunta qué corregir.
4. `browser_wait` hasta ver confirmación / "submitted" / "in review".

### 9. Cierre
- Captura el **ID de release** o mensaje de confirmación.
- Reporta: estado, fecha de publicación estimada, y qué sigue (revisión de la
  distribuidora, posible corrección de metadata).
- Si hubo errores de metadata, explica en palabras simples y ofrece corregirlos.

## Requisitos de archivo
Sin especificación verificada para esta plataforma: usa los valores del pre-flight y deja que el formulario valide.



## Troubleshooting
- **La página cambió:** vuelve a `browser_read`; no uses refs viejos.
- **No aparece el botón:** `browser_scroll` y `browser_read` de nuevo; a veces
  está en un menú lateral.
- **Error de metadata:** lee el mensaje exacto y corrige solo ese campo.
- **Sesión expirada:** vuelve al paso 2.
- **El WAV no sube:** confirma que la URL esté en el almacenamiento de Chatmu (`data.chatmu.io`, `*.chatmu.io` o R2) y que Chatmu Browser sea 0.1.6 o más reciente; si es anterior o el archivo solo está en el disco del usuario, que lo arrastre él al campo y tú continúas.
- **Pago/checkout:** si hay que pagar, **detente** y deja que el usuario pague.
  Nunca ingreses tarjetas.

## Pendiente de validar con una cuenta real
Todo el **Flujo** de arriba: pantallas del portal, si la subida es directa o la gestiona el equipo de Create,
etiquetas de campos, requisitos de archivo, extras de pago y declaraciones. Y si el alta es solo por solicitud.

## Éxito
El release queda en estado "submitted"/"in review" y el usuario ve su ID o
confirmación. Si la plataforma manda email de confirmación, recuérdale revisarlo.
