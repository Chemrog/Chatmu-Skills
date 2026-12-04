---
name: chatmu-dist-toolost
description: >
  Distribuye un lanzamiento (single, EP o álbum) en Too Lost usando el navegador
  del propio artista con la extensión Chatmu Browser. Úsala SIEMPRE que el
  usuario pida "subir mi canción a Too Lost", "distribuir en Too Lost", "lanzar
  mi sencillo", "publicar mi EP", "subir el master", o cuando ya tenga cuenta en
  Too Lost y quiera hacer el release sin llenar formularios a mano, aunque no
  mencione la palabra "skill".
compatibility: claude.ai
category: ops
subcategory: distribution
shortDesc: >-
  Sube y publica un release en Too Lost con el navegador del artista.
tags: [distribution, release, upload, distributor, spotify, apple-music, dsp, distribuir, lanzamiento, toolost, global]
version: "1.1"
---

# Too Lost — Distribución de un lanzamiento

**Tipo:** both · **Región:** global · **API:** enterprise · **Riesgo ToS:** medium

- Web: https://toolost.com
- Login: https://toolost.com/login
- Dashboard: https://toolost.com/user-portal
- Precio/plan: suscripción anual. Según un tutorial, el plan decide cuántos artistas puedes tener (uno o ilimitados). Cambia por plan y región: **no prometas un precio**.
- Notas: Tiene white-label/enterprise.
- Perfil de flujo: api_preferred
- Auth detectado: google
- URL final de login: https://toolost.com/login
- Verificación: URL verificada. Los tutoriales solo muestran la interfaz web, no la API.

## Estado del flujo (léelo antes de actuar)

La sección **Flujo** sale de **3 canales distintos de 2026** (un tutorial de subida completo, un recorrido por el panel
y dos videos oficiales de Too Lost sobre covers y splits), vistos por audio y por capturas de pantalla.
**Es de tutorial, sin probar con una cuenta propia.** Si la pantalla real no coincide, **manda la pantalla**
(`browser_screenshot` + `browser_read`) y sigue lo que ves, no esta página.

Fuentes:
1. AI Music Foreman, *Too Lost вместо DistroKid: как выпустить трек с нуля?* (en ruso, subida completa de un single), 2026-08-12 — https://www.youtube.com/watch?v=sq8Quxbl8Qc
2. MuzeVaib, *Too Lost Music Distribution — Unlimited Releases, Keep 100% Rights | Full Demo* (en hindi, cuenta demo; solo los últimos 2 minutos muestran la subida), 2026-08-23 — https://www.youtube.com/watch?v=bkLTk3FY-E8
3. Too Lost (canal oficial), *How To Release a Cover Song*, 2026-09-15 — https://www.youtube.com/watch?v=FtADJDEX8mM
4. Too Lost (canal oficial), *How To Create A Royalty Split on Too Lost*, 2026-02-23 — https://www.youtube.com/watch?v=TWvF6MkMDxY

**✓** = la etiqueta se vio en una captura del video. Sin ✓ = solo se dijo en el audio: confírmala en pantalla.
Las etiquetas están en **inglés**. Si la cuenta del usuario sale en otro idioma, busca por significado
(la fuente 2 usa una cuenta demo; las demás, cuentas reales o de prueba en inglés). Estas pantallas parecen
ser la versión nueva del portal: si ves un formulario distinto, manda captura y no uses esta página.

## Regla de oro

Trabajas **en la sesión del propio artista**, con su permiso, **un release a la vez**.
Nunca tipos contraseñas ni datos de tarjeta. Nunca haces acciones masivas.
Cada clic que envíe, guarde, publique o pague **espera el Allow del usuario** en
la página (salvo que haya activado "Let the agent decide"). Si el usuario no está
presente para dar Allow, detente y pídeselo.

