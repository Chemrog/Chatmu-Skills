---
name: chatmu-dist-routenote
description: >
  Distribuye un lanzamiento (single, EP o álbum) en RouteNote usando el navegador
  del propio artista con la extensión Chatmu Browser. Úsala SIEMPRE que el
  usuario pida "subir mi canción a RouteNote", "distribuir en RouteNote", "lanzar
  mi sencillo", "publicar mi EP", "subir el master", o cuando ya tenga cuenta en
  RouteNote y quiera hacer el release sin llenar formularios a mano, aunque no
  mencione la palabra "skill".
compatibility: claude.ai
category: ops
subcategory: distribution
shortDesc: >-
  Sube y publica un release en RouteNote con el navegador del artista.
tags: [distribution, release, upload, distributor, spotify, apple-music, dsp, distribuir, lanzamiento, routenote, global]
version: "1.1"
---

# RouteNote — Distribución de un lanzamiento

**Tipo:** both · **Región:** global · **API:** none · **Riesgo ToS:** medium

- Web: https://routenote.com
- Login: https://routenote.com/login (termina en https://www.routenote.com/rn/login)
- Dashboard: https://routenote.com
- **Crear release: https://routenote.com/rn/create_album** (se vio en la barra de dirección de dos tutoriales; sin sesión, lo esperable es que mande al login: pendiente de validar)
- Plan: hay dos modelos, **gratis** (RouteNote se queda con un porcentaje de las regalías) y **premium** (pago por adelantado por release). **No prometas cifras**: la pantalla final las muestra y pueden cambiar.
- Notas: Modelo free con split.
- Perfil de flujo: self_serve_upload
- Auth detectado: form
- Verificación: URL verificada. Las rutas `/rn/create_album`, `/rn/editalbum/…` y `/rn/addstore/…` salen de capturas de tutoriales, no de una sesión propia.

## Estado del flujo (léelo antes de actuar)

La sección **Flujo** sale de **3 tutoriales de canales distintos**, vistos por audio y por
capturas de pantalla. **Es de tutorial, sin probar con una cuenta propia.** Los videos tienen
entre 8 y 9 meses (hoy es dic 2026): la interfaz pudo cambiar. Si la pantalla real no coincide,
**manda la pantalla** (`browser_screenshot` + `browser_read`) y sigue lo que ves, no esta página.

Fuentes:
1. Olbaid Music, *Como Subir Musica a Spotify (GRATIS) | Tutorial Paso a Paso (RouteNote)*, 2026-03-02 — https://www.youtube.com/watch?v=t0j_EZRnfuo (interfaz de feb 2026: el release de la captura dice "Created: 17/02/26")
2. Volta Records, *Cómo Subir tu Música a Spotify GRATIS en 2026 (Tutorial RouteNote)*, 2026-04-01 — https://www.youtube.com/watch?v=bk3sYAOrztw (fechas de la interfaz en 2026)
3. KreisKlang, *Distribute Your Music for Free (RouteNote Tutorial)*, 2026-03-17 — https://www.youtube.com/watch?v=8n2p6qD-PQo (la interfaz muestra año de copyright 2025 y una tienda marcada "Coming soon": probablemente grabado a finales de 2025; úsalo solo como apoyo)

**✓** = la etiqueta se vio en una captura del video. Sin ✓ = solo se dijo en el audio: confírmala en pantalla.
Las etiquetas están en **inglés** (las tres capturas). Si la cuenta sale en otro idioma, busca por significado
o cambia el idioma de la web desde el pie de página (no se vio cómo: pendiente de validar).

## Regla de oro

Trabajas **en la sesión del propio artista**, con su permiso, **un release a la vez**.
Nunca tipos contraseñas ni datos de tarjeta. Nunca haces acciones masivas.
Cada clic que envíe, guarde, publique o pague **espera el Allow del usuario** en
la página (salvo que haya activado "Let the agent decide"). Si el usuario no está
presente para dar Allow, detente y pídeselo.

