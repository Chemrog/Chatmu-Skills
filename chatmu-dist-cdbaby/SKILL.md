---
name: chatmu-dist-cdbaby
description: >
  Distribuye un lanzamiento (single, EP o álbum) en CD Baby usando el navegador
  del propio artista con la extensión Chatmu Browser. Úsala SIEMPRE que el
  usuario pida "subir mi canción a CD Baby", "distribuir en CD Baby", "lanzar
  mi sencillo", "publicar mi EP", "subir el master", o cuando ya tenga cuenta en
  CD Baby y quiera hacer el release sin llenar formularios a mano, aunque no
  mencione la palabra "skill".
compatibility: claude.ai
category: ops
subcategory: distribution
shortDesc: >-
  Sube y prepara un release en CD Baby con el navegador del artista.
tags: [distribution, release, upload, distributor, spotify, apple-music, dsp, distribuir, lanzamiento, cdbaby, global]
version: "1.1"
---

# CD Baby — Distribución de un lanzamiento

**Tipo:** both · **Región:** global · **API:** none · **Riesgo ToS:** high

- Web: https://cdbaby.com
- Login: https://members.cdbaby.com/login
- Dashboard: https://members.cdbaby.com (el botón **Add New Release** apunta a `https://members.cdbaby.com/Album/NewRelease` ✓)
- Precio/plan: de pago **por release** (pago único, sin suscripción) y con extras opcionales. Las cifras cambian por plan, región y fecha, y los videos dan números distintos: **no prometas un precio**.
- Notas: Prohibe robots/spiders. El Member Agreement rige la cuenta.
- Perfil de flujo: self_serve_upload
- Auth detectado: password (en un tutorial, tras entrar pide además una verificación de identidad)
- URL final de login: https://members.cdbaby.com/login
- Verificación: URL verificada; el flujo de abajo sale de tutoriales (ver Estado del flujo).

## Estado del flujo (léelo antes de actuar)

La sección **Flujo** sale de **4 tutoriales de 2026 de canales distintos**, vistos por
subtítulos/audio y por capturas de pantalla. **Está de tutorial, sin probar con una cuenta propia.**
Si la pantalla real no coincide, **manda la pantalla** (`browser_screenshot` + `browser_read`)
y sigue lo que ves, no esta página.

**CD Baby tiene hoy más de un asistente.** Los tutoriales muestran tres generaciones de interfaz, y la
cuenta del usuario puede caer en cualquiera:
- **Asistente nuevo de 5 pasos** (video oficial de CD Baby, dic 2026, con un álbum de demostración, no una cuenta real): *Release Info → Tracks → Distribution → Release Date → revisión*.
- **Asistente anterior con barra de pestañas** (dos tutoriales, feb y may 2026, cuentas reales): *Metadata → Genres/Artist Location → Track Info → Distribution → Monetization → CDB Boost → Artwork → Audio → Overview*.
- **Formulario antiguo con menú lateral** (un tutorial de 2026-03 que parece grabado antes; se ve distinto): solo se usa como apoyo para los campos de datos básicos.
Detecta cuál ves con el primer `browser_screenshot` y sigue el flujo que corresponda.

Fuentes:
1. CD Baby (oficial), *How to Release Your Music with CD Baby*, 2026-12-02 — https://www.youtube.com/watch?v=fIpH3Itn5uM
2. Ottis Lóan, *Como subir mis canciones a plataformas digitales (CD BABY 2026)*, 2026-02-06 — https://www.youtube.com/watch?v=AFbJ9RVB_as
3. Anexx Explains, *How To Distribute Your Song Worldwide via CD Baby (Full Guide 2026)* (en hindi con términos en inglés), 2026-05-02 — https://www.youtube.com/watch?v=EoZ8V2X0gAc
4. Sin Disquera | Artista Independiente Podcast, *Cómo LLENAR la información básica de tu ÁLBUM en CD BABY correctamente*, 2026-03-10 — https://www.youtube.com/watch?v=7K0K-RUFTwA