Además, en Too Lost:
- **Nunca actives un servicio extra** de la sección *Additional Delivery* (ver tabla "Servicios opcionales") sin que el usuario lo pida con nombre. Revisa que todos estén apagados antes de publicar: en una de las cuentas de los videos algunos salían ya encendidos.
- **No uses los generadores de portada (Gemini, DALL-E)** del paso Artwork salvo que el usuario lo pida: sube su archivo.
- **La casilla "AI-assisted content" se responde con la verdad** (ver paso 5). Si dudas, pregunta al usuario.
- **No marques declaraciones legales** (derechos, licencias) por el usuario: léele el texto y márcalas solo con su "sí" explícito.
- **Un cover requiere licencia antes de publicar** (ver "Covers"). No subas un cover como si fuera original.

## Pre-flight (antes de abrir el navegador)

1. `browser_status`. Si no está conectado: dile "Conecta Chatmu Browser en Chrome
   (icono → Connect this browser)" y espera. No sigas sin navegador.
2. Reúne del usuario o del catálogo de Chatmu:
   - Artista principal (nombre exacto). Si ya existe en Spotify o Apple Music, pide el **enlace de su perfil** en cada una (la pantalla de crear artista los pide).
   - **Cuántas canciones**: la pantalla de tipo de release dice Single 1–3 tracks, EP 4–6 tracks, Album 6+ tracks, Compilation (varios artistas) ✓.
   - Título del release y de cada track; *version line* si aplica (remix, extended…).
   - Género principal (obligatorio) y secundario (opcional), y idioma.
   - Fecha de lanzamiento. La página muestra un aviso de subir con al menos **2 semanas** de antelación ✓ (texto parcial), mientras el panel lateral dice **7 días** ✓. Valor más seguro: **14 días**. El selector bloquea las fechas pasadas.
   - **Sello** (campo *Record Label Name*, obligatorio ✓): texto libre; puede ser el nombre del artista, el real o una entidad legal, sin enlaces ni lenguaje explícito ✓. Un tutorial recomienda usar siempre el mismo nombre para ese artista (un tutorial).
   - **Líneas ©/℗**: año + titular para cada una (*C-Line* y *P-Line*, obligatorias ✓). Un tutorial usa el año actual y el sello como titular.
   - **Nombre real de cada compositor** y su rol (al menos un *composer* por canción ✓).
   - UPC e ISRC: **opcionales**. Si no hay, se asignan solos (el UPC lo dice la propia página ✓); solo se rellenan si el release ya salió en otro distribuidor.
   - Letra (si el track no es instrumental ✓), y si es **explícito** o tiene versión limpia.
   - **Si hay música, voz o letra generada por IA** (ver paso 5).
   - Audio: la página acepta **WAV, MP3, M4A, AIFF y FLAC** ✓; WAV es lo recomendado ✓.
   - Portada **cuadrada**, JPG, PNG o TIFF ✓, RGB ✓, sin desenfoques ni bordes irregulares ✓, sin redes sociales ni URLs, y el texto debe coincidir con título y artista ✓. Medidas: el panel dice **mínimo 3000×3000**, recomendado 3000 y máximo 5000 px, menos de 36 MB ✓; el cuadro de subida de otra cuenta decía mín. 1500 px y máx. 35 MB ✓. Valor más seguro: **3000×3000 px y menos de 35 MB**. La portada se revisa a mano antes de publicar ✓.
3. Verifica que audio y portada tengan **URL pública HTTPS en el almacenamiento de Chatmu**
   (`data.chatmu.io`, `*.chatmu.io` o R2) para `browser_upload`.

> **`browser_upload` ya no tiene tope de 10 MB.** Con Chatmu Browser 0.1.6 o más reciente, la
> extensión descarga el archivo y lo pasa a la página por partes, así que un WAV master grande
> sube bien **si está en el almacenamiento de Chatmu**. Si el archivo está solo en el disco del
> usuario, primero hay que subirlo a Chatmu (Chatmu Desktop lo hace solo; en la web, el usuario
> lo adjunta al chat y usas esa URL). Si la extensión es anterior, pide al usuario que arrastre
> el WAV al campo y sigues con el resto.

