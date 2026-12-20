---
name: chatmu-dist-tunecore
description: >
  Distribuye un lanzamiento (single, EP o álbum) en TuneCore usando el navegador
  del propio artista con la extensión Chatmu Browser. Úsala SIEMPRE que el
  usuario pida "subir mi canción a TuneCore", "distribuir en TuneCore", "lanzar
  mi sencillo", "publicar mi EP", "subir el master", o cuando ya tenga cuenta en
  TuneCore y quiera hacer el release sin llenar formularios a mano, aunque no
  mencione la palabra "skill".
compatibility: claude.ai
category: ops
subcategory: distribution
shortDesc: >-
  Sube y publica un release en TuneCore con el navegador del artista.
tags: [distribution, release, upload, distributor, spotify, apple-music, dsp, distribuir, lanzamiento, tunecore, global]
version: "1.1"
---

# TuneCore — Distribución de un lanzamiento

**Tipo:** both · **Región:** global · **API:** none · **Riesgo ToS:** high

- Web: https://www.tunecore.com
- Login: https://web.tunecore.com/login (esta URL exacta **no se vio** en ningún tutorial; entra por el botón Login de tunecore.com si no carga)
- Dashboard: https://web.tunecore.com/dashboard ✓ (se ve en la barra de direcciones de los 3 tutoriales)
- Crear release: botón **ADD RELEASE** del encabezado ✓. Las URLs que aparecen son `/releases/new?type=Single`, `/releases/new?type=Album` y `/releases/overview?type=Single|Album`.
- Precio/plan: suscripción. Hace falta un plan activo para soltar el release y cambia por plan y región: **no prometas un precio**.
- Notas: Prohibe 'robot, spider, scraper, or other automated means… without prior written permission'.
- Perfil de flujo: self_serve_upload
- Auth detectado: no confirmado en pantalla (un tutorial se registra con su Gmail; el usuario crea la cuenta y entra él)
- Verificación: el dominio `web.tunecore.com` con el dashboard, el formulario y el carrito quedó confirmado por capturas de 3 tutoriales de 2025-2026 (dic 2026).

## Estado del flujo (léelo antes de actuar)

La sección **Flujo** sale de **3 tutoriales de canales distintos**, vistos por capturas de pantalla
(y por audio donde el narrador habla inglés). **Está de tutorial, sin probar con una cuenta propia.**
Si la pantalla real no coincide, **manda la pantalla** (`browser_screenshot` + `browser_read`)
y sigue lo que ves, no esta página.

Fuentes:
1. Bros Alenski, *How to Upload Your Song On Tunecore*, publicado 2026-01-05 (la pantalla muestra 21/12/2025) — https://www.youtube.com/watch?v=y3koFmnnwBo — un **single**.
2. Sat Chanthy official, *how to upload music in Tunecore 2026*, 2026-06-18 — https://www.youtube.com/watch?v=ru7Gsxv417Y — un **álbum** de 5 pistas; narración en jemer, así que de este video solo se usan las **capturas**.
3. AI Guerrilla, *Testing Suno AI Music and Tunecore Distribution*, 2026-11-10 — https://www.youtube.com/watch?v=DRWTT1DOR3k — un **single** hecho con música de IA (el canal también vende cursos; solo se usó la parte del formulario).

Descartado: JIGGY DISTRO, https://www.youtube.com/watch?v=mviZMhZmDow, subido 2026-11-29 pero grabado el 29/12/2023 (se ve en el reloj de la pantalla): interfaz vieja (`/singles/new`), no vale como fuente.

**✓** = la etiqueta se vio en una captura. Sin ✓ = solo se dijo en el audio: confírmala en pantalla.
La interfaz **cambió entre dic 2025 y nov 2026** (la ficha de cada canción pasó de una página larga a un formulario con
secciones "Songwriters / Performer Roles / Producer / Engineer Roles"); sigue lo que veas.
Las etiquetas están en **inglés**. En el encabezado hay un selector con globo y "EN" ✓; parece el de idioma
(no se vio abierto): si la cuenta sale en otro idioma, pruébalo o busca por significado.