Además, en RouteNote:
- **Nunca crees la cuenta.** El registro (usuario, correo, contraseña, pregunta de seguridad, términos, captcha) lo hace el usuario.
- **Nunca pulses `Distribute Premium`** (es de pago) ni pagues nada. Solo el usuario decide cambiar de modelo.
- **`Distribute Free` solo con un "sí" explícito**, y avisando antes de que el modelo gratis le deja a RouteNote un porcentaje de las regalías.
- **Las casillas legales no las marques tú**: `I understand and accept RouteNote's Terms and Conditions…`, la declaración de **YouTube Content ID** (dice que el audio no tiene samples, creative commons ni dominio público, no es karaoke ni imitación, y que no está ya en YouTube por otro) y la de cover/licencia mecánica. Léele el texto y márcalas solo con su "sí".
- **No subas un cover como si fuera tuyo.** Si otra persona escribió la canción, es un cover (ver paso 4).

## Pre-flight (antes de abrir el navegador)

1. `browser_status`. Si no está conectado: dile "Conecta Chatmu Browser en Chrome
   (icono → Connect this browser)" y espera. No sigas sin navegador.
2. Reúne del usuario o del catálogo de Chatmu:
   - Artista principal (nombre exacto). Si ya tiene música en Spotify, RouteNote lo encuentra en el buscador; si no, hay que crear perfil nuevo.
   - Tipo: single, EP o álbum (se define por cuántas pistas subes).
   - Título del release (la pantalla avisa si el título del álbum y el del sencillo no coinciden, así que usa el mismo en un single), título de cada track, y "versión" si aplica (studio, slowed down…).
   - **Nombre real de cada compositor** (obligatorio; pide nombre y apellido) y, si hay letra, de quién la escribió.
   - Idioma del release y del audio, género principal y secundario (opcional; elige el más cercano, no tiene que ser exacto).
   - **Copyright de composición y de grabación**: año + titular de cada uno (son dos campos). Es solo una declaración, no registra nada.
   - Sello (`Record Label Name`, obligatorio): puede ser el nombre del artista o uno propio.
   - Fecha de lanzamiento: los tutoriales recomiendan **entregar con anticipación** (15 días, 4 a 5 semanas o un mes, según el video) y el selector deja en gris las fechas no permitidas. No inventes un mínimo: usa las fechas que ofrezca el selector.
   - Si es canción ya publicada: fecha original y **ISRC existente**.
   - Explicit o no.
   - Créditos opcionales (productor, intérprete…): al menos uno si el usuario los da.
   - **Cover o no.** Si es cover, pregunta si tiene licencia mecánica.
   - Audio: **MP3 a 320 kbps y 44.1 kHz, o FLAC a 44.1 kHz** (así lo muestra la página ✓). **WAV no aparece en la lista**: si el master es WAV, conviértelo antes. Dos tutoriales prefieren FLAC por ser sin pérdida. Uno dijo que solo acepta MP3, pero su propia captura de la misma pantalla muestra también FLAC.
   - Portada: **3000 x 3000 px, calidad profesional, menos de 25 MB y espacio de color RGB** ✓. Un tutorial la subió en JPG; no se vio si acepta PNG (pendiente). Sin pornografía, precios, imágenes con copyright, escaneos, URLs ni datos de contacto, ni borrosa o pixelada (de la guía de la página, leída en el audio de un tutorial).
3. Verifica que audio y portada tengan **URL pública HTTPS en el almacenamiento de Chatmu**
   (`data.chatmu.io`, `*.chatmu.io` o R2) para `browser_upload`.

> **`browser_upload` ya no tiene tope de 10 MB.** Con Chatmu Browser 0.1.6 o más reciente, la
> extensión descarga el archivo y lo pasa a la página por partes, así que un FLAC master grande
> sube bien **si está en el almacenamiento de Chatmu** (`data.chatmu.io`, `*.chatmu.io` o R2). Si el
> archivo está solo en el disco del usuario, primero hay que subirlo a Chatmu (Chatmu Desktop lo hace
> solo; en la web, el usuario lo adjunta al chat y usas esa URL). Si la extensión es anterior, pide
> al usuario que arrastre el archivo al campo y sigues con el resto.

