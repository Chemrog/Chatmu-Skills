---
name: chatmu-dist-ditto
description: >
  Distribuye un lanzamiento (single, EP o álbum) en Ditto Music usando el navegador
  del propio artista con la extensión Chatmu Browser. Úsala SIEMPRE que el
  usuario pida "subir mi canción a Ditto Music", "distribuir en Ditto Music", "lanzar
  mi sencillo", "publicar mi EP", "subir el master", o cuando ya tenga cuenta en
  Ditto Music y quiera hacer el release sin llenar formularios a mano, aunque no
  mencione la palabra "skill".
compatibility: claude.ai
category: ops
subcategory: distribution
shortDesc: >-
  Sube y publica un release en Ditto Music con el navegador del artista.
tags: [distribution, release, upload, distributor, spotify, apple-music, dsp, distribuir, lanzamiento, ditto, global]
version: "1.1"
---

# Ditto Music — Distribución de un lanzamiento

**Tipo:** both · **Región:** global · **API:** none · **Riesgo ToS:** medium

- Web: https://dittomusic.com
- Login: https://dittomusic.com/login (redirige a https://login.dittomusic.com/en/)
- Dashboard: https://dashboard.dittomusic.com (dirección vista en las capturas de los tutoriales)
- **Constructor de release (Release Builder):** `https://dashboard.dittomusic.com/releases/<id>/music/builder/<paso>`, con paso 1 a 5. Se entra por el botón **Create Release** del dashboard; no hay URL fija de "nuevo release".
- Precio/plan: suscripción anual por artista (hay planes por número de artistas). Los planes y los extras cambian por región y moneda: **no prometas un precio**.
- Notas: Reportes de pagos lentos/takedowns; revisar ToS.
- Perfil de flujo: self_serve_upload
- Auth detectado: password+email+google+apple
- URL final de login: https://login.dittomusic.com/en/
- Verificación: URL verificada; el dominio `dashboard.dittomusic.com` y el constructor de 5 pasos se ven en las capturas de 3 tutoriales de 2026. No se ha probado con cuenta propia.

## Estado del flujo (léelo antes de actuar)

La sección **Flujo** sale de **3 tutoriales de 2026 de canales distintos**, vistos por audio y por
capturas de pantalla. **Es de tutorial, sin probar con una cuenta propia.** Si la pantalla real no
coincide, **manda la pantalla** (`browser_screenshot` + `browser_read`) y sigue lo que ves, no esta página.

Fuentes (la interfaz de los tres tiene el mismo constructor de 5 pasos: Upload, Details, Schedule, Stores, Review):
1. Ditto Music (canal oficial), *How to Release Music with Ditto Music (Step-by-Step Distribution Guide)*, 2026-04-01 — https://www.youtube.com/watch?v=LWm0uOwa0uw (capturas con calendario de marzo de 2026)
2. Sir Gamma, *Ditto Music Tutorial: Everything You Need to Know*, 2026-07-06 — https://www.youtube.com/watch?v=QTuKLv353lI (narrado en hindi; calendario de abril de 2026; cuenta con interfaz en inglés)
3. Sultan Nation, *Ditto Music - The Best Music Distribution 2026*, 2026-07-28 — https://www.youtube.com/watch?v=XVSCeGt2Yxs (narrado en hindi; fecha de release de agosto de 2026 en la pantalla de revisión)

**Descartado a propósito:** un video de JIGGY DISTRO subido en 2026-11 muestra en pantalla un reloj de Windows de **26/02/2025** y un constructor
antiguo (pasos Details, Tracks, Schedule, Stores, Review; con otra pantalla de pistas). No se usó. Si ves esos pasos en la cuenta real, es una versión vieja.

**✓** = la etiqueta se vio en una captura de video. Sin ✓ = solo se dijo en el audio: confírmala en pantalla.
Las etiquetas están en **inglés**. Si la cuenta sale en otro idioma, no se vio en los tutoriales cómo cambiarlo (pendiente de validar): busca por significado.

## Regla de oro

