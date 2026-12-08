---
name: chatmu-dist-empire
description: >
  Distribuye un lanzamiento (single, EP o álbum) en EMPIRE usando el navegador
  del propio artista con la extensión Chatmu Browser. Úsala SIEMPRE que el
  usuario pida "subir mi canción a EMPIRE", "distribuir en EMPIRE", "lanzar
  mi sencillo", "publicar mi EP", "subir el master", o cuando ya tenga cuenta en
  EMPIRE y quiera hacer el release sin llenar formularios a mano, aunque no
  mencione la palabra "skill".
compatibility: claude.ai
category: ops
subcategory: distribution
shortDesc: >-
  Sube y publica un release en EMPIRE con el navegador del artista.
tags: [distribution, release, upload, distributor, spotify, apple-music, dsp, distribuir, lanzamiento, empire, global]
version: "1.1"
---

# EMPIRE — Distribución de un lanzamiento

**Tipo:** both · **Región:** global · **API:** none · **Riesgo ToS:** medium

- Web: https://empi.re
- Login: no hay enlace público de acceso en la web (por aplicación/invitación; ver Estado del flujo)
- Dashboard: desconocido (pedir al usuario la URL de su portal)
- Precio/plan: comisión (%) o acuerdo caso por caso; no prometas cifras.
- Notas: sin notas
- Perfil de flujo: label_workflow (acceso por contrato o invitación, sin formulario público; antes figuraba como self_serve_upload)
- Auth detectado: form
- Verificación: URL verificada (HTTP 200, dic 2026). `empi.re` es el dominio principal; `www.empi.re` también responde. Sin redirección a un portal de subida.

## Estado del flujo (léelo antes de actuar)

**EMPIRE no tiene hoy un tutorial público de subida que permita validar este flujo.** En la búsqueda de dic 2026
(YouTube, últimos 12 meses, en inglés y español) no apareció ningún tutorial de "cómo subir un release a EMPIRE":
solo videos musicales, entrevistas y noticias. Por eso **la sección Flujo sigue siendo la plantilla genérica, sin probar,
y NO está validada con capturas.**

Lo que sí se vio en el sitio público (https://empi.re, dic 2026): es la web de un **sello, distribuidor y publisher
independiente** con tienda y catálogo; su formulario de contacto solo ofrece las categorías *General, Merchandise,
Order Inquiry, Legal* y *Synchronization Request*. **No hay enlace visible de "Sign in", "Upload" ni de subida directa para
artistas**, y `app.empi.re` no existe (404). Con eso, lo más probable es que **EMPIRE trabaje por aplicación o invitación**
(el artista habla con su equipo y se le abre un acceso), no por subida abierta. Esto es una inferencia, no un hecho confirmado.

**Antes de seguir el flujo de abajo, confirma con el usuario que ya tiene acceso a un portal de EMPIRE.** Si no lo tiene,
dile que EMPIRE no ofrece (que se haya visto) un registro abierto: debe contactar a EMPIRE por su web o por su manager/sello,
y usa otra distribuidora de subida directa mientras tanto. Si tiene acceso, **pídele la URL real del portal** y
confírmala en la barra de direcciones; no asumas que es `empi.re`.

Fuentes de esta revisión: búsquedas de YouTube y sitio https://empi.re (dic 2026). Sin tutoriales de flujo: no se citan.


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
1. `browser_allow_sites` con `["https://empi.re"]` más el dominio real del portal si el usuario te lo da
   (máx. 20). Pide al usuario que apruebe en Chrome.
2. `browser_open` en el portal que el usuario indique (la home `https://empi.re` es la web pública del sello, no un panel).

### 2. Detectar sesión (sin tocar contraseñas)
1. `browser_read`.
2. Si ves "Sign in", "Log in", "Iniciar sesión", un campo `password` o la URL de
   login: **DETENTE**. Dile: "Inicia sesión tú en EMPIRE; cuando estés dentro,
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
Sin especificación pública verificada: el portal valida el audio y la portada y avisa del error. No inventes medidas.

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
Todo el flujo. En concreto: si EMPIRE admite subida directa o solo por invitación, la URL real del portal, las etiquetas de
los botones y campos, los requisitos de audio y portada, si hay cobros opcionales y las declaraciones legales finales.