### Perfil: autoservicio

El artista sube su propio release. Sigue el flujo tal cual; si la pantalla cambia, prioriza las etiquetas visibles.

**Login:** formulario con usuario/correo y contraseña. El usuario entra; el agente espera.

## Flujo

El release se arma en **cuatro pasos** que se ven en una barra arriba (`Step 1: Incomplete` … `Finish : Distribute` ✓)
y en una lista de botones: **`Album Details`**, **`Add Audio`**, **`Add Artwork`**, **`Manage Stores`** y
**`Add Localisations`** ✓ (este último es opcional). Cada uno se marca con una palomita verde al completarse.
El menú superior ✓ tiene `Distribution`, `Promotion`, `Monetisation`, `Tools`, `Performance` y `Support`.
Usa `browser_screenshot` al entrar a cada pantalla: ahí se ven botones que el HTML no etiqueta.

### 1. Permisos y apertura
1. `browser_allow_sites` con `["https://routenote.com", "https://www.routenote.com"]`.
2. `browser_open` en `https://routenote.com/rn/create_album`.

### 2. Detectar sesión (sin tocar contraseñas)
1. `browser_read`.
2. Si ves "Sign in", "Log in", un campo `password` o la URL de login: **DETENTE**. Dile: "Inicia sesión tú en
   RouteNote; cuando estés dentro, dime 'listo' y sigo." No escribas credenciales. Si no tiene cuenta, que la cree él.
3. Cuando confirme, `browser_open` otra vez en `https://routenote.com/rn/create_album`. Con sesión se ven `Your Account` y `Log Out` ✓ arriba.
   (Alternativa que usan los tutoriales: menú `Distribution` → crear un nuevo release.)

### 3. Pantalla "Release Data"
- **`UPC / EAN:`** ✓ — déjalo **vacío**: la página dice "If you don't have a UPC / EAN please leave blank and we can generate one for you".
- **`Release Title*:`** ✓ — el título del release.
- Botón **`Create Release`** ✓. La página lleva a la pantalla del release (URL `/rn/editalbum/<número>` o `/rn/edit_album/<número>`), donde sale el UPC asignado.
- Después, pulsa **`Album Details`** (o `Edit Album Details >` ✓).

### 4. Paso 1 — Album Details
Una página larga. `browser_read` antes de cada `browser_type`/`browser_select`: **los refs cambian**.
- **Idioma** y **título del álbum** (etiquetas sin ver en captura; el idioma es el del release).
- **`Album Version`** ✓ — texto libre (ej. studio, slowed down).
- **`Does this release contain cover versions?`** ✓ — `Yes` / `No` (casillas). Si hay cover, ver el aviso de licencia en el paso 5.
- **`Compilation Album`** ✓ — `Yes` / `No`. Normalmente `No`.
- **`Artist Name`** ✓ — fila `Primary` + nombre. Escribe y elige de la lista si ya hay perfil; si no, usa **crear nuevo perfil** (RouteNote crea el perfil en las tiendas; el artista no puede hacerlo por su cuenta). **`Change`** ✓ corrige el nombre. **`Add Artist`** ✓ agrega otro con su rol (un tutorial menciona primario, featuring, productor, DJ, remixer).
- **`Publishing Information`** ✓ → **`Writers`** ✓: fila `Composer` ✓ + nombre y apellido (`First Name`, `Last Name` ✓) y un rol (`Music` ✓). **`Add Composer`** ✓ para más.
- **`Does this release contain lyrics?`** ✓ — `Yes` / `No`. Con `Yes` pide el nombre de quien escribió la letra (según un tutorial; no se vio esa pantalla).
- **`Contributors Information`** ✓ — rol (`Producer` ✓ en la lista) + `Contributor Name` ✓; **`Add Contributor`** ✓. Opcional; un tutorial dice que piden al menos uno si lo llenas.
- **`Primary Genre`** ✓ y **`Secondary Genre`** ✓ (select; el secundario admite `None`).
- **`Composition Copyright`** ✓ y **`Sound Recording Copyright`** ✓ — cada uno con año + titular (obligatorios). En un cover, el titular de la composición es el autor original, no el artista.
- **`Record Label Name`** ✓ (obligatorio).
- **`Originally Released`** ✓ — fecha en que se publicó por primera vez; debe ser igual o anterior a la fecha de ventas.
- **`Pre Order Date`** ✓ y **`Sales Start Date`** ✓ — selector de fecha; en gris las no permitidas. `Add Time` ✓ añade hora. Los dos tutoriales hablan de la fecha como "cuándo empieza la venta": confirma en pantalla cuál es la del lanzamiento.
- **`Explicit Content`** ✓ — valor por defecto `Not Explicit` ✓. Si tiene groserías o subes una versión limpia, márcalo.
- Guardar: **`Save and Continue`** (el texto exacto cambia entre `Save and continue` y `Save and Continue`).