Trabajas **en la sesión del propio artista**, con su permiso, **un release a la vez**.
Nunca tipos contraseñas ni datos de tarjeta. Nunca haces acciones masivas.
Cada clic que envíe, guarde, publique o pague **espera el Allow del usuario** en
la página (salvo que haya activado "Let the agent decide"). Si el usuario no está
presente para dar Allow, detente y pídeselo.

Además, en Ditto Music:
- **Nunca marques un extra de pago** (ver tabla "Cobros opcionales") sin que el usuario lo pida con nombre.
- **Los acuerdos y casillas legales** (aviso de licencia/samples, **YouTube Content ID Policy Agreement**, términos) son declaraciones del artista. No las marques ni pulses "I Understand"/"I Agree" tú: léele el texto y avanza solo con su "sí" explícito.
- **Música con IA:** el acuerdo de Content ID incluye la frase *"This release does not contain AI-generated content."* ✓ Si el release tiene música, voz o letra generada por IA, **no** se puede aceptar ese acuerdo con honestidad: deja **YouTube Content ID & Shorts** sin activar y díselo al usuario. Nunca marques esa casilla para ahorrar pasos.
- **Pagos:** si al final aparece un cobro, **detente** y deja que el usuario pague.

## Pre-flight (antes de abrir el navegador)

1. `browser_status`. Si no está conectado: dile "Conecta Chatmu Browser en Chrome
   (icono → Connect this browser)" y espera. No sigas sin navegador.
2. Reúne del usuario o del catálogo de Chatmu:
   - **Plan de Ditto activo** y artista dado de alta: el selector de artistas pide al menos un **Plan Artist** (ver paso 5). Si es un artista nuevo, hay que crearlo ahí.
   - Artista principal (nombre exacto como debe salir). Si ya tiene música en Spotify o Apple Music, su **enlace/ID de artista** (la página lo pide en "Add New Artist").
   - Tipo: single (una pista) o EP/álbum (varias pistas). Lo decide el número de pistas que subas.
   - Título del release (se escribe tal cual debe verse en las tiendas: mayúsculas y puntuación; un tutorial cuenta que corregir un solo carácter después exigió pedir ayuda a Ditto) y título de cada pista; *Track Mix Version* si es una versión distinta (radio edit, clean…).
   - Género principal y secundario (opcional), idioma de la letra.
   - Fecha de lanzamiento. El constructor ofrece **Standard Distro (10 días o más)** ✓; los tutoriales recomiendan ~4 semanas de antelación (uno lo dice, el oficial). El calendario marca con un punto los días que solo se pueden con **Priority Distro** (de pago).
   - Sello: el desplegable **Record Label** trae por defecto *Independent* ✓; si no hay sello, déjalo así.
   - **Titulares de © y ℗** (nombre + año de cada uno). © = la canción (música y letra); ℗ = la grabación (master). Si es el mismo titular, se repite el nombre.
   - **Créditos por pista**: al menos un nombre en cada categoría (Composer, Songwriter, Production/Engineer, Performer) con su rol ✓.
   - ISRC: déjalo **vacío** para que Ditto lo genere; solo si el usuario ya tiene uno para ese master, se escribe el suyo. Letra (opcional) y si hay lenguaje explícito.
   - Si hay **música, voz o letra generada por IA** (ver Regla de oro y "Pendiente de validar").
   - Si el material tiene **samples** o contenido de terceros: hará falta la documentación de licencia.
   - Audio **WAV** 16-bit, 44.1 kHz, estéreo (lo recomendado por la propia página ✓). Un tutorial subió un MP3 y la página lo aceptó ✓, pero el WAV es lo que recomienda Ditto.
   - Portada **cuadrada**. El oficial dice por audio: JPEG cuadrado de al menos 1400×1400 px y máx. 10 MB; recomienda 3000×3000 (un tutorial). Sin logos de redes o plataformas, sin imágenes con copyright, explícitas o pixeladas, sin códigos QR, direcciones web ni URLs ✓ (esa lista sí se ve en pantalla).
   - Si la música ya está en otro distribuidor: Ditto pide **dar de baja el release allí antes de subirlo** ✓ (aviso de DittoBot en un tutorial).
