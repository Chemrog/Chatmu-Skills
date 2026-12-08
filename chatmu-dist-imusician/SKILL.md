---
name: chatmu-dist-imusician
description: >
  Distribuye un lanzamiento (single, EP o álbum) en iMusician usando el navegador
  del propio artista con la extensión Chatmu Browser. Úsala SIEMPRE que el
  usuario pida "subir mi canción a iMusician", "distribuir en iMusician", "lanzar
  mi sencillo", "publicar mi EP", "subir el master", o cuando ya tenga cuenta en
  iMusician y quiera hacer el release sin llenar formularios a mano, aunque no
  mencione la palabra "skill".
compatibility: claude.ai
category: ops
subcategory: distribution
shortDesc: >-
  Sube y publica un release en iMusician con el navegador del artista.
tags: [distribution, release, upload, distributor, spotify, apple-music, dsp, distribuir, lanzamiento, imusician, eu]
version: "1.1"
---

# iMusician — Distribución de un lanzamiento

**Tipo:** artist · **Región:** EU · **API:** none · **Riesgo ToS:** medium

- Web: https://imusician.pro
- Login: https://imusician.pro
- Dashboard: https://imusician.pro
- Precio/plan: pago por release o suscripción anual (según el plan). Cambia por plan y región: **no prometas un precio**.
- Notas: sin notas
- Perfil de flujo: self_serve_upload
- Auth detectado: form
- URL final de login: https://imusician.pro
- Verificación: dominio `imusician.pro` visto en la barra de direcciones de un video (mayo 2026); el flujo de esta página es de plantilla: **no está validado con tutoriales** (ver "Estado del flujo").

## Estado del flujo (léelo antes de actuar)