**✓** = la etiqueta se vio en una captura del video. Sin ✓ = solo se dijo en el audio: confírmala en pantalla.
Las etiquetas van en **inglés** (el idioma original de la interfaz). El video 2 está grabado con la
**traducción automática del navegador** (el autor lo dice), así que sus etiquetas en español no son los
textos reales: si la cuenta del usuario sale traducida, desactiva la traducción del navegador. No vimos
un selector de idioma en la página.

## Regla de oro

Trabajas **en la sesión del propio artista**, con su permiso, **un release a la vez**.
Nunca tipos contraseñas ni datos de tarjeta. Nunca haces acciones masivas.
Cada clic que envíe, guarde, publique o pague **espera el Allow del usuario** en
la página (salvo que haya activado "Let the agent decide"). Si el usuario no está
presente para dar Allow, detente y pídeselo.

Además, en CD Baby:
- **Nunca pagues, ni agregues al carrito, ni aceptes un upsell** (CDB Boost, FastForward, plan Boost Distribution Bundle…)
  sin que el usuario lo pida **con nombre**. El pago lo hace el usuario.
- **Las casillas de monetización y los acuerdos son declaraciones legales.** Social Video Monetization le da a CD Baby el
  derecho **exclusivo** de cobrar por tu música en TikTok, YouTube, Facebook e Instagram (✓ el aviso legal sale en pantalla).
  Léele el texto al usuario y marca solo con su "sí" explícito. Lo mismo con los acuerdos de servicio y la declaración de
  que el audio y la portada son suyos.
- **Los datos de autoría y los porcentajes los da el usuario**: no los inventes ni dejes los que la página autocompleta sin revisarlos.

## Pre-flight (antes de abrir el navegador)

1. `browser_status`. Si no está conectado: dile "Conecta Chatmu Browser en Chrome
   (icono → Connect this browser)" y espera. No sigas sin navegador.
2. Reúne del usuario o del catálogo de Chatmu:
   - Artista principal (nombre **exacto** como está en Spotify y Apple Music; el nombre se compara con los perfiles de las tiendas).
   - **Single, EP o álbum**. Si ya está distribuido antes (por CD Baby u otro), avísale: el audio ya distribuido debe llevar **exactamente los mismos metadatos** (✓ aviso en pantalla) o las tiendas lo rechazan, y un duplicado puede desperdiciar el pago (un tutorial).
   - Título del release y de cada track.
   - Género principal y secundario (+ subgéneros y "mood/style" en el asistente anterior), país del artista (se usa para pagar regalías), idioma de la letra (o "sin letra / instrumental").
   - Fecha de lanzamiento. El video oficial recomienda **al menos 3 semanas** para promocionar, y en la cuenta del tutorial de mayo el calendario solo dejaba elegir desde unas 3 semanas después de hoy. No inventes un mínimo: el selector muestra lo permitido.
   - Sello (opcional; si queda vacío usa el nombre del artista) y titular del copyright (opcional; igual).
   - **UPC**: normalmente "asígnenme uno gratis"; si el usuario ya tiene uno, el suyo. **ISRC**: pedir que CD Baby lo asigne, o el existente si la canción ya salió antes.
   - Por canción: ¿letra explícita?, ¿idioma de la letra o instrumental?, ¿en vivo?, ¿original, cover o dominio público?, y **autores** (nombre, si aportó música y/o letra, **porcentaje de cada uno**, editorial si la hay). Si el tema es de otra persona, tiene que haber **permiso** (un tutorial lo gestionó aparte) y se marca como cover.
   - **IDs/URLs de perfil** del artista en Apple Music, Spotify y YouTube Music, si ya tiene release: se piden para ligar el release al perfil correcto (ver paso de Partner Artist IDs).
   - Audio **WAV o FLAC, estéreo, 44.1 kHz, 16 bits** (✓ el texto de la página y el de la subida de audio del asistente nuevo). Un MP3 no se acepta (un tutorial). Ojo: el master del usuario puede estar a 48 kHz o 24 bits; la página pide 16 bits / 44.1 kHz, así que confirma el formato antes de subir.
   - Portada **cuadrada**. Un tutorial cita 3000×3000 recomendado y 1400×1400 mínimo (la captura de la guía está cortada: confírmalo en la pantalla "Submit artwork"). El formulario valida y avisa del error.