3. Verifica que audio y portada tengan **URL pública HTTPS en el almacenamiento de Chatmu**
   (`data.chatmu.io`, `*.chatmu.io` o R2) para `browser_upload`.

> **`browser_upload` ya no tiene tope de 10 MB.** Con Chatmu Browser 0.1.6 o más reciente, la
> extensión descarga el archivo y lo pasa a la página por partes, así que un WAV master grande
> sube bien **si está en el almacenamiento de Chatmu**. Si el archivo está solo en el disco del
> usuario, primero hay que subirlo a Chatmu (Chatmu Desktop lo hace solo; en la web, el usuario
> lo adjunta al chat y usas esa URL). Si la extensión es anterior, pide al usuario que arrastre
> el WAV al campo y sigues con el resto.
> (El tope de 10 MB que cita Ditto es el de la **portada**, no del audio.)

### Perfil: autoservicio

El artista sube su propio release. Sigue el flujo tal cual; si la pantalla cambia, prioriza las etiquetas visibles.

**Login:** correo y contraseña, Google o Apple (según lo detectado). El usuario entra; el agente espera.

## Flujo

El constructor tiene **5 pasos** ✓ en la barra superior: **1 Upload · 2 Details · 3 Schedule · 4 Stores · 5 Review**.
Usa `browser_screenshot` al entrar y antes de cada pantalla: ahí se ven botones y avisos que el HTML no etiqueta.

### 1. Permisos y apertura
1. `browser_allow_sites` con `["https://dittomusic.com", "https://dashboard.dittomusic.com", "https://login.dittomusic.com"]`. Pide al usuario que apruebe en Chrome.
2. `browser_open` en `https://dashboard.dittomusic.com`.

### 2. Detectar sesión (sin tocar contraseñas)
1. `browser_read`.
2. Si ves "Sign in", "Log in", un campo `password` o la URL de login: **DETENTE**. Dile: "Inicia sesión tú en Ditto Music; cuando estés dentro, dime 'listo' y sigo." No escribas credenciales.
3. Cuando confirme, `browser_read` otra vez. El dashboard muestra "Welcome back, …", tus estadísticas, **Your Releases** con las pestañas **All / In Progress / Completed / Inactive** ✓ y arriba a la derecha el botón **Create Release** ✓.

### 3. Crear el release (paso 1: Upload)
1. Clic en **Create Release** ✓. Abre el cuadro **"Create a New Music Release"** ✓: escribe el título del release y pulsa **Get Started** ✓.
2. Pantalla **Upload Your Music** ✓ ("Drag & Drop Files"; recomienda WAV de 16-bit y 44.1 kHz ✓): `browser_upload` del WAV desde el almacenamiento de Chatmu al campo de subida. Para EP o álbum, **Add more tracks** ✓ y sube cada pista (uno de los tutoriales aconseja subir una por una).
3. Puede salir un aviso **"Add a License"** ✓ sobre samples y material con copyright (sin documentación de licencia las tiendas pueden rechazar el release) con el botón **I Understand** ✓. **No lo pulses tú**: léeselo al usuario; si tiene samples, que suba la licencia; si no, avanza solo con su "sí".
4. Un tutorial muestra además un mensaje de **DittoBot** con reglas ✓: dar de baja antes en el distribuidor anterior; portada de calidad, sin texto o logos aparte del nombre del release y del artista/sello; usar la etiqueta *Explicit* solo si corresponde; sin finales abruptos o cortes en el audio; sin silencios de más de 5 segundos.
5. **Next** ✓. Pasa a la portada: sube la imagen con `browser_upload`. Sale **"Check your artwork meets these requirements…"** ✓ con la lista (sin logos de redes/plataformas, sin imágenes con copyright/explícitas/pixeladas, sin QR/web/URLs) y los botones **Replace Artwork**, **Back** y **Confirm** ✓. Confirma con el sí del usuario.

