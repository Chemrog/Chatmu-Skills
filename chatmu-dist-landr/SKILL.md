---
name: chatmu-dist-landr
description: >
  Distribuye un lanzamiento (single, EP o álbum) en LANDR usando el navegador
  del propio artista con la extensión Chatmu Browser. Úsala SIEMPRE que el
  usuario pida "subir mi canción a LANDR", "distribuir en LANDR", "lanzar
  mi sencillo", "publicar mi EP", "subir el master", o cuando ya tenga cuenta en
  LANDR y quiera hacer el release sin llenar formularios a mano, aunque no
  mencione la palabra "skill".
compatibility: claude.ai
category: ops
subcategory: distribution
shortDesc: >-
  Sube y publica un release en LANDR con el navegador del artista.
tags: [distribution, release, upload, distributor, spotify, apple-music, dsp, distribuir, lanzamiento, landr, global]
version: "1.1"
---

# LANDR — Distribución de un lanzamiento

**Tipo:** artist · **Región:** global · **API:** none · **Riesgo ToS:** medium

- Web: https://www.landr.com
- Login: https://app.landr.com
- Dashboard: https://app.landr.com
- **Lista de releases: https://app.landr.com/releases/list** (Distribution → My releases)
- Plan: suscripción. Varias opciones dependen del plan (ver "Según el plan"). **No prometas precios.**
- Notas: Distribución + mastering.
- Perfil de flujo: self_serve_upload
- Auth detectado: form
- URL final de login: https://app.landr.com
- Verificación: URL verificada.

## Estado del flujo (léelo antes de actuar)

La sección **Flujo** sale de **3 tutoriales de 2026 de canales distintos**, vistos por audio y por
capturas de pantalla. **Está de tutorial, sin probar con una cuenta propia.** Si la pantalla real no
coincide, **manda la pantalla** (`browser_screenshot` + `browser_read`) y sigue lo que ves, no esta página.

Fuentes:
1. JIGGY DISTRO, *How to Upload and Distribute Via Landr music Distribution company - a Single Song*, 2026-11-13 — https://www.youtube.com/watch?v=WElbY1b-QS4 (fecha confirmada: el reloj del sistema marca 11/13/2026; interfaz en inglés)
2. Xhema NC, *Cómo subir música a Spotify y otras plataformas con LANDR*, 2026-11-26 — https://www.youtube.com/watch?v=kNUIiCfTplo (interfaz en español; sin reloj visible, pero los años del formulario y los créditos dicen 2026 y el diseño es idéntico al de la fuente 1)
3. Production Expert, *How to Release Music With LANDR Distribution*, 2026-08-07 — https://www.youtube.com/watch?v=bT91jxOkJjA (grabado el lunes 3 de agosto según la barra de macOS; **muestra el diseño anterior**, con pasos laterales)

**Discrepancia de diseño:** las fuentes 1 y 2 (noviembre 2026) coinciden en el diseño **nuevo** (2 preguntas iniciales y
luego un formulario largo con panel de asistente). La fuente 3 (agosto) muestra un asistente con pasos laterales
(`Track information` → `Release information` → `Cover art` → `Release settings` → `Review`, botones `Next`, `Validate form`, `Submit`).
Esta página sigue el diseño nuevo; si ves el anterior, recorre los mismos datos en ese orden.