### 5. Paso 2 — Add Audio
Pantalla **`Upload Audio`** ✓. Arriba hay un banner de **`Track Mastering`** (Dolby) ✓: es opcional y no se probó (no sabemos si cuesta). **No lo uses** salvo petición del usuario.
- **`We accept:`** ✓ MP3 320 kbps 44.1 kHz y FLAC 44.1 kHz.
- **`Track Title*`** ✓ — pon el título. Un tutorial avisa de que **el nombre del archivo debe coincidir con el título** o la subida da error (un tutorial).
- **`Browse computer`** ✓ — `browser_upload` con la URL del archivo; espera a que la barra llegue al 100% (`browser_wait`).
- **`Add Track`** ✓ para más pistas; abajo, **`Total tracks added to release`** ✓. Borra las filas vacías.
- Hay un enlace **`Got more than 15 tracks?`** ✓: más de 15 pistas tiene otro trámite (no se vio).
- Pulsa **`Save and continue`** ✓.

Sigue la página **`Audio Metadata`** ✓ (una por pista):
- **`Track Name`** ✓, **`Title Version`** ✓ (ej. single), **`Track Number`** ✓.
- **`Is this track a cover version?`** ✓ — `Yes` / `No`. Si dices `Yes`, aparece **"Do you have a mechanical licence?"** ✓ (`Yes` / `No`) y un aviso: según un tutorial, para distribuir un cover **no hace falta licencia mecánica**, pero **sin ella solo se envía a una parte de las tiendas** y con ella llega a más (un tutorial; el texto completo estaba tapado en la captura). **Pregunta al usuario** si tiene la licencia; no respondas por él.
- **`Artist Name`** (ya viene del paso anterior), compositores y créditos si la pantalla los vuelve a pedir.
- **`Set Preview Clip`** (opcional) ✓ — `Minute` / `Second` y `Visually Select Clip`; es el fragmento de 30 s que se oye primero en tiendas como TikTok. Por defecto salió `00:30`.
- **`ISRC`** ✓ — ya viene generado por RouteNote si es canción nueva. Si ya salió antes, pon el **ISRC existente** (es la huella de la canción y se necesita para cambiar de distribuidora, según un tutorial). No inventes uno.
- **`Explicit Content`** ✓ y **`Audio Language`** ✓ (select, ej. Spanish, English).
- **`Save and Continue`** ✓.

Al terminar las pistas sale **`Upload Audio – Are you finished uploading for this release?`** ✓ con **`Add More Tracks`** ✓ e **`I'm Finished`** ✓. Elige según el caso.

### 6. Paso 3 — Add Artwork
Pulsa **`Add Artwork`** ✓ y sube la imagen con `browser_upload`. A la derecha hay **`Style Guidelines`** ✓: 3000px x 3000px, calidad profesional, menos de 25 MB, RGB. La página tiene también una lista de cosas no permitidas (ver pre-flight). Verifica que la vista previa muestre la portada correcta.