## Regla de oro

Trabajas **en la sesión del propio artista**, con su permiso, **un release a la vez**.
Nunca tipos contraseñas ni datos de tarjeta. Nunca haces acciones masivas.
Cada clic que envíe, guarde, publique o pague **espera el Allow del usuario** en
la página (salvo que haya activado "Let the agent decide"). Si el usuario no está
presente para dar Allow, detente y pídeselo.

Además, en TuneCore:
- **Nunca marques ni agregues un extra de pago** (ver tabla "Cobros opcionales") sin que el usuario lo pida con nombre.
- **Las entregas a Social Platforms (YouTube Content ID / Shorts, Facebook, Instagram) y los textos de aceptación son declaraciones del artista**
  (que tiene los derechos, que cumple los requisitos de elegibilidad). No las marques tú: léele el texto y marca solo con su "sí" explícito.
- **Si el usuario no tiene plan activo**, detente: contratar o pagar el plan lo hace él.
- **Sé honesto con el origen del material**: no subas un cover diciendo que es tuyo, y si la canción tiene IA, díselo al usuario antes (ver "Pendiente de validar").

## Pre-flight (antes de abrir el navegador)

1. `browser_status`. Si no está conectado: dile "Conecta Chatmu Browser en Chrome
   (icono → Connect this browser)" y espera. No sigas sin navegador.
2. Reúne del usuario o del catálogo de Chatmu:
   - Artista principal (nombre exacto). Si ya publicó, la página busca su perfil de Spotify y Apple (ver paso 4) y es mejor elegirlo que crear uno nuevo.
   - Tipo: **Single** o **Album** (los tutoriales solo muestran esos dos; EP: no se vio, confirma en pantalla).
   - Título del release y de cada track; versión (la página tiene **Add Version Info**).
   - Idioma, género principal y secundario (listas desplegables).
   - Fecha de lanzamiento. Un tutorial (audio) recomienda **al menos dos semanas** de antelación; la página muestra un aviso verde sobre el tiempo que necesitan las tiendas para revisar.
   - Sello y datos de "Advanced Features": vienen **bloqueados** salvo plan superior; no los pidas (ver tabla).
   - **Nombre real de cada compositor** y su rol (Composer, Lyricist o Composer and Lyricist) ✓.
   - **Al menos un performer y un productor/ingeniero por canción** ✓ (la página lo exige).
   - ISRC: déjalo vacío si la canción es nueva (TuneCore asigna uno, dice la propia página ✓); si ya salió antes, usa el **ISRC existente** para no perder el historial de reproducciones (dos tutoriales).
   - ¿Tiene letra o es instrumental? ¿Es explícita? ¿Es un cover? (Un cover exige derechos: no se sube como propio.)
   - Audio **WAV estéreo**: la página pide *Stereo WAV*; 24 bits a 192 kHz recomendado y 16 bits a 44.1 kHz aceptado ✓.
   - Portada **cuadrada**, JPG, PNG o GIF, **RGB**, **de al menos 1600 x 1600 px** ✓ (los tres tutoriales la muestran), sin texto aparte del título y el artista y sin logos, redes, precios ni fechas ✓. Dos narradores dicen 3000 x 3000: usa **3000 x 3000 o más**, que cumple ambas.
3. Verifica que audio y portada tengan **URL pública HTTPS en el almacenamiento de Chatmu**
   (`data.chatmu.io`, `*.chatmu.io` o R2) para `browser_upload`.

> **`browser_upload` ya no tiene tope de 10 MB.** Con Chatmu Browser 0.1.6 o más reciente, la
> extensión descarga el archivo y lo pasa a la página por partes, así que un WAV master grande
> sube bien **si está en el almacenamiento de Chatmu**. Si el archivo está solo en el disco del
> usuario, primero hay que subirlo a Chatmu (Chatmu Desktop lo hace solo; en la web, el usuario
> lo adjunta al chat y usas esa URL). Si la extensión es anterior, pide al usuario que arrastre
> el WAV al campo y sigues con el resto. (El límite de la portada que muestra TuneCore es de la página, no de `browser_upload`.)

