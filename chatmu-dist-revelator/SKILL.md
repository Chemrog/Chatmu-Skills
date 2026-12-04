---
name: chatmu-dist-revelator
description: >
  Distribuye un lanzamiento (single, EP o álbum) en Revelator usando el navegador
  del propio artista con la extensión Chatmu Browser. Úsala SIEMPRE que el
  usuario pida "subir mi canción a Revelator", "distribuir en Revelator", "lanzar
  mi sencillo", "publicar mi EP", "subir el master", o cuando ya tenga cuenta en
  Revelator y quiera hacer el release sin llenar formularios a mano, aunque no
  mencione la palabra "skill".
compatibility: claude.ai
category: ops
subcategory: distribution
shortDesc: >-
  Sube y publica un release en Revelator con el navegador del artista.
tags: [distribution, release, upload, distributor, spotify, apple-music, dsp, distribuir, lanzamiento, revelator, global]
version: "1.1"
---

# Revelator — Distribución de un lanzamiento

**Tipo:** label · **Región:** global · **API:** rest · **Riesgo ToS:** low

- Web: https://revelator.com
- Login: https://auth.revelator.pro/
- Dashboard: https://auth.revelator.pro/
- Precio/plan: % / white-label
- Notas: API REST completa; requiere onboarding/contrato. Ideal para distribución propia de Chatmu.
- Perfil de flujo: label_workflow (acceso por contrato o invitación, sin formulario público; antes figuraba como api_preferred)
- Auth detectado: password
- URL final de login: https://auth.revelator.pro/
- Verificación: URL verificada.

## Estado del flujo (léelo antes de actuar)

La sección **Flujo** es **genérica y no está validada con tutoriales**: en los últimos 12 meses solo hay
**un** tutorial específico de Revelator Pro de un canal independiente (MuzeVaib, 2026-08-23,
https://www.youtube.com/watch?v=O-upMiKweOU, en hindi, con posible promoción), y los demás videos son
comparativas de distribución white-label. No hay base para describir pantallas ni etiquetas. Revelator se
contrata por onboarding/contrato (B2B) y no se vio un formulario público de alta. **Sin ✓ en ninguna etiqueta.**
Si la pantalla real no coincide, **manda la pantalla** (`browser_screenshot` + `browser_read`) y sigue lo que
ves, no esta página. Las etiquetas pueden estar en otro idioma: busca por significado.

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

### Perfil: API primero

Revelator tiene API (rest). Si el usuario es cliente/partner con credenciales de API, úsala en vez de la UI. Si solo tiene cuenta web, sigue el flujo de UI.

**Login:** usuario/contraseña. El usuario entra; el agente nunca escribe la contraseña.

## Flujo

### 1. Permisos y apertura
1. `browser_allow_sites` con `["https://revelator.com", "https://auth.revelator.pro/"]`
   (máx. 20). Pide al usuario que apruebe en Chrome.
2. `browser_open` en `https://auth.revelator.pro/`.

### 2. Detectar sesión (sin tocar contraseñas)
1. `browser_read`.
2. Si ves "Sign in", "Log in", "Iniciar sesión", un campo `password` o la URL de
   login: **DETENTE**. Dile: "Inicia sesión tú en Revelator; cuando estés dentro,
   dime 'listo' y sigo." No escribas credenciales.
3. Cuando confirme, `browser_read` otra vez. Si ya está el dashboard, continúa.

### 3. Crear el release
1. Busca el botón de crear: el botón de 'New release', 'Upload', 'Create release' o equivalente.
2. `browser_read` (interactiveOnly) para ubicar el ref y `browser_click`.
3. Si pide tipo de release, elige el que corresponda (label).
4. Selecciona el artista. Si no existe, créalo con los datos exactos.

### 4. Metadata
Llena en el orden en que la página los pida. Usa `browser_read` antes de cada
`browser_type`/`browser_select` porque **los refs cambian en cada lectura**.
- Título, versión, artista, feat.
- Género, subgénero, idioma, explicit.
- Fecha de lanzamiento, sello, ©, ℗.
- ISRC/UPC si el formulario los pide (no inventes).
- Créditos y splits (si la plataforma los pide).

API: artists → releases → distribution → analytics.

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
1. `browser_click` en **Deliver**.
2. Avisa antes: "Voy a enviar el release; te va a pedir Allow en la página."
3. Espera el Allow. Si el usuario lo niega, no reintentes: pregunta qué corregir.
4. `browser_wait` hasta ver confirmación / "submitted" / "in review".

### 9. Cierre
- Captura el **ID de release** o mensaje de confirmación.
- Reporta: estado, fecha de publicación estimada, y qué sigue (revisión de la
  distribuidora, posible corrección de metadata).
- Si hubo errores de metadata, explica en palabras simples y ofrece corregirlos.

## Requisitos de archivo
No confirmados para Revelator. Usa los del pre-flight (WAV, portada cuadrada) y deja que el formulario valide y avise.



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
Todo el flujo: etiquetas, orden de pantallas, si hay API o UI según el contrato, requisitos de archivo, tiendas,
splits/créditos y cobros. Revelator es B2B: confirma con el usuario que ya tiene acceso antes de abrir el navegador.