Esta skill **no se reescribió desde tutoriales**: solo hubo **un** tutorial útil de 2026 con el formulario a la vista
(Anexx Explains, 2026-05-30, https://www.youtube.com/watch?v=QFBfA0XNFWA; el reloj de Windows del video marca 30/5/2026) y hacen
falta dos. Los demás videos de 2026 sobre iMusician son reseñas, patrocinios o resúmenes de precios, sin flujo.
Los pasos de abajo siguen siendo la plantilla genérica: **de plantilla, sin probar**. Si la pantalla real no coincide,
manda la pantalla (`browser_screenshot` + `browser_read`) y sigue lo que ves, no esta página.
Lo que ese único video sí mostró (mayo 2026, cuenta con plan Starter, interfaz en inglés), para orientarte:
- El alta es un asistente de **4 pasos** en la barra superior: **Release → Tracks → Delivery → Overview**, con contador "x of y completed"; se entra desde el Dashboard con el botón **Start my release** (tarjeta "UPLOAD MUSIC").
- El envío **no se llama Submit**: el último paso es **Overview**, con el botón **Order** y un **Secure Checkout** (el release se paga al enviarlo). **Order y el pago son del usuario: detente ahí.**
- La fecha de lanzamiento ("Digital release date") se elige en el paso Delivery; un narrador dice que con menos de unos 10 días de antelación cobran extra. **No hay mínimo de 14 días confirmado:** deja que el selector de fecha mande.
- Delivery también trae interruptores de pago o de plan ("Editorial playlist pitching", "Spotify pitching", "YouTube Content ID") y reparto de ingresos ("Revenue Splits", con aviso de mejora de plan): **no los actives sin el "sí" explícito del usuario.**
- El audio pide **WAV, 44.1 a 96 kHz, 16 a 24 bits**; la portada pide **3000×3000 px, PNG o JPEG** (si no mide eso, la página la rechaza).

## Regla de oro

Trabajas **en la sesión del propio artista**, con su permiso, **un release a la vez**.
Nunca tipos contraseñas ni datos de tarjeta. Nunca haces acciones masivas.
Nunca activas extras de pago (pitching, Content ID, splits, mastering), ni eliges plan, ni marcas declaraciones legales, sin el "sí" explícito del usuario.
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
   - Fecha de lanzamiento. El selector de fecha del paso Delivery manda; no inventes un mínimo (un tutorial habló de unos 10 días antes de que cobren extra, sin confirmar).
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
1. `browser_allow_sites` con `["https://imusician.pro"]`
   (un solo aviso). Pide al usuario que apruebe en Chrome.
2. `browser_open` en `https://imusician.pro`.

### 2. Detectar sesión (sin tocar contraseñas)
1. `browser_read`.
2. Si ves "Sign in", "Log in", "Iniciar sesión", un campo `password` o la URL de
   login: **DETENTE**. Dile: "Inicia sesión tú en iMusician; cuando estés dentro,
   dime 'listo' y sigo." No escribas credenciales.
3. Cuando confirme, `browser_read` otra vez. Si ya está el dashboard, continúa.

### 3. Crear el release
1. Busca el botón de crear: un tutorial de mayo 2026 lo vio como **Start my release** ✓ (tarjeta "UPLOAD MUSIC" del Dashboard; si hay un borrador, ofrece reanudarlo). Si no está, busca 'New release' o equivalente.
2. `browser_read` (interactiveOnly) para ubicar el ref y `browser_click`.
3. Si pide tipo de release, elige el que corresponda (artist).
4. Selecciona el artista. Si no existe, créalo con los datos exactos.

### 4. Metadata
Llena en el orden en que la página los pida. Usa `browser_read` antes de cada
`browser_type`/`browser_select` porque **los refs cambian en cada lectura**.
- Título, versión, artista, feat.
- Género, subgénero, idioma, explicit.
- Fecha de lanzamiento, sello, ©, ℗.
- ISRC/UPC si el formulario los pide (no inventes).
- Créditos y splits (si la plataforma los pide).

El orden real, visto en un tutorial, es: datos del release (con portada) → tracks (audio y créditos) → delivery → overview.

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
1. El envío es el botón final del paso **Overview** (un tutorial de mayo 2026 lo vio como **Order**, que abre un **Secure Checkout**; confírmalo en pantalla). Si hay pago, **detente: lo paga el usuario**.
2. Avisa antes: "Voy a enviar el release; te va a pedir Allow en la página."
3. Espera el Allow. Si el usuario lo niega, no reintentes: pregunta qué corregir.
4. `browser_wait` hasta ver confirmación / "submitted" / "in review".

### 9. Cierre
- Captura el **ID de release** o mensaje de confirmación.
- Reporta: estado, fecha de publicación estimada, y qué sigue (revisión de la
  distribuidora, posible corrección de metadata).
- Si hubo errores de metadata, explica en palabras simples y ofrece corregirlos.

## Requisitos de archivo
WAV, portada 3000x3000



## Troubleshooting
- **La página cambió:** vuelve a `browser_read`; no uses refs viejos.
- **No aparece el botón:** `browser_scroll` y `browser_read` de nuevo; a veces
  está en un menú lateral.
- **Error de metadata:** lee el mensaje exacto y corrige solo ese campo.
- **Sesión expirada:** vuelve al paso 2.
- **El WAV no sube:** confirma que la URL esté en el almacenamiento de Chatmu (`data.chatmu.io`, `*.chatmu.io` o R2) y que Chatmu Browser sea 0.1.6 o más reciente; si es anterior o el archivo solo está en el disco del usuario, que lo arrastre él al campo y tú continúas.
- **Pago/checkout:** si hay que pagar, **detente** y deja que el usuario pague.
  Nunca ingreses tarjetas.

## Éxito
El release queda en estado "submitted"/"in review" y el usuario ve su ID o
confirmación. Si la plataforma manda email de confirmación, recuérdale revisarlo.

## Pendiente de validar con una cuenta real
Todo el flujo (la plantilla de arriba no salió de tutoriales): botón de inicio y nombres de campo en español u otros idiomas,
tipo de release, pregunta de IA, créditos obligatorios para Apple Music, ISRC/UPC, plazos de revisión, y qué pasa con el pago
en cuentas con suscripción (¿hay Order sin cobro?). Ver `notas/chatmu-dist-imusician.md`.