### Perfil: autoservicio

El artista sube su propio release. Sigue el flujo tal cual; si la pantalla cambia, prioriza las etiquetas visibles.

**Login:** el usuario entra él; el agente espera.

## Flujo

El release se arma en un **panel de 4 pasos** con contador de progreso ✓: **Release Details → Stores & Social Platforms → Tracks → Artwork**.
Cada paso se abre desde el panel y vuelve a él. Usa `browser_screenshot` al entrar y antes de cada sección.

### 1. Permisos y apertura
1. `browser_allow_sites` con `["https://www.tunecore.com", "https://web.tunecore.com"]` (un solo aviso en Chrome).
2. `browser_open` en `https://web.tunecore.com/dashboard`.

### 2. Detectar sesión (sin tocar contraseñas)
1. `browser_read`. Si ves un formulario de inicio de sesión o un campo de contraseña: **DETENTE**.
   Dile: "Inicia sesión tú en TuneCore; cuando estés dentro, dime 'listo' y sigo." No escribas credenciales.
2. Al confirmar, `browser_open` otra vez en el dashboard. Se ve el botón azul **ADD RELEASE** ✓ en la barra superior.
   El dashboard puede mostrar avisos y ofertas (p. ej. masterización con IA): ciérralos, no los abras.

### 3. Crear el release
1. Clic en **ADD RELEASE** ✓. La página pregunta si es **single** o **álbum** (audio de un tutorial; la pantalla de elección no se vio).
2. Se abre `Create Single` o `Create Album` ✓: el panel de 4 pasos con **Release Details** y el botón **START >** ✓.

### 4. Release Details
Llena en el orden en que los pida la página; `browser_read` antes de cada `browser_type`/`browser_select` porque **los refs cambian en cada lectura**.
- **Release Title** ✓ (+ **Add Version Info** ✓ si hay versión).
- **Main Artist Name** ✓: al escribirlo, la página busca perfiles. Si existen aparecen tarjetas de **Spotify** y **Apple Music** con el último álbum ✓ (la `x` roja las quita).
  Si no hay música previa: **"Does this artist have existing music on Spotify?"** ✓ `Yes` / `No`; con `No` sale
  **"We'll create a new Spotify profile for you when we deliver this release."** ✓. Un tutorial dice que en el primer release hay que buscar tu nombre en Spotify.
  **Elige el perfil existente si el artista ya publicó**, para que el release caiga ahí.
- **ADD ANOTHER MAIN ARTIST** ✓. En álbumes hay la casilla **"This is a various artist release"** ✓ (déjala vacía salvo petición).
- **Language\*** ✓, **Primary Genre\*** ✓ y **Secondary Genre** ✓ (listas desplegables con subgéneros).
- **Release Date** ✓ (selector de calendario). Sale un aviso verde sobre el horario de las 12:00 AM en la zona de cada oyente ✓.
- Pregunta de lanzamiento previo ✓ `No` / `Yes`. Con `Yes` aparece **Original Release Date** ✓ (MM/DD/AAAA): la fecha en que salió antes. El texto exacto de la pregunta no se vio completo.
- **Advanced Features (optional)** ✓: **Label Name**, **Recording Location**, **Sell this release worldwide?** (`Yes`/`No`) y **UPC/EAN Code** ✓, con candado y el texto
  *"Advanced Distribution is only available in the Professional plan and you'll be required to upgrade at checkout."* ✓.
  **Déjalos como están.** Con plan básico el sello sale con el nombre del artista ✓.
- **SAVE** ✓. Vuelves al panel con "Release Details" en verde y estado **Draft** ✓.