3. Verifica que audio y portada tengan **URL pública HTTPS en el almacenamiento de Chatmu**
   (`data.chatmu.io`, `*.chatmu.io` o R2) para `browser_upload`.

> **`browser_upload` ya no tiene tope de 10 MB.** Con Chatmu Browser 0.1.6 o más reciente, la
> extensión descarga el archivo y lo pasa a la página por partes, así que un WAV master grande
> sube bien **si está en el almacenamiento de Chatmu** (`data.chatmu.io`, `*.chatmu.io` o R2). Si el
> archivo está solo en el disco del usuario, primero hay que subirlo a Chatmu (Chatmu Desktop lo hace
> solo; en la web, el usuario lo adjunta al chat y usas esa URL). Si la extensión es anterior, pide
> al usuario que arrastre el WAV al campo y sigues con el resto.

### Perfil: autoservicio

El artista sube su propio release. Sigue el flujo tal cual; si el dashboard cambia, prioriza las etiquetas visibles.

**Login:** correo y contraseña. El usuario entra y, si la página pide una verificación de identidad, la hace él; el agente espera.

## Flujo

### 1. Permisos y apertura
1. `browser_allow_sites` con `["https://cdbaby.com", "https://members.cdbaby.com"]`
   (máx. 20). Pide al usuario que apruebe en Chrome.
2. `browser_open` en `https://members.cdbaby.com`. Usa `browser_screenshot` al entrar y en cada pantalla nueva.

### 2. Detectar sesión (sin tocar contraseñas)
1. `browser_read`.
2. Si ves "Sign in", "Log in", "Iniciar sesión", un campo `password` o la URL de
   login: **DETENTE**. Dile: "Inicia sesión tú en CD Baby; cuando estés dentro,
   dime 'listo' y sigo." No escribas credenciales.
3. Cuando confirme, `browser_read` otra vez. Si ya está el dashboard (**Dashboard / Albums & Singles / Sales & Reports / Tools & Promotion** ✓), continúa.

### 3. Crear el release
1. En el dashboard, columna **Create** ✓, botón **Add New Release** ✓ (`browser_read` interactiveOnly para el ref y `browser_click`).
2. Pregunta si es **single** o **álbum/EP** (el flujo de álbum es más largo).
3. En el asistente anterior, después aparece una pantalla de planes (✓ **Standard Single** con botón **Select**, y **BOOST Distribution Bundle** como "Best Value!"): elige **Standard** salvo que el usuario pida Boost con nombre. Ver "Cobros opcionales".
4. Si el artista aún no existe, se escribe en el campo del nombre (el icono "+" agrega más artistas); usa el nombre exacto.

Desde aquí sigue el **Flujo A** o el **Flujo B** según la pantalla que veas.

### Flujo A — asistente nuevo de 5 pasos (video oficial, dic 2026)
Arriba hay un indicador de pasos con **Save & Exit** (guarda y sale) y **Continue**. Todo lo de este flujo viene de una demostración de CD Baby con un álbum de ejemplo, no de una cuenta real.

**Paso 1 — RELEASE INFO** ✓. Campos: **Title**, **Primary Artist** (botón *Add Primary Artist*), **Genre** (*Select a Genre…*), **Subgenre** (se activa al elegir género), **Release Information Language**, **Is this a Compilation?** (`No, this is a standard album` / `Yes, this is a compilation`), **Do you have a UPC?** (`No, assign a UPC for free` / `Yes, use my own UPC`), **Record Label (Optional)**, **Copyright Owner (Optional)**. La **portada** se sube en el recuadro grande de la izquierda y se puede **recortar dentro de la ventana de subida** (audio del video). Continúa con **Continue**.

**Paso 2 — TRACKS** ✓. Dos botones: **Upload Track Audio** (✓ indica `WAV / FLAC · Stereo · 44.1 kHz · 16-bit`) y **Start With Track Details** (sirve si aún no hay masters: se llenan los datos y el audio se sube después; las pistas se pueden reordenar). Cada track es un bloque que se abre y muestra **Required Info (n)** ✓ con las secciones **Credits** (Artists, Performers), **Songwriting Details** (Songwriters) y **Recording Details** (versión, etc.) ✓. **Add Performer** abre un panel con **Name** y **Choose a role** ✓. El video dice que hay valores por defecto para no repetir datos en cada pista, y comprobaciones automáticas de calidad antes de enviar. Aquí van autores, ISRC y explícito: usa lo que el usuario dio y **no marques nada que no sepas**. Los nombres exactos de esos campos **no se vieron**: pendiente de validar.