### 4. Detalles del release (paso 2: Details → "Release Details")
Llena en el orden en que lo pida la página. `browser_read` antes de cada `browser_type`/`browser_select`: **los refs cambian en cada lectura**.
- **Release Title** ✓ (ya viene con el nombre que diste; revisa mayúsculas y puntuación).
- **© Copyright Holder** + **Copyright Year** ✓ y **℗ Copyright Holder** + **Production Year** ✓. Si falta el titular, la página marca *"Please enter © Copyright Holder."* ✓
- **Record Label** ✓ (por defecto *Independent*; hay botón **Add New Label** ✓ si hace falta uno nuevo).
- **Primary Genre** (`Select a genre`) ✓, **Secondary Genre** (`Optional`) ✓, **Language** ✓ (idioma de la letra).
- **Artist Type** ✓: `Artist/Band` o `Compilation/Various Artists`.
- **Primary Artists** ✓: botón **+Add Artists**. Abre **Your Artists** ✓ ("puedes elegir hasta 4 artistas principales, incluido al menos un Plan Artist", se muestran en el orden elegido). Elige el artista existente, o **+ Add New Artist** ✓: *Artist Image*, *Artist name*, interruptor **Make this artist a Plan Artist?** ✓ e interruptor **Has this artist ever released music before?** ✓ (si es que sí, por audio piden los enlaces/ID de Spotify y de Apple Music del artista, para que el release caiga en su perfil y no en uno nuevo).
- **Featured artists:** interruptor **Would you like to add any Featured artists to this release?** y su equivalente de **Remixer** ✓. Un artista destacado aparece en la sección "Aparece en" de su perfil de Spotify (audio del oficial).

### 5. Pistas ("Tracklist" y "Edit Metadata", dentro del paso 2)
Cada pista tiene su bloque (en un single queda bloqueado el título ✓). Para varias pistas, **Edit Metadata** ✓ por pista, o **Add Tracks** ✓ para sumar.
- **Track Preview** ✓: barra para elegir el fragmento de 30 s (se usa en Instagram, TikTok, Apple Music). Con pistas de menos de 30 s la página dice que no se puede fijar ✓.
- **Track Title** ✓, **Audio File** ✓ (con botón *replace*), **Track Mix Version** ✓ (`Optional (e.g. Radio Edit)`).
- **Primary Artists** por pista ✓ y los interruptores **Featured** / **Remixer** ✓.
- Titulares de ©/℗ por pista y sus años ✓ (sirven si en un álbum difieren por pista).
- **"We've autogenerated this track's ISRC. Enter your own?"** ✓ — interruptor apagado = Ditto lo genera (lo habitual si no tienes uno). Solo se enciende para escribir un ISRC que ya existe para ese master.
- **Add Lyrics?** ✓ (interruptor; permite subir un documento o pegar el texto).
- **Digital audio finger print** ✓: muestra *Authentic* en verde si el audio no coincide con otro registro.
- **Does it contain explicit lyrics?** ✓ — interruptor; si sí, aparece la etiqueta "E" en las tiendas.
- **Track Credits** ✓: *"You need to add at least one name for each category of credits on this release."* Categorías: **Composer**, **Songwriter** (+ *Role*, p. ej. Lyricist), **Production/Engineer** (+ *Role*, p. ej. Producer), **Performer** (+ *Role*, p. ej. Lead Vocals) ✓. **Add more** ✓ para más créditos (instrumentos, coros, mastering…). Si falta una categoría, la página marca un error en rojo (*"Please add a Production/Engineer credit."*).
- Al terminar: **Save Metadata** ✓ y **Next** ✓.