### 5. Stores & Social Platforms
1. El paso trae una etiqueta **Auto-selected** ✓ y dos bloques: **Stores** (en un tutorial, 27 seleccionadas) y **Social Platforms** (5), cada uno con **EDIT** ✓.
2. Por defecto ya hay tiendas elegidas. **Pregunta al usuario** si quiere cambiarlas.
3. **Social Platforms** (pantalla *Current Social Platforms* ✓): casilla **Deliver to all Social Platforms** y, por plataforma, **Deliver Here** ✓
   (p. ej. *YouTube Music* y *YouTube Content ID / YouTube Shorts*). Aviso en pantalla: *"Heads up! Must meet these eligibility requirements to avoid account suspension."* ✓
   y, en el panel, *"Make sure to meet these requirements to deliver to Facebook / Instagram / Reels and Youtube Content ID."* ✓.
   Un tutorial desmarcó todo; otro dejó lo de defecto. **Es una declaración del artista**: léele el enlace de elegibilidad y marca solo con su "sí". Botón **SAVE** ✓.

### 6. Tracks
Pantalla **Tracks** ✓ con **ADD NEW TRACK** y **ADD EXISTING TRACK** ✓ (este último reutiliza una pista ya subida; no hace falta salvo petición).
Cada pista tiene botones **Track Info**, **Upload** (con flecha) y **Delete**, y un asa para reordenar ✓.
En un single, la ficha puede abrirse directo (nov 2026) o como página larga (dic 2025).

**Track Info** (cada pista; es una ficha o ventana con **SAVE** ✓). Campos vistos:
- **Track Title\*** ✓ + **Add Version Info** ✓.
- **Songwriters\*** ✓: **Songwriter Name** + **Songwriter Role** ✓ (`Composer`, `Lyricist`, `Composer and Lyricist`). Se pueden añadir más.
- Créditos ✓: la página avisa *"At least 1 Performer and 1 Producer / Engineer is required on each track."* ✓.
  Por artista/contribuyente: **Artist/Contributor Name\*** ✓, y los desplegables **Performer Roles** ✓ (vocals, background vocals, guitar, programming, rap, bass guitar, drums, keyboards…),
  **Producer / Engineer Roles** ✓ (producer, co-producer, mixing engineer, recording engineer, mastering engineer, remixer…) y **More Options** ✓.
  En la versión de dic 2025 estos eran bloques **Performing Artists\*** y **Producers & Engineers\*** ✓ con un **Role** ✓.
- **Has this track been previously released?** ✓ `Yes` / `No`. **ISRC (optional)** ✓: vacío si es nueva; si ya salió, el existente. Texto de la página: *"If you dont have one, TuneCore will generate one for you."* ✓
- **Copyright Ownership\***: **"Is this a cover of another song?"** ✓ `Yes` / `No`. **No marques `Yes` por tu cuenta**: es un tema de derechos; pregunta al usuario.
- **Lyrics\*** ✓ ("Does it contain lyrics?" con la opción **Instrumental (no vocals)** ✓); en dic 2025 era la casilla **Instrumental - This song has no lyrics** y el cuadro **Lyrics (Recommended)** ✓. Pegar la letra es opcional.
- **Explícito** ✓ (dic 2025): **"Does this song have explicit lyrics?"** `Yes`/`No` y, si es explícita, **"Does an explicit version of this track exist?"**. La página advierte que metadatos incorrectos causan retraso o rechazo ✓.
  En el formulario de nov 2026 no se vio este campo en pantalla: confírmalo.
- **Language of Lyrics\*** ✓ (dic 2025).
- **TikTok Clip Start Time (Optional)** ✓: minutos y segundos del fragmento de vista previa.

**Subir el audio:** la sección de la pista muestra *"Stereo WAV file… 24-bit… 192 kHz recommended; 16-bit… 44.1 kHz accepted"* ✓ y el botón **Upload Stereo** ✓
(en el menú del botón **Upload** hay también **Upload Atmos (Stereo required)** ✓: solo si el usuario tiene mezcla Dolby Atmos).
Un tutorial arrastra el WAV al área; otro lo elige desde el explorador. Usa `browser_upload` con la URL pública del WAV.
Espera a que la barra termine y el nombre del archivo quede ligado a la pista (✓ junto a **Upload**). **No guardes antes de que termine**: un tutorial pulsó guardar a medias y la página avisó "file hasn't been uploaded".
Al terminar todas las pistas: **SAVE & CONTINUE** ✓ (en el single de dic 2025, **CONTINUE**).