Se descartó un cuarto video (Orpheus Audio Academy, https://www.youtube.com/watch?v=DiYoQmey1Uc): figura como de 2026 pero sus capturas
muestran un calendario de octubre de 2024.

**✓** = la etiqueta se vio en una captura del video. Sin ✓ = solo se dijo en el audio: confírmala en pantalla.
Las etiquetas de abajo están en **inglés** (fuente 1); la cuenta de la fuente 2 salió en **español** y se anota la
traducción vista cuando existe. Cómo cambiar el idioma de la cuenta: Pendiente de validar.

## Regla de oro

Trabajas **en la sesión del propio artista**, con su permiso, **un release a la vez**.
Nunca tipos contraseñas ni datos de tarjeta. Nunca haces acciones masivas.
Cada clic que envíe, guarde, publique o pague **espera el Allow del usuario** en
la página (salvo que haya activado "Let the agent decide"). Si el usuario no está
presente para dar Allow, detente y pídeselo.

Además, en LANDR:
- **Nunca marques un extra de pago** ni una opción marcada **Upgrade / Actualizar** sin que el usuario lo pida con nombre.
- **Las casillas de derechos, de "Entiendo" y del resumen final son declaraciones legales del artista**
  (que tiene los derechos, que otorga permisos a LANDR, que no usa servicios de promoción fraudulentos, términos de servicio).
  No las marques tú: léele el texto y márcalas solo con su "sí" explícito.
- **Las declaraciones de IA se responden con la verdad** (ver paso 5). Si dudas, pregunta al usuario.
- **No subas un cover como si fuera original.** Si la canción la escribió otra persona, pregunta al usuario y no sigas por tu cuenta.

## Pre-flight (antes de abrir el navegador)

1. `browser_status`. Si no está conectado: dile "Conecta Chatmu Browser en Chrome
   (icono → Connect this browser)" y espera. No sigas sin navegador.
2. Reúne del usuario o del catálogo de Chatmu:
   - **Artista principal** (nombre exacto). Un tutorial muestra que, con su plan, solo se podía agregar **un** artista principal.
   - Cuántas canciones: el formulario acepta hasta 30 tracks y 2 horas ✓. No hay selector de Single/EP/Álbum visto: el número de tracks define el tipo.
   - Título del release y de cada track; si hay *featured artist*, remixer o versión de una canción existente.
   - Género principal y subgénero (opcional), idioma del título y de la letra.
   - **Propietario de la composición y de la grabación maestra** (nombre real o razón) y año de composición y de grabación.
   - ¿Ya se distribuyó antes? ¿Tiene sello propio? (el sello aparece marcado **Upgrade** ✓).
   - Productores, compositores originales y letristas (nombres reales); si el track tiene colaboradores.
   - Explicit / no explicit / clean, y si **hay IA** en música, voz, letra o producción, y si la **portada** se hizo con IA.
   - Tiendas y, si aplica, monetización en redes (el usuario decide).
   - Fecha: "lo antes posible" (de 2 a 7 días ✓) o fecha específica (14 días o más; en dos cuentas aparece como **Upgrade / Actualizar** ✓).
   - ISRC propio si la canción ya salió (un tutorial muestra la pregunta); si no, déjalo.
   - Audio **WAV** (un tutorial recomienda WAV de 48 kHz y 24 bits; otro convirtió un MP3 a WAV antes de subirlo). Otros formatos: Pendiente de validar.
   - Portada **JPG o PNG**, cuadrada 1:1, **mínimo 1500×1500 y máximo 6000×6000 px**, hasta **20 MB** ✓. Sin texto salvo nombres del artista y título, sin URLs ni QR, sin logos de redes, sin referencias a marcas, sin imágenes sin licencia y distinta a la de otro release ✓.
3. Verifica que audio y portada tengan **URL pública HTTPS en el almacenamiento de Chatmu**
   (`data.chatmu.io`, `*.chatmu.io` o R2) para `browser_upload`.

> **`browser_upload` ya no tiene tope de 10 MB.** Con Chatmu Browser 0.1.6 o más reciente, la
> extensión descarga el archivo y lo pasa a la página por partes, así que un WAV master grande
> sube bien **si está en el almacenamiento de Chatmu**. Si el archivo está solo en el disco del
> usuario, primero hay que subirlo a Chatmu (Chatmu Desktop lo hace solo; en la web, el usuario
> lo adjunta al chat y usas esa URL). Si la extensión es anterior, pide al usuario que arrastre
> el WAV al campo y sigues con el resto.

### Perfil: autoservicio

El artista sube su propio release. Sigue el flujo tal cual; si la pantalla cambia, prioriza las etiquetas visibles.

**Login:** correo y contraseña. El usuario entra; el agente espera.

## Flujo

El asistente tiene **2 preguntas iniciales** (`1 / 2` y `2 / 2` ✓) y después **una sola página larga** que se recorre
hacia abajo, con un panel **Release Assistant** ✓ a la derecha. Ese panel solo explica campos: **no rellena el formulario**
(el propio panel lo avisa ✓). Usa `browser_screenshot` al entrar y antes de cada sección.
Cada cambio se guarda solo (indicador "Guardado" ✓ en la cuenta en español).

### 1. Permisos y apertura
1. `browser_allow_sites` con `["https://www.landr.com", "https://app.landr.com"]`.
2. `browser_open` en `https://app.landr.com/releases/list`.

### 2. Detectar sesión (sin tocar contraseñas)
1. `browser_read`. Si ves "Sign in", "Log in", "Iniciar sesión", un campo de contraseña o la URL de login: **DETENTE**.
   Dile: "Inicia sesión tú en LANDR; cuando estés dentro, dime 'listo' y sigo." No escribas credenciales.
2. Al confirmar, `browser_open` otra vez en `https://app.landr.com/releases/list`. Debe verse **My releases** ✓ bajo **Distribution** ✓.

### 3. Crear el release y elegir artista
1. Botón **`Add release`** ✓ (menú desplegable) → **`New release`** (en español: "Nueva distribución" ✓). Las otras opciones del menú (importar un release existente) están fuera de esta skill.
2. Pregunta 1/2 ✓ **"Who are the primary artists on this release?"** (en español: "¿Quiénes son los artistas principales de esta distribución?") — campo **`Add artist...`** ✓ y la lista **"Last used"** ✓. Elige el artista existente; si no existe, créalo con el nombre exacto. Continúa con un artista.
3. Pregunta 2/2 ✓ **"What are we releasing today?"** — texto: *Add up to 30 tracks for a maximum length of 2 hours* ✓ y botón **`Add tracks`** ✓.

### 4. Subir el audio
1. `browser_upload` del WAV (URL del almacenamiento de Chatmu) al selector de **`Add tracks`**. Cada archivo muestra una barra de progreso con los MB subidos ✓; el botón de continuar queda desactivado mientras sube ✓.
2. Espera a que termine (`browser_wait`). Un tutorial dice que se puede seguir mientras sube; no lo des por hecho: **espera al final**.
3. Un tutorial dice que LANDR rellenó algunos datos solo después de la subida: **revisa cada campo**, no confíes en lo autorrellenado.

### 5. Datos del release y de cada track
`browser_read` antes de cada `browser_type`/`browser_select` porque **los refs cambian en cada lectura**.

**Bloque del release** — encabezado "Información de la distribución" (inglés: Release information):
- **Artistas primarios** ✓ / **Primary artists**; **Título de la distribución** ✓ y **Idioma del título** ✓.
- **"Esta distribución es una versión de una existente"** ✓ (casilla): solo si de verdad lo es (remix, versión pop de una balada…); pide versión y título de versión.
- **Genre** ✓ (`Choose...`) y **Subgenre (optional)** ✓ (español: Género, Subgénero (opcional)).
- **Composition owner** ✓ + **Year of composition** ✓; **Master recording owner** ✓ + **Year of recording** ✓. "Aparecerán en las tiendas" ✓: nombre exacto.
- **`This release has been distributed before`** ✓ (casilla) y **`I have a label`** ✓ con etiqueta **Upgrade**: no marcar el sello sin pedirlo el usuario.
- **Cover art** ✓: zona **"Drop your file or click to upload — PNG, JPG - Max 20MB"** ✓. Sube la portada. Hay un botón **`Make your cover`** ✓ (generador de portadas con IA de LANDR): no lo uses salvo petición del usuario.
- **"AI was used in the creation of this artwork"** ✓ (casilla): márcala si la portada se hizo o se cambió con IA generativa (el texto lo indica ✓). Si hay duda, pregunta.

**Un bloque por canción** (`01 …`, `02 …` ✓, con botón de reproducir y papelera):
- **Primary artists** ✓ y casilla **"Add featured artists or remixers to track title"** ✓ → **Featured artists (optional)** ✓ y **Remixers (optional)** ✓, cada uno con botón `Add`. Para un invitado, escribe el nombre; si LANDR no lo encuentra en tiendas, ofrece crearlo.
- **Producers** ✓ (escribe el nombre y Enter) y casilla **"This track has contributors"** ✓.
- Sección **Composition** ✓:
  - **"This track contains lyrics"** ✓ (casilla) → **Explicit content** ✓: `Not Explicit` / `Explicit` / `Clean (Censored) - if an explicit version has been released` (español: No explícito / Explícito / Edición limpiada); **Language of lyrics** ✓ (`Select a language`) y **Lyricists** ✓ (`Add`). Sin idioma o sin letrista la página marca error en rojo ("You must specify a lyrics language", "You must add a lyricist" ✓).
  - **Composition type** ✓ (por defecto `Original composition`) y **Original composers** ✓ (`Add`). Si la canción es un cover u otro tipo, **detente y pregunta al usuario**: ver tabla de opciones sensibles.
  - **Copyrights type** ✓ (`Choose` → `100% original`). Solo si es cierto.
  - **Proof of rights** ✓ (`Add`, sube un archivo): para licencias de samples, remixes o covers licenciados; el aviso verde **"Speeds up approval"** ✓ explica que LANDR escanea cada track y que material sin licencia puede retrasar o bloquear el release. El usuario decide qué documento adjuntar.
  - Casilla **"I confirm that I have all the necessary rights for the distribution of this track…"** ✓ (obligatoria, con asterisco): **declaración legal; solo con el "sí" explícito del usuario.**
- **AI declaration** ✓: casilla **"AI was used in the creation of this track"** ✓ con la nota "Tick this if generative AI contributed to the lyrics, music, vocals, instruments or production" ✓. **Nunca la dejes sin marcar para ahorrar pasos**; pregunta al usuario cómo se hizo la canción.
- **Preview clip start time** y **ISRC propio** (un tutorial muestra las preguntas "¿ya fue distribuida?", "¿tienes tu ISRC?", "¿preview específico?"): sin ✓, confirma en pantalla.
- **Dolby Atmos**: el texto de la pantalla de tracks dice que se agregan en la información del track ✓. No los toques sin que el usuario tenga esa mezcla.

### 6. Tiendas y opciones de lanzamiento
Sección de **tiendas** ✓ (casillas): Spotify, YouTube Music, Amazon Music, iHeartRadio, Pandora, Deezer (curado), Audiomack, Gracenote y "100+ otras tiendas importantes" ✓ (en la fuente 3 también Apple Music + iTunes + Shazam y Tidal). Dos tutoriales las muestran todas marcadas por defecto: **pregunta al usuario** si quiere alguna menos.

Sección **"Social Media Platforms and Fingerprinting Systems"** ✓ (etiqueta `Curated`; español: "Plataformas de redes sociales y sistemas de identificación de huellas dactilares"):
- casilla **"Quiero monetizar esta distribución"** ✓ con TikTok, Facebook & Instagram, YouTube Content ID y Audible Magic Identification ✓.
- **Déjala desmarcada** salvo petición del usuario. Un tutorial dice que no se puede entregar a estas plataformas si el track tiene contenido no exclusivo (samples). Un tutorial dice que hay que activar todas las casillas para poder continuar: Pendiente de validar con cuenta real.

**More options** ✓ (español: "Más acciones"):
- **When would you like your release to go live?** ✓ — `As soon as possible (usually within 2-7 days)` ✓ ("la prioridad de revisión depende de tu plan" ✓) o `Specific date (14 days from now or later)` ✓ con etiqueta **Upgrade / Actualizar** ✓. Para pitchear a listas de reproducción, el release debe estar al menos a 14 días ✓. Si la opción tiene Upgrade, **no pagues ni actualices**: avisa al usuario.
- **Country restrictions** ✓: casilla `Restrict my release to certain countries` con etiqueta **Upgrade** ✓. Déjala desmarcada.
- Aviso **"Beware of Fraudulent Promotion Services!"** ✓ con casilla **`I understand.`** ✓ (obligatoria): **declaración del usuario**; léele el texto (no usar servicios que prometen reproducciones o listas a cambio de dinero) y márcala solo con su "sí".

### 7. Revisión humana (obligatoria) y envío
1. Hay un contador rojo **"You have N issues to resolve"** ✓ con flechas para saltar entre errores. Resuélvelos uno a uno leyendo el mensaje exacto.
2. Con todo completo, botón **`Review`** ✓ (español: "Revisión") arriba a la derecha y al final de la página.
3. Se abre un resumen (español: **"¡Todo se ve bien! — Estás listo para enviar tu distribución"** ✓) con portada, título, artista, año, número de pistas, duración, líneas © y ℗ ✓ y **cuatro casillas** ✓ que el usuario debe confirmar: (a) tiene todos los derechos para que LANDR distribuya de manera no exclusiva sus grabaciones y metadatos, (b) otorga a LANDR los derechos necesarios, (c) es responsable de pagar a quien corresponda una parte de lo cobrado (excepto covers), (d) leyó y aceptó los Términos de Servicio. Botones `Enviar mi distribución` / `Lo haré más tarde` en español ✓; el texto en inglés no se vio: Pendiente de validar.
4. `browser_screenshot` + `browser_read` de ese resumen. Resume al usuario en 5 líneas: título, artista, tracks, fecha, tiendas y si dejaste marcada la monetización en redes (por defecto no).
5. Pregunta "¿Lo envío así?" y espera un sí explícito. **Las cuatro casillas son declaraciones del usuario**: léelas y márcalas solo con su "sí".
6. **El botón de envío es el envío definitivo.** Avisa antes: "Voy a enviar el release; te va a pedir Allow en la página." Si dice que no, no reintentes.
7. Al terminar sale **"Your release has been submitted!"** ✓ (español: "¡Tu distribución fue enviada!" ✓) con una lista de estados: `Build your release` → `Submit for review` → `LANDR specialists reviewing` → `Processed by stores` → `Live in stores` ✓. URL termina en `/step-complete`.

### 8. Cierre
- Reporta: título, artista, fecha elegida y "enviado a LANDR, en revisión".
- Qué sigue: en **My releases** el release aparece con la etiqueta **IN REVIEW** ✓ y su UPC. La página dice que LANDR avisará por **correo** si hay algo con derechos, samples o registros ✓ (recuérdale revisarlo). Los tutoriales dicen que la aprobación tarda de 2 a 7 días (coincide con el texto de la pantalla ✓); un tutorial cita que un usuario con historial lo vio salir antes: no lo prometas.
- Un release sin terminar queda como **DRAFT** ✓ con botón **`Finish release`** ✓.

## Opciones sensibles (no marcar sin petición expresa)

| Opción | Qué es |
|---|---|
| `I have a label` ✓ (Upgrade) | Sello propio. Marcada Upgrade: depende del plan. |
| `Specific date (14 days from now or later)` ✓ (Upgrade) | Fecha de lanzamiento elegida; necesaria para pitchear a listas. Depende del plan. |
| `Restrict my release to certain countries` ✓ (Upgrade) | Restricción por país. Depende del plan. |
| Más de un artista principal | Un tutorial vio que su plan solo permitía uno. |
| `Make your cover` ✓ | Generador de portadas con IA de LANDR. No usarlo sin petición. |
| Monetización en redes ("Quiero monetizar esta distribución") ✓ | TikTok, Facebook & Instagram, YouTube Content ID, Audible Magic. No hay cobro visto; el usuario decide. |
| Cover / licencia de cover | Opción en *Composition type*. Los tutoriales hablan de una licencia a través de LANDR con cargo: **Pendiente de validar** qué pide y cuánto. No marcar. |
| Proof of rights ✓ | Documento que sube el usuario; no lo inventes. |

Los precios cambian por plan y región: no cites cifras.

## Después del envío (opcional, a petición del usuario)

- **Seguimiento**: Distribution → My releases (`/releases/list`); filtros `All statuses` y `All artists` ✓.
- **Importar releases ya publicados** desde otro distribuidor o desde Spotify/Apple Music existe como herramienta aparte (Production Expert y otro tutorial la mencionan): fuera de esta skill, Pendiente de validar.
- **Promoción**: botón `Promociona mi música` / `Promote my music` ✓ de la pantalla final; no es parte del envío.
- **Pitch a listas**: se hace en Spotify for Artists, no en LANDR.
- **Pagos y regalías**: un tutorial dice que las ganancias aparecen unos 90 días después del lanzamiento y se retiran por PayPal o transferencia: un solo tutorial, Pendiente de validar.

## Troubleshooting
- **La página cambió:** vuelve a `browser_read` y `browser_screenshot`; no uses refs viejos.
- **Ves el asistente con pasos laterales** (Track information, Release information…): es el diseño anterior; sigue los mismos datos en ese orden y usa `Next` / `Submit`.
- **No encuentras un botón:** `browser_screenshot`, `browser_scroll` y `browser_read` otra vez.
- **"You have N issues to resolve":** abre las flechas del contador y corrige solo el campo que marca.
- **El audio no sube o se queda cargando:** confirma que la URL esté en el almacenamiento de Chatmu y que Chatmu Browser sea 0.1.6 o más reciente; si es anterior o el archivo solo está en el disco del usuario, que lo arrastre él al campo.
- **Error de portada:** revisa la lista de requisitos de la pantalla (1:1, entre 1500 y 6000 px, JPG/PNG, hasta 20 MB, sin texto ajeno ni logos).
- **Opción con Upgrade/Actualizar:** deténte y avisa al usuario; no pagues.
- **Etiquetas en español:** las traducciones vistas están en este documento; si ves otro idioma, busca por significado.
- **Sesión expirada:** vuelve al paso 2.
- **Pago/checkout:** si hay que pagar, **detente** y deja que el usuario pague. Nunca ingreses tarjetas.

## Éxito
Aparece "Your release has been submitted!" (o "¡Tu distribución fue enviada!") y el release queda **IN REVIEW** en My releases.
Si LANDR manda correo de confirmación, recuérdale revisarlo.

## Pendiente de validar con una cuenta real
Esto salió solo de tutoriales. Cuando alguien con cuenta corra el flujo con Chatmu Browser, confirma o corrige:
formatos de audio aceptados además de WAV (FLAC, AIFF), autorrelleno tras subir el audio, si hace falta activar las casillas
de monetización para continuar, el texto en inglés del resumen final y de sus cuatro casillas, qué piden los covers y si tienen cargo,
el campo de ISRC propio y el de *Preview clip start time*, cómo cambiar el idioma de la cuenta, y cuándo se muestran las opciones Upgrade.
