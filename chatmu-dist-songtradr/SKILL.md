---
name: chatmu-dist-songtradr
description: >
  Distribuye un lanzamiento (single, EP o álbum) en Songtradr usando el navegador
  del propio artista con la extensión Chatmu Browser. Úsala SIEMPRE que el
  usuario pida "subir mi canción a Songtradr", "distribuir en Songtradr", "lanzar
  mi sencillo", "publicar mi EP", "subir el master", o cuando ya tenga cuenta en
  Songtradr y quiera hacer el release sin llenar formularios a mano, aunque no
  mencione la palabra "skill".
compatibility: claude.ai
category: ops
subcategory: distribution
shortDesc: >-
  Sube y publica un release en Songtradr con el navegador del artista.
tags: [distribution, release, upload, distributor, spotify, apple-music, dsp, distribuir, lanzamiento, songtradr, global]
version: "1.1"
---

# Songtradr — Distribución de un lanzamiento

**Tipo:** both · **Región:** global · **API:** none · **Riesgo ToS:** medium

- Web: https://songtradr.com
- Login: https://songtradr.com
- Dashboard: https://songtradr.com
- Precio/plan: % / suscripción
- Notas: Sync + distribución.
- Perfil de flujo: self_serve_upload
- Auth detectado: form
- URL final de login: https://www.songtradr.com/
- Verificación: URL verificada.

## Estado del flujo (léelo antes de actuar)

**ATENCIÓN: el producto de distribución de Songtradr está en transición y esta skill NO tiene un flujo verificado.**

Lo que dicen las fuentes de 2026 (**de tutorial, sin probar con una cuenta**):
- Songtradr anunció (correo de principios de junio de 2026) que cierra su marketplace y migra la distribución a
  **MassiveMusic for Rightsholders**, con **The Source** como socio de distribución; el centro de ayuda de Songtradr
  fija el cierre del marketplace el **1 de septiembre de 2026** (un tutorial). Los lanzamientos nuevos
  "se crean desde el perfil de artista en la nueva plataforma de distribución" (texto visto en una captura ✓).
- La migración es **por invitación**: no hay que registrarse a mano; llega un correo con enlace para activar la cuenta
  y poner contraseña nueva (un tutorial). Las cuentas nuevas de The Source parecen ser **por solicitud** (un tutorial; "Request an account", pendiente de validar).
- Cancelar la suscripción durante la migración provoca el retiro (takedown) de los lanzamientos (un tutorial).
- Otro tutorial (nov 2026) describe Songtradr como plataforma B2B de licencias con distribución como extra, con
  poca información de subida; no muestra el formulario.

Ningún tutorial reciente muestra el formulario de subida, así que **los pasos de abajo son la plantilla antigua, sin validar** y
puede que ya no existan. Antes de operar: `browser_open` en https://songtradr.com, `browser_screenshot`, y si redirige o avisa de
MassiveMusic/The Source, **detente y díselo al usuario** (puede que su cuenta aún no esté migrada o requiera invitación/solicitud).

Fuentes:
1. Dillon Bunn Music, *Songtradr is Closing: What You Need to Know*, 2026-06-09 — https://www.youtube.com/watch?v=kZ3K6sQ7HUQ
2. Alexiomar Rodríguez, *¿Qué es Songtradr? ¿Cómo funciona y cuánto cuesta?*, 2026-11-27 — https://www.youtube.com/watch?v=EYYXflo3P2c

**✓** = etiqueta vista en una captura. La barra de direcciones no se ve en las capturas: dominio final de MassiveMusic/The Source **sin confirmar**.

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
1. `browser_allow_sites` con `["https://songtradr.com"]`
   Pide al usuario que apruebe en Chrome.
2. `browser_open` en `https://songtradr.com`.

### 2. Detectar sesión (sin tocar contraseñas)
1. `browser_read`.
2. Si ves "Sign in", "Log in", "Iniciar sesión", un campo `password` o la URL de
   login: **DETENTE**. Dile: "Inicia sesión tú en Songtradr; cuando estés dentro,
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

'Upload' → release → metadata → audio.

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
Todo el **Flujo**: si la subida sigue en songtradr.com o ya está en MassiveMusic for Rightsholders / The Source, dominio y
login de la nueva plataforma, si el alta es por invitación o solicitud, formato y medidas de audio y portada, tiendas, extras
de pago, y si el marketplace/distribución antiguos siguen operando tras el 1 de septiembre de 2026.