### 7. Artwork
Pantalla **Add Cover Art** ✓, con la lista de requisitos (JPG/PNG/GIF, RGB, al menos 1600 x 1600, solo título y artista como texto) ✓.
Botones **UPLOAD ARTWORK FILE** ✓ (`browser_upload` con la URL pública de la portada), **COVER ART CREATOR** ✓ y una galería de plantillas (no las uses salvo petición).
Después, **SAVE AND CONTINUE** ✓. Tras guardar, la página puede dejar avisos amarillos que **hay que corregir antes de enviar** ✓:
*"Explicit Content Detected: Please replace your artwork with imagery that is appropriate for audiences of all ages."* y
*"Additional Text Detected: Please ensure your artwork does not contain any text other than the release title and artist names."*

### 8. Panel final, extras y revisión humana (obligatoria)
1. Con los 4 pasos hechos, el contador marca **4 / 4** ✓ y el estado pasa de **Draft** a **Ready** / **Ready to Submit** ✓. El panel muestra los datos y las ofertas
   **iTunes Pre-order** ✓ y **TuneCore Publishing** ✓ (con botones **SET UP PRE-ORDER** y **SIGN UP**): **no entres**, son de pago (ver tabla).
2. Botón azul **CONTINUE TO REVIEW** ✓ → página `Shopping Cart` (`/cart`) ✓ con **Order Summary**: el release, su fecha, **View Details** y su precio
   (en dos tutoriales decía **Free with your Plan** ✓, pero **depende del plan**) y, a veces, una oferta extra con **ADD TO CART** ✓.
3. `browser_screenshot` + `browser_read` de esa pantalla. Resume al usuario en 5 líneas: título, artista, tracks, fecha, tiendas/social y **cualquier cobro del carrito** (debe ser $0 y sin extras).
   **Si el total no es cero o hay algo que pagar: DETENTE**, el pago lo hace el usuario.
4. Pregunta: "¿Lo envío así?" y espera un sí explícito. El botón es **RELEASE MUSIC** ✓ (arriba y abajo del carrito) y al lado dice
   *"By clicking 'Release Music', I agree to the TuneCore Terms of Service and the TuneCore Distribution Terms and Conditions."* ✓ — es una **aceptación de términos**: léesela y solo con su "sí".
5. **RELEASE MUSIC es el envío.** Avisa antes: "Voy a enviar el release; te va a pedir Allow en la página." Si dice que no, no reintentes.

### 9. Cierre
- Pantalla `/thank_you/<id>`: **"You're all set!"** ✓ con *"Congrats, you submitted your release! Next: Our team will review the details to confirm it meets the requirements to be distributed."* ✓ y los botones
  **TRACK STATUS** ✓ y **SET UP SPLITS** ✓. Debajo, ofertas de Music Publishing y AI Mastering (ignóralas).
- Reporta: título, artista, fecha de lanzamiento (sale en la tarjeta ✓) y "enviado a TuneCore para revisión".
- En el dashboard, **Your Releases** (pestañas **Singles** y **Albums** ✓) muestra cada release con su estado; uno ya publicado sale como **Live** ✓.
- Recuérdale revisar el correo de confirmación. Los tiempos de revisión no los dan los tutoriales de 2026: no prometas un plazo.

## Cobros opcionales (no marcar ni agregar sin petición expresa)