### 7. Paso 4 — Manage Stores
Pantalla **`Manage Stores`** → **`Choose your Stores`** ✓ (`addstore`).
- Por defecto vienen marcadas casi todas las tiendas; hay casilla **`Select all stores`** ✓. La lista cambia entre cuentas y fechas (en un video salía `Meta` — "Includes Facebook, Instagram and WhatsApp" ✓; en otro, `Facebook` suelto y `Gracenote` como "Coming soon" ✓; en otro, varias sin marcar por tratarse de un cover). **Pregunta al usuario** cuáles quiere; si no tiene preferencia, déjalas como vengan y díselo.
- **`YouTube Content ID`** ✓ — casilla con un texto de condiciones (ver Regla de oro). No la marques tú. En uno de los videos aparecía marcada por defecto: avisa al usuario y que él decida.
- **Precios** por tienda ✓: `iTunes & Apple Music Pricing`, `Amazon Pricing` y `Tencent Pricing`, con `Standard` / `Lowest` / `Low` / `High`. Déjalo en `Standard` salvo petición.
- **`Managing Territories`** ✓: `I would like to:` `Include` / `Exclude` + `these territories:` + `for the following stores:`. Aviso de la página: **"For worldwide distribution please do not add territory information"** ✓. Para distribución mundial, déjalo vacío.
- **`Save and continue`**. Después aparece **`Add Localisations`** ✓ (traducir metadatos a otros idiomas): es opcional; ningún tutorial lo llena.

### 8. Cobros opcionales y casillas finales
- No se vio ningún extra de pago dentro del formulario. Los únicos cobros son el modelo **premium** y, posiblemente, la **mastering** de Dolby (ver tabla).
- Al volver a la pantalla del release (todos los pasos con palomita verde, barra en verde) bajan estas opciones. Léelas con `browser_read`:
  - Texto: "Please review your release before selecting your distribution model as further audio and playlist changes are not permitted beyond this point! Metadata changes are permitted but have an update period of 30 days." ✓
  - Casilla **`I understand and accept RouteNote's Terms and Conditions and have read through the Artist/Label Agreement`** ✓ — **declaración del usuario**: léele el texto y márcala solo con su "sí".
  - Dos modelos ✓: **`Distribute Free`** y **`Distribute Premium`**.

### 9. Revisión humana (obligatoria) y envío
1. Con todo completo, `browser_screenshot` + `browser_read` de la pantalla del release: debe mostrar UPC, título, artista, género, `Label`, líneas © y ℗ (`C Line` / `P Line` ✓), fecha, portada y las tiendas elegidas (`Your selected stores` ✓).
2. Resume al usuario en 5 líneas: título, artista, tracks, fecha, tiendas y modelo.
3. Explica la diferencia: gratis = RouteNote se queda con un porcentaje de las regalías; premium = pago por release. Pregunta: "¿Lo envío con el modelo gratuito?" y espera un sí explícito. Si quiere premium, que lo haga él.
4. **`Distribute Free` abre un cuadro "Release with Free Distribution"** ✓ con el texto "No further changes can be made to the release after completing. Are you sure…?" y los botones **`Cancel`** y **`Complete Release`** ✓. **`Complete Release` es el envío.** Avisa antes: "Voy a enviar el release; te va a pedir Allow en la página." Si dice que no, no reintentes.
5. Si hay un problema, la página lo avisa en pantalla (un tutorial vio que el título del álbum y el del sencillo no coincidían). Corrige solo eso y vuelve a intentar con el permiso del usuario.

### 10. Cierre
- Reporta: título, artista, fecha, UPC y "enviado a RouteNote".
- En **Distribution** ✓ el release aparece en pestañas ✓ **`Action Needed`**, **`In Review`**, **`Approved`** y **`Removed from Sale`**. Recién enviado sale en `In Review` ✓ y pasa por la revisión de RouteNote; si se aprueba, se lanza en la fecha elegida. Si cae en `Action Needed`, hay algo que corregir.
- Recuérdale revisar el correo de confirmación.

## Cobros opcionales (no marcar ni pulsar sin petición expresa)