### 6. Calendario (paso 3: Schedule → "Plan Your Release")
- **Choose a release date** ✓ (selector `Select date`). Dos tarjetas: **Standard Distro — 10 DAYS+ — Included** ✓ y **Priority Distro — LESS THAN 3 DAYS** ✓ (de pago: **no la elijas** sin petición expresa). Los días con punto naranja en el calendario son solo de Priority ✓.
- **Set a release time?** ✓ `No` / `Yes`. Con `Yes`, se elige hora (`Enter a release time`). Por defecto, no.
- **Would you like to add country restrictions and limit the availability of your release?** ✓ `No` / `Yes`. Por defecto, No (sin restricciones).
- **Has this been released before?** ✓ `No` / `Yes`. Si ya salió en otro lado, `Yes` y pide la fecha original (sale como *Original Release Date* en la revisión ✓). Si dices `No` de algo que ya salió, el release puede rechazarse (según el audio del tutorial de Sir Gamma).
- Aquí abajo está **Optional Extras** (ver tabla). Déjalos desmarcados salvo petición expresa. **Next** ✓.

### 7. Tiendas (paso 4: Stores)
- La página lista las tiendas con casilla; hay atajos para marcar todas, solo streaming o solo descargas (audio del oficial). **Pregunta al usuario** si quiere todas (lo habitual en los tutoriales).
- **Advanced Stores** ✓: **YouTube Content ID & Shorts** ✓, **Audio Fingerprint** ✓ (Gracenote, ACRCloud, Soundmouse ✓) y **Beatport Distribution & Label Setup** ✓ (es de pago y exige un sello propio en Beatport; solo si el usuario lo pide).
  - Al activar YouTube Content ID sale el **YouTube Content ID Policy Agreement** ✓ con siete casillas y los botones **Cancel** / **I Agree** ✓: derechos exclusivos de todo el audio/video; sin samples, loops o sonidos de bibliotecas (GarageBand, Splice, etc.); no registrado ya en Content ID con otro proveedor; sin mash-ups/remixes; sin audio de videojuegos/películas/grabaciones en vivo; sin covers, karaoke, meditación o sonidos de naturaleza; **sin contenido generado por IA**. Son declaraciones del usuario: léeselas y marca solo con su "sí" explícito. Si no puede aceptarlas todas, **déjalo desactivado**.
- Pregunta de **precio**: una selección `Budget` / `Mid` / `Premium` ✓ (de la banda de precio de descargas; los tutoriales dejan `Mid`). Confirma con el usuario.
- **Next** ✓.

### 8. Revisión humana (obligatoria) y envío (paso 5: Review)
1. Pantalla **Review Your Release** ✓: portada, título, artista, *Release Type*, géneros, idioma, ©/℗, *Price Band*, *Release Date*, *Original Release Date*, *Release Time*, *Label*, *Extras* y el *Tracklist*. `browser_screenshot` + `browser_read`.
2. Resume al usuario en 5 líneas: título, artista, pistas, fecha, tiendas y **extras de pago marcados (deben ser ninguno salvo los que pidió con nombre)**. Revisa en especial el campo *Extras* de la pantalla.
3. Pregunta: "¿Lo envío así?" y espera un sí explícito.
4. **`Complete Release`** ✓ añade el release a la cesta (en el video: "the release will now be added to your basket") — avisa antes: "Voy a completar el release; te va a pedir Allow en la página."
5. Sale la pantalla **"Review your order & subscription details"** ✓ (el release, extras adjuntos, campo de código de descuento — ignóralo — y **Payment options**). Si el pedido sale gratuito por el plan activo, aparece **Confirm & Process Order** ✓. **Si hay un total a pagar, detente** y que pague el usuario.
6. Con el sí del usuario, `browser_click` en **Confirm & Process Order** y espera la confirmación.

### 9. Cierre
- Reporta: título, artista, fecha y "enviado a Ditto Music" con la confirmación que muestre la página (el oficial dice que sale un mensaje de pedido confirmado; esa pantalla no se vio: pendiente).
- Qué sigue (de los tutoriales): Ditto procesa y envía a las tiendas; con **Standard Distro** son **10 días o más**. Un tutorial aconseja programar con ~4 semanas de margen.
- El release aparecerá en **Your Releases** (pestaña *In Progress* o *Completed*).
- Recuérdale revisar el correo de confirmación.

## Cobros opcionales (no marcar sin petición expresa)