**Paso 3 — DISTRIBUTION** ✓. Cuatro bloques, cada uno con un lápiz para editar: **Platforms** (por defecto "all available platforms"), **Countries** (por defecto mundial), **Social Video Monetization** (en el demo ya sale activado para Meta, TikTok y YouTube: **revísalo con el usuario**, ver Cobros opcionales) y **Collect More Royalties** (interruptor de **CDB Boost**; de pago: déjalo apagado). 

**Paso 4 — RELEASE DATE** ✓. **Release Date** (lápiz para elegir) y **Pre-Orders** (opcional; se elige una fecha de inicio de preventa). El texto de la página menciona **FastForward** (de pago, ver tabla). El botón final es **Review Release** ✓ y la página muestra "CHECKING YOUR RELEASE" ✓ mientras revisa.

**Paso 5 — revisión.** Según el audio del video, hay una página **Overview** con una vista previa de cómo se verá en las plataformas y revisiones automáticas que explican cada error y cómo corregirlo. **No se vio esa pantalla**: pendiente de validar. Pasa al paso 9 (revisión humana).

### Flujo B — asistente anterior con pestañas (feb y may 2026)
Barra superior con las secciones: **Metadata** → **Genres / Artist Location** → **Track Info** → **Distribution** → **Monetization** → **CDB Boost** → **Artwork** → **Audio** → **Overview** ✓. Dentro de **Distribution** hay otra barra: **ISRC**, **Digital Distribution Options**, **Partner Artist IDs**, **Pre-Order**, **Extended Tracks**, **Territory Restrictions**, **Monetization** ✓. La barra tiene scroll horizontal. Cada pantalla termina en **Save and continue** ✓. Lo que pides debe estar listo antes: **el archivo de audio se conserva 21 días** si no se completa y paga el release (✓ aviso en pantalla).

**B1 — Basic Single Information** ✓ (single; para álbum el título dice "Album"). Campos: **Single Language**, **Artist Name** (con "+" para más artistas), **Single Title**, **Release Date** (selector de fecha; ver Pre-flight), **Record Label (Optional)** (✓ "Defaults to artist name if left blank"), **Copyright Owner (Optional)** (igual), **UPC Barcode** con `Give me a free UPC, please` / `I already have a UPC` ✓. Al final hay dos botones: **Pay later** y **Save To Cart** ✓. **Guardar al carrito no es pagar, pero acerca al pago**: pregunta al usuario cuál usar. Un tutorial llegó por error a la página de pago al hacerlo; el pago se hace **al final**, no antes de subir los datos.
   - En el formulario antiguo de menú lateral (un tutorial) aparecen además **¿Álbum recopilatorio?**, **Idioma del álbum**, **Fecha de lanzamiento**, **Sello discográfico**, **Derechos de autor**, y una pregunta de venta digital vs. distribución física: elige la **digital**. Ahí el código de barras se ofrece también "ya tengo uno" / "adquirir uno" (este último de pago): no lo compres sin permiso. Después pide número de discos y de canciones.

**B2 — Genres / Artist Location** ✓. Página **Genres**: "Choose two genres" **Genre #1** y **Genre #2** (cada uno con *Main Category* y *Sub Category*), **Mood/Style** (*Main Category*; un tutorial lo ve como `Type: …`), y **Artist Location** (país). Hay además **Artist Sounds Like** (opcional, "Add Info"). Los dos tutoriales coinciden en que se pide **país del artista** y que los géneros se eligen con cuidado porque de ahí sale cómo se muestra en las tiendas. Elige lo que el usuario diga; si falta un campo requerido, la pantalla **Overview** lo marca con "Info required" ✓.