### Perfil: API primero

Too Lost tiene API (enterprise). Si el usuario es cliente/partner con credenciales de API, úsala en vez de la UI. Si solo tiene cuenta web, sigue el flujo de UI de abajo (es lo único que muestran los tutoriales).

**Login:** el usuario entra (correo o Google); el agente espera.

## Flujo

El release se arma dentro de un **asistente con cuatro pasos** en la barra izquierda ✓:
**Basic Information → Artwork → Release Information → Manage Tracks**. Abajo a la izquierda hay un panel de
*issues* (lo que falta), y los botones **Preview Release**, **Save Changes** y **Publish** ✓. Usa `browser_screenshot`
al entrar y antes de cada paso: ahí se ven botones que el HTML no etiqueta.

### 1. Permisos y apertura
1. `browser_allow_sites` con `["https://toolost.com", "https://toolost.com/login", "https://toolost.com/user-portal"]`
   (máx. 20). Pide al usuario que apruebe en Chrome.
2. `browser_open` en `https://toolost.com/user-portal`.

### 2. Detectar sesión (sin tocar contraseñas)
1. `browser_read`.
2. Si ves "Sign in", "Log in", "Iniciar sesión", un campo `password` o la URL de
   login: **DETENTE**. Dile: "Inicia sesión tú en Too Lost; cuando estés dentro,
   dime 'listo' y sigo." No escribas credenciales.
3. Cuando confirme, `browser_read` otra vez. Si ya está el dashboard, continúa. El menú izquierdo trae
   **Dashboard, Releases, Wallet, Sales, Analytics, Reports, Insights, Audience, Royalty Splits, Greenlist, Blocklist,
   Profile Defender, Release Links, Preview Links, Priority Pitch** ✓, más *Show More*, *Settings, Preferences, Billing, Notifications, Support*.

### 3. Crear el release (Basic Information)
1. Entra a **Releases** ✓ y haz clic en la opción de crear uno nuevo (un tutorial dice *Create New*). Si pregunta el formato, elige **Audio** (un tutorial); después sigue **Continue**.
2. Ventana **"Select release type"** (STEP 1) ✓: tarjetas **Album**, **EP**, **Single**, **Compilation**. Elige según el número de pistas y pulsa **Continue**.
3. Ventana **"Name your release"** (STEP 2) ✓: escribe el título y **Continue**.
4. Selecciona el artista de la lista. Si es nuevo, ventana **"Create an artist"** ✓ con **Artist Name**, **Primary Genre**, **Language**,
   y por cada tienda (**Spotify**, **Apple Music**) un selector **Existing / New** ✓. Con *Existing* pide el enlace del perfil; con *New* se crea un
   perfil nuevo en esa tienda. Cierra con **Create Artist** ✓.

### 4. Artwork
Pantalla con tres tarjetas ✓: **Upload Artwork** (JPG, PNG o TIFF), **Gemini** y **DALL-E** (generadores; no los uses sin permiso).
1. Haz clic en **Upload Artwork**; se abre un cuadro **"Upload artwork"** ✓ con "Drop files here or browse files".
2. `browser_upload` con la URL pública de la portada. Espera la vista previa.
3. Hay una sección opcional **Apple Motion Art** ✓ (animación ProRes solo para Apple Music, botón **Upload Motion Art**): déjala vacía.
4. **Continue** ✓.