| Opción | Dónde sale | Qué es |
|---|---|---|
| Priority Distro ✓ | Schedule | Entrega en menos de 3 días y fechas cercanas. De pago. |
| Registro en listas oficiales de éxitos ✓ | Schedule → Optional Extras | Casillas por región: UK/Ireland, US/Canada, Australia, Worldwide. De pago. |
| Pre-release downloads ✓ | Schedule → Optional Extras (*Exclusive add-ons*) | Preventa en iTunes y Amazon. Exige fecha a más de 10 días o Priority Distro ✓. De pago. |
| Add release protection ✓ | Schedule → Optional Extras (*Exclusive add-ons*) | Ditto no retira el release aunque se cancele la cuenta o falle la suscripción. Un tutorial lo recomienda; **solo con el sí del usuario**. |
| Beatport Distribution & Label Setup ✓ | Stores → Advanced Stores | Distribución a Beatport; pide sello propio. De pago. |

Los precios **cambian por región, moneda y plan** (el mismo extra salía en libras en un video y en rupias en otro; en cuentas con plan algunos extras salían como "Free" en el pedido): no cites cifras.

## Después del envío (opcional, a petición del usuario)

Lo que enseñan los tutoriales sobre el panel (audio, no se vieron las pantallas): **Analytics** (reproducciones), **Royalties** (cobros y retiros), **Promotion** (campañas de pago) y **Videos** están en el menú superior ✓. Para el seguimiento del release, entra en **Music → Your Releases**.

## Troubleshooting
- **La página cambió:** vuelve a `browser_read` y `browser_screenshot`; no uses refs viejos.
- **Pasos distintos a los 5 de arriba (Details/Tracks/…):** es una versión antigua del constructor; sigue lo que ves y avisa.
- **No aparece el botón:** `browser_scroll` y `browser_read` de nuevo; en pantallas largas los botones **Next / Back / Save Metadata** quedan abajo.
- **Error en rojo (p. ej. "Please enter © Copyright Holder." o falta un crédito):** lee el mensaje exacto y corrige solo ese campo.
- **Sesión expirada:** vuelve al paso 2.
- **El WAV no sube:** confirma que la URL esté en el almacenamiento de Chatmu (`data.chatmu.io`, `*.chatmu.io` o R2) y que Chatmu Browser sea 0.1.6 o más reciente; si es anterior o el archivo solo está en el disco del usuario, que lo arrastre él al campo y tú continúas. En EP/álbum, un tutorial tuvo fallos subiendo varias pistas a la vez y las subió **una por una** (un tutorial; puede ser de la red).
- **La portada la rechaza o el release se rechaza luego:** repasa la lista de portada y el aviso de licencia/samples.
- **Pago/checkout:** si hay que pagar, **detente** y deja que el usuario pague. Nunca ingreses tarjetas ni códigos de descuento.

## Éxito
El release se completa (**Confirm & Process Order**) y aparece en **Your Releases**. Si Ditto manda correo de confirmación, recuérdale revisarlo.

## Pendiente de validar con una cuenta real
Esto salió solo de tutoriales. Cuando alguien con cuenta corra el flujo con Chatmu Browser, confirma o corrige:
- Si la cuenta puede cambiar el idioma de la interfaz y cómo.
- Medidas y formato exactos de la portada (el oficial dijo JPEG ≥1400×1400 y ≤10 MB por audio; no se vio esa pantalla) y si acepta PNG.
- Política de Ditto sobre música/voz/letra con IA: el constructor no mostró una pregunta propia en los videos; solo la frase del acuerdo de Content ID.
- Cómo se ven las pantallas de EP/álbum (orden de pistas, "copiar créditos a todas las pistas", que solo se vio en un video de 2025).
- Pantalla final de confirmación tras **Confirm & Process Order** y el estado/ID del release.
- Si hay un cobro de plan (suscripción) antes de poder crear el release en una cuenta nueva, y si el paso de **Plan Artist** lo exige.
- Selector de precio (`Budget`/`Mid`/`Premium`): texto exacto de la pregunta.
- Interruptor de fecha original cuando `Has this been released before?` = `Yes`.