**B3 — Track Info** ✓. Por canción:
1. **Parental Advisory** (¿incluye contenido lírico explícito?) `No` / `Yes`.
2. **Lyrics language** (select; incluye una opción de **sin letra / instrumental** ✓).
3. **Is this track a Live Version?** `No` / `Yes`.
4. **Composition type**: `Original Composition` / `Cover song` / `Public Domain` ✓ (con el enlace *What about samples and derivative works?*). Un cover o dominio público **no** se sube como original.
5. **SONGWRITER INFORMATION → SONGWRITER BANK** ✓: tabla con los autores de la cuenta; botón **+ ADD NEW SONGWRITER** y, por fila, **+ ADD TO THIS TRACK**. Al añadir uno, pregunta qué aportó (**Music** / **Lyrics**, casillas ✓ según el tutorial en español) y su **porcentaje**; abajo sale **Total ownership: n%** ✓ en rojo mientras no esté completo (**debe sumar 100**).
   - **La página autocompleta al autor con el titular de la cuenta** (dos tutoriales lo notan): revisa **cada** track y **quita o corrige** al autor equivocado antes de guardar (un tutorial: si el tema es de otra persona, bórralo y añade al autor real).
   - Hay también pregunta por **editorial** (un tutorial la contesta "no tengo editor"). Si el usuario tiene editorial, pídele los datos.
   - La web a veces va lenta y no deja seleccionar: refresca; los datos guardados se conservan (un tutorial).

**B4 — Distribution → ISRC** ✓: `I need you to assign an ISRC` / `I have my own ISRC`. El texto de la página dice que CD Baby te da el ISRC **sin costo**.

**B5 — Distribution → Digital Distribution Options** ✓. Hay tres modos (el texto de la captura los muestra en español, traducido): streaming + descargas (el predeterminado), solo descargas, o "todo, incluso gratis". Debajo, una **lista de tiendas con casillas, todas marcadas** ✓ (Amazon Music, Apple iTunes, Deezer, Spotify, Tidal, YouTube Music, Pandora, TME, etc.): "si no desea distribuir a un proveedor, desmarque su casilla". Por defecto déjalas todas, salvo que el usuario quiera excluir alguna. Un aviso dice que socios como 7digital reparten a más plataformas no listadas (por ejemplo Snap).

**B6 — Distribution → Partner Artist IDs** ✓. Tabla **ARTIST NAME / PARTNER PROFILES / STATUS / ACTION** con **Edit** y botón **Continue**. Muestra los perfiles de **Apple Music / iTunes, Spotify y YouTube Music** y el aviso de que el nombre del artista en la tienda debe coincidir **exactamente** con el de CD Baby. Si el artista **ya tiene release**, ahí se enlaza su perfil (sin ese enlace se puede crear un perfil aparte y el release no se junta con el anterior; un tutorial). Pide al usuario los enlaces o IDs; no los busques tú por tu cuenta.

**B7 — Distribution → Pre-Order** ✓ (en español en la captura: "¿Quieres configurar este álbum para preordenarlo?" `No`/`Sí`). Por defecto **No**.

**B8 — Distribution → Extended Tracks**: pregunta si alguna pista dura **más de 10 minutos** (audio de un tutorial; la pantalla no se vio). Normalmente **No**.

**B9 — Distribution → Territory Restrictions** ✓. **Sell my music in:** `All territories/countries` / `Specific territories/countries`. Por defecto todos; la página avisa de que **algunas restricciones no se pueden cambiar**.

**B10 — Monetization** ✓ (**Social Video Monetization**: "Where would you like your music to earn additional money?"). Opciones: **OPT-IN FOR ALL MONETIZATION OPTIONS**, **COLLECT TIKTOK MONEY**, **COLLECT YOUTUBE MONEY**, **COLLECT FACEBOOK & INSTAGRAM MONEY**, o no cobrar adicionales (la captura de este último está en español: "No recaudar ingresos adicionales"). Cada tarjeta trae un **aviso legal** ✓ (derecho exclusivo de cobrar en tu nombre, cancelable). La de YouTube avisa de que **no se puede monetizar música con samples o loops libres de regalías** ✓. Debajo, **Lista de canciones y elegibilidad** ✓ (por pista). **Aquí no marques nada sin el "sí" del usuario.** Si alguien más sube la música a esas plataformas con otro distribuidor o el usuario usa la suya en sus propios videos, puede toparse con reclamaciones: explícaselo antes. Después puede aparecer **Clip selection** ✓: `Use default for all tracks (first 60 seconds)` / `Customize clips` (el aviso dice que los clips son de 60 s y hoy solo van a TikTok; en la captura está en español). Déjalo en el predeterminado.