| Opción | Qué es |
|---|---|
| `Distribute Premium` ✓ | Modelo de pago por release, en lugar de ceder un porcentaje de regalías. **De pago.** Solo lo pulsa el usuario. |
| Plan gratis (`Distribute Free`) ✓ | No cuesta por adelantado, pero RouteNote se queda con un porcentaje de las regalías. Requiere "sí" del usuario. |
| `Track Mastering` (Dolby) ✓ | Mastering en línea de RouteNote. No se vio si es gratis o de pago: pendiente de validar. No usar sin petición. |
| `YouTube Content ID` ✓ | No es un cobro, pero es una declaración legal del usuario (ver Regla de oro). |
| Licencia mecánica (covers) | Trámite externo del usuario; no lo gestiona el agente. |

Las cifras **cambian por plan y región**: no cites precios.

## Después del envío (opcional, a petición del usuario)

- **Cambios**: según la pantalla ✓, los cambios de metadatos están permitidos pero con un "periodo de actualización de 30 días", y pueden tardar de unos días a una semana en reflejarse en las tiendas. Audio y playlists ya no se cambian.
- **Promoción** ✓ (menú `Promotion`): `Premiere` (video promocional con tus lanzamientos aprobados), `Spotify for Artists` (reclamar el perfil con RouteNote), `PUSH.fm` (pre-saves y Smart Links) y `Pre-saves` (pedir URLs para campañas). Ninguno se probó.
- **Regalías de publishing**: se cobran aparte (en una sociedad de gestión/PRO), no en RouteNote (un tutorial, de pasada).

## Troubleshooting
- **La página cambió:** vuelve a `browser_read` y `browser_screenshot`; no uses refs viejos.
- **La página va lenta:** un tutorial dice que es normal; espera con `browser_wait`.
- **No aparece el botón:** `browser_scroll` y `browser_read` de nuevo; a veces está en un menú.
- **Error de metadata:** lee el mensaje exacto y corrige solo ese campo. Caso visto: título del álbum distinto al del sencillo.
- **El audio no sube o da error:** confirma que sea MP3 320 kbps/44.1 kHz o FLAC 44.1 kHz (no WAV), que el nombre del archivo coincida con el título del track y que la URL esté en el almacenamiento de Chatmu (`data.chatmu.io`, `*.chatmu.io` o R2) con Chatmu Browser 0.1.6 o más reciente; si es anterior o el archivo solo está en el disco del usuario, que lo arrastre él al campo y tú continúas.
- **Un tutorial dice que sin master RouteNote puede rechazar o no dejar subir** (un tutorial): pregunta al usuario si el audio ya está masterizado.
- **No aparece el artista:** usa el botón de crear nuevo perfil; no lo crees en Spotify por tu cuenta.
- **No te deja elegir una fecha:** las fechas en gris no están permitidas; elige otra más adelante.
- **Sesión expirada:** vuelve al paso 2.
- **Pago/checkout:** si hay que pagar, **detente** y deja que el usuario pague. Nunca ingreses tarjetas.

## Éxito
Tras `Complete Release` el release aparece en la pestaña `In Review` de Distribution y, al aprobarse, en `Approved`.
Si RouteNote manda correo de confirmación, recuérdale revisarlo.

## Pendiente de validar con una cuenta real
Esto salió solo de tutoriales. Cuando alguien con cuenta corra el flujo con Chatmu Browser, confirma o corrige:
- Si `/rn/create_album` sin sesión redirige al login, y cómo se cambia el idioma de la web.
- Etiquetas de **Language** y **Album Title** en Album Details (no se vieron) y las opciones del select de `Explicit Content`.
- Si la portada acepta PNG, y si el audio FLAC admite 24 bits (la página solo dice 44.1 kHz).
- El texto completo del aviso de **licencia mecánica** para covers y qué tiendas quedan disponibles sin ella.
- Fecha mínima real que permite el selector, y cuál de `Pre Order Date` o `Sales Start Date` es la fecha de salida.
- Si `Track Mastering` (Dolby) cuesta, y si `Add Localisations` es obligatorio.
- Si `YouTube Content ID` viene marcada por defecto en cuentas nuevas.
- Procedimiento y requisitos para más de 15 pistas.
- Si, una vez enviado, los metadatos se pueden editar de verdad (el cuadro dice "no further changes", la página dice que sí con 30 días).