### 5. Release Information
Una página larga con índice lateral ✓ (Release Date, Genre, Language, Label, Copyright Line, Stores / Services, Additional Delivery, Optional Information).
Cada sección muestra un punto verde (completa) o rojo (falta). Haz `browser_read` antes de cada campo porque **los refs cambian**.
- **Release Date** ✓: selector de calendario con **Cancel** / **OK**. Ver pre-flight para el margen.
- **Genre** ✓: **Primary Genre** (obligatorio) y **Secondary Genre** (opcional; la página dice "Only a primary genre is required").
- **Language** ✓: idioma principal del release (de la letra; los instrumentales tienen su casilla en el track).
- **Label** ✓: **Record Label Name** (obligatorio).
- **Copyright Line** ✓: **Year** + **C-Line** y **Year** + **P-Line** (obligatorias; el año sale rellenado con el actual).
- **Stores / Services** ✓: interruptor **Manually select Stores/Services**. Apagado = se entrega a todas las tiendas disponibles. Pregunta al usuario si quiere quitar alguna. Un tutorial no lo recomienda tocar.
- **Additional Delivery** ✓: servicios opcionales (ver tabla). Revisa que todos queden apagados salvo petición expresa.
- **Optional Information** ✓: **Version line**, **Licensing type** (por defecto *Copyright*; la otra opción es Creative Commons ✓), **UPC code** (interruptor; apagado = se asigna uno solo ✓), **Territories** (interruptor *Manually select territories*; por defecto, en todo el mundo ✓).
- Cierra con **Continue** (abajo).

### 6. Manage Tracks
1. Pantalla **"Upload tracks"** ✓: "Click to browse audio files from your device" o **select from existing tracks** (catálogo ya subido). Con pistas ya cargadas aparecen los botones **Select existing** y **Upload**.
2. `browser_upload` del audio. El cuadro "Upload tracks" muestra el nombre, el progreso en porcentaje y la nota "Select audio files, then press Upload to encode and add them to your release" ✓. Espera a que termine (`browser_wait`).
3. La pista aparece numerada con un punto naranja (faltan datos) y un botón **Edit** ✓. Ábrelo: es un editor por pista con cuatro pestañas ✓ **Information, Participants, Audio, Lyrics** y el botón **Done** arriba a la derecha.

   **Information** ✓
   - **Track name** (sin artista, sin años ni emojis; la versión va en **Version Line**).
   - **AI-assisted content** ✓: interruptor con el texto "This track uses AI-generated or AI-assisted elements". **Enciéndelo si la canción tiene música, voz o letra hechas con IA.** Un tutorial insiste en declararlo siempre (dice que si no, pueden quitarte la monetización o la cuenta) (un tutorial). **Nunca lo dejes apagado para ahorrar pasos.** Si el usuario no sabe, pregúntale cómo se hizo.
   - **TikTok start time** ✓ (interruptor): punto de inicio del clip en TikTok. Opcional.
   - **Language** ✓ (selector) y casilla **No lyrics / instrumental** ✓ (al marcarla, la pestaña de letra queda inactiva).
   - **Assign ISRC code** y **Assign ISWC code** ✓ (interruptores): déjalos apagados en canciones nuevas; solo se usan si el track ya salió en otro distribuidor.

   **Participants** ✓: subpestañas **Artist Roles, Writer Roles, Credits**.
   - En **Writer Roles** la página avisa "A role must be assigned to each writer" y "A composer credit is required" ✓. Botón **Add new**: nombre y apellido reales y rol (**composer** como mínimo; un tutorial no agrega nada en *Credits*).
   - **Artist Roles**: ya viene el artista del release; asigna sus roles.

   **Audio** ✓ (todo opcional): **Instrumental** (subir versión instrumental), **Dolby Atmos** (audio espacial) y **Apple Digital Master** (pide el correo de la casa de mastering). Déjalo vacío.

   **Lyrics** ✓: interruptores **Contains explicit content** y **Clean version**, y el cuadro **Lyrics**. Pega la letra sin etiquetas de estructura como "Chorus" o "Verse 1" (un tutorial). **Clean version** se enciende solo si el release es la versión editada de una canción con groserías (un tutorial).
4. Pulsa **Done** y repite con cada pista. La pista queda con un check verde cuando está completa ✓.
5. Cuando el panel de *issues* diga **"No issues detected"** ✓, el release está listo. Si dice p. ej. "Release Format: Add more tracks or change the format" ✓, el número de pistas no coincide con el tipo elegido.