**B11 — CDB Boost** ✓: pantalla ofreciendo regalías mecánicas (The MLC), de ejecución digital y de licencias de sincronización. Hay una casilla de **opt-in a todas las opciones** y tarjetas por tipo. **Es de pago: sigue sin Boost** (un tutorial usa "Continue without CDB Boost"; el botón no se vio).

**B12 — Artwork** ✓ (**Submit artwork**): "Follow these guidelines to avoid inspection delays", con **requisitos mínimos** en negritas y un enlace al Help Center. `browser_upload` de la portada. Revisa la vista previa.

**B13 — Audio** ✓ (**Submit audio**). Texto de la página: WAV o FLAC, estéreo, 44.1 kHz, 16 bits; "puede que no puedas revisar el audio una vez subido, sube los finales en el orden correcto"; se guarda **21 días** si no se paga. Por pista hay **Choose File** y, tras subir, el nombre del archivo con ✓ y **REMOVE TRACK**. `browser_upload` del WAV y espera a que aparezca el ✓. Verifica que el archivo mostrado es el track correcto.

**B14 — Overview** ✓ (resumen del título). Lista secciones (Tracks and Audio, Distribution, Social Video Monetization, CDB Boost, Service Agreements…) y a la derecha el estado: **SERVICE AGREEMENTS**, **RELEASE REQUIREMENTS**, **UNPAID/PAID**, **INSPECTION**, **PARTNER DELIVERY** ✓. Los campos pendientes aparecen con **Info required** en rojo (✓ leyenda: completo / requerido / opcional / pendiente). Un tutorial: hay que **aceptar los acuerdos de servicio** y escribir un nombre real: es una **declaración legal del usuario**, no la hagas tú. Para terminar hay **Add to cart** y **Pay now, Finish later** ✓.

### 9. Revisión humana (obligatoria) y envío
1. `browser_read` y `browser_screenshot` de la pantalla de resumen (Overview / Review Release).
2. Resume al usuario en 5 líneas: título, artista, tracks (con autores y porcentajes), fecha, tiendas y monetización elegida, y **extras de pago marcados (deben ser ninguno)**.
3. Pregunta: "¿Lo envío así?" y espera un sí explícito. En el asistente anterior, al terminar aparece el cuadro ✓ **"Is your title also ready for distribution?"** con tres opciones: `YES, I AM READY`, `No, I will pay now and finish my release later`, `No, I want to review my information`. **Elige solo la que el usuario diga**.
4. **El envío a revisión va junto al pago.** Un tutorial: tras pagar, sale "Congratulations! You're in line for inspection" (✓ en español, con una oferta de **FastForward**: ofrécela al usuario y, si no la pide, usa el botón de rechazo). **No hagas el pago tú**: déjale el carrito o el checkout y espera a que lo confirme.
5. No reintentes si el usuario dice que no: pregunta qué corregir.

### 10. Cierre
- Reporta: título, artista, fecha y que **quedó en la cola de inspección** (CD Baby revisa que todo esté en orden antes de enviarlo a las tiendas; la ficha pasa de **INSPECTION** a **PARTNER DELIVERY**).
- Qué sigue (de los tutoriales): la revisión puede encontrar problemas y avisarte, por eso conviene subir con tiempo; un tutorial dice que CD Baby tarda **de 15 a 20 días como mínimo** (un tutorial).
- Recuérdale revisar el correo de confirmación y, si el release ya existía en otro distribuidor, que **no puede subirse dos veces**.
- Los cambios de monetización se pueden hacer **después** desde el panel **Social Video Monetization** (✓ en el dashboard, bajo **Manage**).

## Cobros opcionales (no marcar, ni pagar, sin petición expresa)