| Opción | Qué es |
|---|---|
| Advanced Features (Label Name, Recording Location, venta mundial, UPC/EAN) ✓ | Bloqueado con candado; pide el plan Professional y **se cobra al pagar** ✓. |
| iTunes Pre-order ✓ | Preventa en iTunes; de pago; exige una fecha de salida lo bastante lejana (la página avisa de la fecha mínima ✓). |
| TuneCore Publishing ✓ | Cobro de regalías de publishing; pago único que se ofrece en el panel y en el carrito con **ADD TO CART** ✓. |
| AI Mastering / TuneCore Mastering ✓ | Masterización con IA, ofrecida en el dashboard y en la pantalla final; de pago por pista según el aviso del dashboard. |
| Mejora de plan (**UPGRADE NOW**, "Rising Artist") ✓ | Cambio de plan; lo contrata el usuario. |

Los precios **cambian por región y plan**: no cites cifras.

## Después del envío (opcional, a petición del usuario)

- **Splits**: botón **SET UP SPLITS** ✓ en la pantalla final. No se vio el formulario; si el usuario lo pide, el total de porcentajes debe sumar 100 (confírmalo en pantalla).
- **Cuentas de artista** ✓: el dashboard muestra tarjetas de **Spotify for Artists**, **Apple Music for Artists** y **YouTube Official Artist Channel**; el usuario las reclama él.
- **Seguimiento**: **TRACK STATUS** ✓ en la pantalla final o la lista de releases.

## Troubleshooting
- **La página cambió:** vuelve a `browser_read` y `browser_screenshot`; no uses refs viejos. La ficha de pista cambió entre 2025 y 2026.
- **No encuentras un botón:** `browser_screenshot`, `browser_scroll` y `browser_read` otra vez. Los botones **START >** y **EDIT** del panel abren cada paso.
- **El audio no aparece ligado a la pista:** espera la barra de subida; si guardaste antes, entra a **Tracks** y sube otra vez.
- **El WAV no sube:** confirma que la URL esté en el almacenamiento de Chatmu (`data.chatmu.io`, `*.chatmu.io` o R2) y que Chatmu Browser sea 0.1.6 o más reciente; si es anterior o el archivo solo está en el disco del usuario, que lo arrastre él al campo y tú continúas.
- **Avisos amarillos en Artwork** ("Explicit Content Detected", "Additional Text Detected"): cambia la portada (sin texto extra y apta para todo público) y vuelve a subirla.
- **Error de metadata:** lee el mensaje exacto y corrige solo ese campo. Un tutorial anota que un release puede rebotar por metadatos o portada.
- **Un campo sale con candado:** es de plan superior; sigue sin él.
- **Preventa:** la página avisa *"Release date must be … or later to set-up preorder"* ✓ si la fecha es cercana: no es un error del release.
- **Sesión expirada:** vuelve al paso 2.
- **Pago/checkout:** si hay que pagar plan o extras, **detente** y deja que el usuario pague. Nunca ingreses tarjetas.

## Éxito
Aparece "You're all set!" con "Congrats, you submitted your release!" y el release queda en revisión.
Si TuneCore manda correo de confirmación, recuérdale revisarlo.

## Pendiente de validar con una cuenta real
Esto salió solo de tutoriales. Cuando alguien con cuenta corra el flujo con Chatmu Browser, confirma o corrige:
- La **pantalla de elección Single / Album** (¿hay EP?) y el texto exacto de la pregunta de "lanzamiento previo".
- **Declaración de IA:** en el tutorial de música con IA (nov 2026) no se vio ninguna pregunta sobre IA en el formulario; confirma si TuneCore pide declararlo y, si es así, responde con la verdad.
- La **medida de portada**: la página dice al menos 1600 x 1600 y dos narradores 3000 x 3000.
- Cuándo y dónde sale la pregunta **explícito / "Does an explicit version of this track exist?"** en el formulario actual.
- El **selector de idioma** (globo "EN") y la URL real del **login**.
- **Splits**, **EP**, reordenar pistas y cuántas **tiendas** quedan marcadas de defecto.
- Si el **Upload Atmos** y el campo **ISRC** funcionan igual con `browser_upload`.
- Los **plazos de revisión** actuales y qué estados ve el usuario mientras tanto.