### 7. Revisión humana (obligatoria) y envío
1. Pulsa **Preview Release** ✓ y haz `browser_screenshot` + `browser_read`: confirma portada, pista, sello y líneas ©/℗.
2. Resume al usuario en 5 líneas: título, artista, tracks, fecha, tiendas y servicios extra encendidos (deben ser ninguno).
3. Pregunta: "¿Lo envío así?" y espera un sí explícito.
4. **`Publish` es el envío** ✓ (botón violeta abajo a la izquierda). Avisa antes: "Voy a enviar el release; te va a pedir Allow en la página." Si dice que no, no reintentes: pregunta qué corregir.
5. **Save Changes** guarda un borrador sin enviar: úsalo si el usuario quiere parar a mitad.
6. Después de **Publish** puede aparecer una petición de documentos si la canción es de IA (un tutorial cuenta que subió capturas de su plan de la herramienta de generación). **Pendiente de validar**; si aparece, pídele los archivos al usuario y no inventes nada.

### 8. Cierre
- Reporta: título, artista, fecha y "enviado a Too Lost".
- Qué sigue (de los tutoriales): un tutorial dice que el release se ve en Spotify, Apple Music y YouTube Music en **uno o dos días** (un tutorial); la página muestra que Too Lost revisa la portada a mano ✓, así que puede pedir correcciones. Para ver el estado, entra a **Releases**.
- Recuérdale revisar el correo de confirmación.

## Servicios opcionales (Additional Delivery): no activar sin petición expresa

Cada uno puede exigir derechos o configuración extra de la cuenta ✓. No se vieron cobros en pantalla, pero **trátalos como posible costo o compromiso de derechos**.

| Servicio | Qué es (texto de la página ✓) |
|---|---|
| YouTube Content ID | Monetiza y protege la música en YouTube; **requiere derechos 100 % exclusivos**. |
| Meta Rights Manager | Protección por huella digital en Facebook e Instagram. |
| SoundCloud Monetization | Streaming monetizado y protección de copyright en SoundCloud. Un tutorial recomienda no activarlo en música de IA (un tutorial). |
| SoundExchange | Cobra regalías de ejecución digital de grabaciones en EE. UU.; Too Lost solo cobra la parte de *Rights Owner* y el artista debe cobrar la suya en SX Direct. Un tutorial lo ve opcional, solo para música con alcance en EE. UU. (un tutorial). |
| Beatport | Tienda para DJs; sale deshabilitada si el género o idioma no es compatible ✓. |
| Tracklib | Permite que productores hagan sample y limpien tu música. |
| Hook | Pago cuando otros creadores usan tu música en remixes. |
| LyricFind | Licencias y sincronización de letras; sale deshabilitado si ninguna pista tiene letra ✓. |

Hay más servicios debajo en la lista (no se vieron todos): léelos antes de continuar. No cites cifras.

## Covers

Un cover es una grabación nueva de una canción ya publicada por otro artista, con **la misma letra y el mismo arreglo**
(si cambia, se considera sample) (canal oficial de Too Lost, 2026-09-15). Too Lost tiene un programa de **licencia de covers**:
1. En el menú, abre la pestaña **Cover Song licensing** ✓ (suele estar tras *Show More*).
2. **New License**. Llena **Title of your album or single**, **Album artist (you or your group)**, **Status of the release** (selector; por ejemplo "Completed"),
   **Release Date**, **Original song title** y **Original recording artist** ✓. Hay también **Select from catalog instead** ✓.
3. Espera la aprobación (el video dice que tarda de uno a dos días) y **no publiques el cover antes de tenerla**. La licencia tiene un cargo único: no cites cifra.
4. Si más adelante lo subes en otro single o álbum, se puede reusar la misma licencia, adjuntándola en las notas del release.
Es un pago del usuario: **nunca lo hagas tú**.