| Opción | Qué es |
|---|---|
| BOOST Distribution Bundle (pantalla de planes del asistente anterior) ✓ | Plan más caro que Standard Single. Incluye el cobro de regalías de CDB Boost. De pago. |
| CDB Boost ✓ | Cobra regalías mecánicas (The MLC), de ejecución digital y licencias de sincronización no exclusivas; el video oficial dice que es para EE. UU. De pago por release. |
| CDB FastForward ✓ | Prioridad en la fila de inspección y soporte con tickets prioritarios por un año. De pago. Se ofrece en la pantalla de revisión y justo tras el pago. |
| Código de barras (UPC) comprado | En el formulario antiguo se ofrece comprar uno; en los asistentes actuales **se asigna gratis** (✓ opción `assign a UPC for free`). No lo compres. |
| Social Video Monetization ✓ | No cuesta por adelantado, pero concede derechos exclusivos de cobro y puede causar reclamaciones. Solo con el "sí" del usuario. |

Los precios **cambian por región, plan y fecha** (los tutoriales dan cifras en dólares y en euros y distintas entre sí): no cites ninguna.

## Después del envío (opcional, a petición del usuario)

- **Cambios de monetización**: panel **Social Video Monetization** del dashboard.
- **Ver estado**: **Albums & Singles** ✓ (menú superior) lista los lanzamientos y su ficha de estado.
- **Pitch a Spotify** y herramientas de marketing: se hacen fuera de este flujo (Spotify for Artists, Show.co, HearNow ✓ en el dashboard). No los uses sin que lo pida el usuario.
- **Covers**: un tutorial de Ottis Lóan trata solo covers (https://www.youtube.com/watch?v=ubhYcg-MMQE, 2026-04-29); **no lo vimos**: pendiente de validar antes de ofrecer subir covers.

## Troubleshooting
- **La página cambió:** vuelve a `browser_read` y `browser_screenshot`; no uses refs viejos. Puede ser que tu cuenta tenga el asistente nuevo (Flujo A) o el anterior (Flujo B).
- **No aparece el botón:** `browser_scroll` y `browser_read` de nuevo; la barra de pasos tiene scroll horizontal.
- **Error de metadata:** lee el mensaje exacto y corrige solo ese campo. La pantalla Overview marca lo que falta con **Info required**.
- **Autor equivocado en un track:** la página autocompleta al titular de la cuenta; bórralo y añade al autor real (paso B3).
- **Total ownership distinto de 100%:** ajusta los porcentajes; no deja continuar.
- **El WAV no sube:** confirma que la URL esté en el almacenamiento de Chatmu (`data.chatmu.io`, `*.chatmu.io` o R2) y que Chatmu Browser sea 0.1.6 o más reciente; revisa también que sea **WAV/FLAC estéreo 44.1 kHz 16 bits**. Si la extensión es anterior o el archivo solo está en el disco del usuario, que lo arrastre él al campo y tú continúas.
- **Audio ya distribuido antes:** debe usar exactamente los mismos metadatos; si no, las tiendas lo rechazan.
- **Sesión expirada o verificación de identidad:** vuelve al paso 2.
- **Etiquetas en español raro:** el navegador del usuario está traduciendo la página; apaga la traducción.
- **Sale un cuadro de ofertas (FastForward, Boost):** ciérralo o recházalo; no lo aceptes.
- **Pago/checkout:** si hay que pagar, **detente** y deja que el usuario pague. Nunca ingreses tarjetas.

## Éxito
El release queda en la cola de inspección (**INSPECTION** en la ficha del release) y luego pasa a **PARTNER DELIVERY**.
Si CD Baby manda correo de confirmación, recuérdale revisarlo.

## Pendiente de validar con una cuenta real
Esto salió solo de tutoriales. Cuando alguien con cuenta corra el flujo con Chatmu Browser, confirma o corrige:
- **Cuál asistente (A o B) ve una cuenta nueva** hoy y si el B sigue existiendo.
- Los campos exactos de **Track details** del asistente nuevo (autores, ISRC, explícito, versión) y la pantalla de **revisión final / pago**.
- Las medidas de la portada y el botón exacto de salida de **CDB Boost**.
- Qué hace cada botón al final (`Pay later`, `Save To Cart`, `Add to cart`, `Review Release`): cuál envía a inspección y si se puede **enviar sin pagar** (nada indica que se pueda).
- El flujo de **EP/álbum de varios tracks** en la cuenta real y el de **covers**.
- Si en alguna cuenta hay selector de idioma.