## Después del envío (opcional, a petición del usuario)

- **Royalty splits** ✓: menú **Royalty Splits**. Pestañas **Splits I Created** y **Splits Created That Include Me** ✓. Botón **New Royalty Split** arriba a la derecha:
  elige el release (solo salen los ya aceptados o entregados) y la pista; pone tu porcentaje; **Add new payee** con **Email** y **Share Percentage**;
  el total debe sumar **100** y la página calcula tu parte sola; **Submit** ✓. Si el correo no tiene cuenta de Too Lost, recibe una invitación; si ya existe, se muestra su ícono y nombre.
  Si ya hay un split para la pista, no se puede agregar otro: hay que **terminar** el actual y crear uno nuevo. Cada colaborador debe aceptar el suyo.
  Esto compromete dinero de terceros: pide el "sí" del usuario con la lista de correos y porcentajes antes de **Submit**.
- **Release Links** y **Preview Links** (menú izquierdo ✓): enlaces para compartir el release.

## Requisitos de archivo
Audio: WAV (recomendado), MP3, M4A, AIFF o FLAC. Portada: cuadrada, JPG/PNG/TIFF, RGB, 3000×3000 px (máximo 5000), menos de 35 MB.

## Troubleshooting
- **La página cambió:** vuelve a `browser_read` y `browser_screenshot`; no uses refs viejos.
- **No encuentras un botón:** `browser_screenshot` (ahí se ven los que el HTML no etiqueta), `browser_scroll` y `browser_read` otra vez. El menú tiene entradas ocultas tras *Show More*.
- **El panel dice "N issues":** ábrelo (el desplegable naranja): lista qué falta (p. ej. *Release Format*, *Artwork*, *Label Name*, *C & P Line*, *Track Metadata*). Corrige solo eso.
- **"Label name is required" o "Invalid copyright line(s)":** llena **Record Label Name**, **C-Line** y **P-Line** ✓.
- **"A composer credit is required":** agrega un escritor con rol composer en **Participants → Writer Roles** ✓.
- **La portada no pasa:** revisa que sea cuadrada, RGB y de 3000×3000 px o más, sin URLs ni redes.
- **Error de metadata:** lee el mensaje exacto y corrige solo ese campo.
- **Sesión expirada:** vuelve al paso 2.
- **El WAV no sube:** confirma que la URL esté en el almacenamiento de Chatmu (`data.chatmu.io`, `*.chatmu.io` o R2) y que Chatmu Browser sea 0.1.6 o más reciente; si es anterior o el archivo solo está en el disco del usuario, que lo arrastre él al campo y tú continúas. Si la subida se queda a medias, el cuadro tiene botones de pausa y cancelar ✓.
- **Pago/checkout:** si hay que pagar (plan, licencia de cover…), **detente** y deja que el usuario pague. Nunca ingreses tarjetas.

## Éxito
Tras **Publish**, el release aparece en **Releases** como enviado o en revisión. Si Too Lost manda correo de
confirmación, recuérdale revisarlo.

## Pendiente de validar con una cuenta real
Esto salió solo de tutoriales (uno de ellos con cuenta demo). Cuando alguien con cuenta corra el flujo con Chatmu Browser, confirma o corrige:
el botón exacto para crear un release y la pantalla de formato **Audio** (solo se oyó en un tutorial), la selección de artista cuando ya hay varios,
el margen mínimo de fecha (2 semanas vs. 7 días), las medidas de portada (3000 vs. 1500 px; 35 vs. 36 MB),
qué servicios de **Additional Delivery** vienen encendidos por defecto (en un video salían ya encendidos YouTube Content ID y Meta Rights Manager),
la lista completa de servicios, el estado del release tras **Publish** (mensaje exacto de confirmación), si pide documentos para música de IA,
las declaraciones legales finales (no se vio ninguna casilla), y el nombre exacto de la pestaña de licencias de covers dentro de *Show More*.
