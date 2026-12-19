---
name: chatmu-dist-amuse
description: >
  Distribuye un lanzamiento (single, EP o álbum) en Amuse usando el navegador
  del propio artista con la extensión Chatmu Browser. Úsala SIEMPRE que el
  usuario pida "subir mi canción a Amuse", "distribuir en Amuse", "lanzar
  mi sencillo", "publicar mi EP", "subir el master", o cuando ya tenga cuenta en
  Amuse y quiera hacer el release sin llenar formularios a mano, aunque no
  mencione la palabra "skill".
compatibility: claude.ai
category: ops
subcategory: distribution
shortDesc: >-
  Sube y publica un release en Amuse con el navegador del artista.
tags: [distribution, release, upload, distributor, spotify, apple-music, dsp, distribuir, lanzamiento, amuse, global]
version: "1.1"
---

# Amuse — Distribución de un lanzamiento

**Tipo:** artist · **Región:** global · **API:** none · **Riesgo ToS:** medium

- Web: https://www.amuse.io
- Login: https://artist.amuse.io/login
- Dashboard (Music): https://artist.amuse.io/studio/music/ (visto en la barra de dirección de un tutorial)
- Nuevo release: `https://artist.amuse.io/releases/new` (visto en un tutorial; sin sesión llevará al login)
- Precio/plan: de pago anual con varios planes. Lo que se ofrece cambia por plan y país (plazo mínimo de fecha, Store Sync, comisión de Content ID): **no prometas precios ni ventajas**; lo que muestre la pantalla manda.
- Perfil de flujo: self_serve_upload
- Auth detectado: form
- URL final de login: https://artist.amuse.io/login
- Verificación: URL de login verificada. El resto sale de tutoriales (abajo).

## Estado del flujo (léelo antes de actuar)

La sección **Flujo** sale de **3 tutoriales de 2026 de canales distintos**, vistos por audio y
por capturas de pantalla. **Es de tutorial, sin probar con una cuenta propia.**
Si la pantalla real no coincide, **manda la pantalla** (`browser_screenshot` + `browser_read`)
y sigue lo que ves, no esta página.

Fuentes:
1. Anexx Explains, *How to Distribute Your Song via Amuse!*, 2026-06-14 — https://www.youtube.com/watch?v=ngbKuVRkDio (web en navegador, narrado en hindi; solo se usaron las capturas)
2. Ewela Emmanuel, *How to Upload Your Music on All Platforms Using Amuse 2026*, 2026-10-19 — https://www.youtube.com/watch?v=wR_NAvKhfJA (**app móvil de Amuse**, no la web)
3. AI Music Maverick, *How To Release AI Music With Amuse*, 2026-10-29 — https://www.youtube.com/watch?v=zY0YYB_Y5wA (capturas de pantalla del formulario con datos privados tapados)

**✓** = la etiqueta se vio en una captura del video. Sin ✓ = solo se dijo en el audio: confírmala en pantalla.
Las etiquetas están en **inglés**. Si la cuenta del usuario sale en otro idioma, busca por significado
(no se vio en ningún video cómo cambiar el idioma: pendiente de validar).

**Web vs app:** Chatmu Browser solo maneja la **web** (`artist.amuse.io`). La app móvil tiene los mismos
pasos con nombres un poco distintos (ver "Discrepancias"); no se puede automatizar desde ahí.

## Regla de oro

Trabajas **en la sesión del propio artista**, con su permiso, **un release a la vez**.
Nunca tipos contraseñas ni datos de tarjeta. Nunca haces acciones masivas.
Cada clic que envíe, guarde, publique o pague **espera el Allow del usuario** en
la página (salvo que haya activado "Let the agent decide"). Si el usuario no está
presente para dar Allow, detente y pídeselo.

Además, en Amuse:
- **Nunca marques un extra de pago o con comisión** (ver tabla "Cobros opcionales") sin que el usuario lo pida con nombre.
- **La casilla final** ("I hereby guarantee that I own the rights to distribute and monetize all contents of this release") ✓
  **es una declaración legal del artista**. No la marques tú: léele el texto y márcala solo con su "sí" explícito.
- **Las preguntas de origen, voces, explícito y créditos se responden con la verdad** (ver paso 5). Si dudas, pregunta al usuario.
- **No subas un cover como si fuera propio**: la pregunta "Track origin" existe para eso.

## Pre-flight (antes de abrir el navegador)

1. `browser_status`. Si no está conectado: dile "Conecta Chatmu Browser en Chrome
   (icono → Connect this browser)" y espera. No sigas sin navegador.
2. Reúne del usuario o del catálogo de Chatmu:
   - Artista principal (nombre exacto como debe aparecer).
   - Cuántas canciones: 1 = single; más = EP/álbum (la pantalla dice "1 track (Single)" ✓).
   - Título del release y de cada track. Mantén el título **limpio**: según un tutorial, Amuse rechazó un
     subtítulo con género o palabras clave (ver Troubleshooting).
   - **Un solo género** (la lista es de una sola selección) y el idioma del título.
   - ¿Ya salió antes? Si es un lanzamiento nuevo, "No". Si viene de otra distribuidora, el **ISRC existente** y su fecha original.
   - Fecha: "lo antes posible" o una fecha. El plazo mínimo para fechar depende del plan (un tutorial vio 7 días en su plan; otro dice 14 días; otro, unas dos semanas). No inventes un mínimo: el selector muestra el primer día permitido.
   - Sello: el campo **Label** puede venir ya relleno y bloqueado (candado ✓) o vacío; no lo cambies si está bloqueado.
   - Créditos por canción: **al menos un intérprete (performer) y un productor**, más compositor y letrista si aplica. Nombre y apellido reales (el campo no admite nombres de banda).
   - Año de grabación (se propone el actual), versión (opcional), ISRC (opcional: si no hay, Amuse lo asigna).
   - ¿Tiene voces? ¿Es explícita? ¿Letra? (opcional; solo para tracks con voces; debe coincidir con lo que se canta).
   - ¿Hay **música, voces o letra generadas por IA**? Hay que decirlo con la verdad (ver paso 5).
   - Audio **WAV o FLAC**, estéreo, **mínimo 16 bits / 44,1 kHz y máximo 24 bits / 192 kHz** ✓ (texto de la app).
   - Portada **cuadrada JPG o PNG**, **mínimo 1400×1400 px (se recomienda 3000×3000)** ✓. Solo puede llevar el nombre del artista, el título del release o ambos: **sin otro texto, logos ni usuarios de redes** ✓.
3. Verifica que audio y portada tengan **URL pública HTTPS en el almacenamiento de Chatmu**
   (`data.chatmu.io`, `*.chatmu.io` o R2) para `browser_upload`.

> **`browser_upload` ya no tiene tope de 10 MB.** Con Chatmu Browser 0.1.6 o más reciente, la
> extensión descarga el archivo y lo pasa a la página por partes, así que un WAV master grande
> sube bien **si está en el almacenamiento de Chatmu** (`data.chatmu.io`, `*.chatmu.io` o R2). Si el
> archivo está solo en el disco del usuario, primero hay que subirlo a Chatmu (Chatmu Desktop lo hace
> solo; en la web, el usuario lo adjunta al chat y usas esa URL). Si la extensión es anterior, pide
> al usuario que arrastre el WAV al campo y sigues con el resto.

### Perfil: autoservicio

El artista sube su propio release. Sigue el flujo tal cual; si la pantalla cambia, prioriza las etiquetas visibles.

**Login:** formulario de Amuse. El usuario entra; el agente espera.

## Flujo

El asistente de la web tiene **5 pasos** en la barra de arriba ✓: **Release Details → Cover Art → Track List →
Delivery Options → Review**. Abajo hay siempre un resumen del release y los botones `BACK` / `NEXT` ✓.
Usa `browser_screenshot` al entrar a cada paso: hay botones y avisos que el HTML no etiqueta.

### 1. Permisos y apertura
1. `browser_allow_sites` con `["https://www.amuse.io", "https://artist.amuse.io"]`
   (máx. 20). Pide al usuario que apruebe en Chrome.
2. `browser_open` en `https://artist.amuse.io/studio/music/`.

### 2. Detectar sesión (sin tocar contraseñas)
1. `browser_read`.
2. Si ves "Sign in", "Log in", un campo `password` o la URL de login: **DETENTE**. Dile:
   "Inicia sesión tú en Amuse; cuando estés dentro, dime 'listo' y sigo." No escribas credenciales.
3. Cuando confirme, `browser_read` otra vez. Debe verse el menú lateral ✓ (**Music**, Music video, Artist, Insights, Tools, Member Offers)
   y arriba **Invite & Earn**, **Wallet**, **Account**.

### 3. Crear el release
1. En el menú lateral, el botón amarillo **`RELEASE`** ✓ → elige **Music release** (según el audio de los tutoriales; confirma el nombre exacto en pantalla).
2. Se abre el asistente (`/releases/new`). Si la cuenta tiene varios artistas, asegúrate de estar en el correcto (el nombre sale arriba en el menú lateral).

### 4. Paso "Release Details"
Antes de cada `browser_type`/`browser_select` haz `browser_read`: **los refs cambian**.
- **Release Title** ✓ — el título del release (en un single, será también el del track). Sin géneros ni palabras clave extra.
- **Label** ✓ — puede venir relleno y bloqueado (candado); si está vacío, déjalo así salvo que el usuario diga otro.
- **Genre** ✓ — lista desplegable de **una sola** selección con "grupo / subgénero" (p. ej. `Electronic / Funk Carioca/Baile Funk`). Elige el más cercano y honesto.
- **What language is your release title in?** ✓ — idioma del título (no necesariamente el de la letra).
- **Has this release been released before?** ✓ (`Yes` / `No`; un tutorial lo ve como "distributed before") — `No` si es nuevo.
  Si `Yes`, es otro caso (catálogo que viene de otra distribuidora): usa los datos originales y el ISRC existente.
- `NEXT` ✓.

### 5. Paso "Cover Art"
1. Zona "Drag and drop your cover art here" con botón **`BROWSE IMAGES`** ✓: `browser_upload` de la portada.
2. Verás los requisitos ✓: cuadrada JPG/PNG, mínimo 1400×1400 (3000×3000 recomendada), nítida, solo nombre del artista y/o título,
   sin otro texto, logos ni usuarios de redes. Un aviso rojo dice que si no cumple, **el release será rechazado** ✓.
3. Una vez cargada aparece la resolución ("Image resolution: …") ✓ y los botones **`REPLACE COVER ART`** y **`GENERATE ARTWORK`** ✓.
   **No uses Generate Artwork**: la portada es la del usuario.
4. `NEXT`.

### 6. Paso "Track List"
1. Zona de arrastre con **`BROWSE AUDIO`** ✓: `browser_upload` del WAV/FLAC. En un álbum, sube cada canción.
2. Cada track sale en la lista con un número, un asa para **reordenar** ✓ y un reproductor ✓ para comprobar que el archivo es el correcto. Espera a que termine la carga.
3. Abre el track (clic en la fila). Se abre el panel **"Track details"** con **4 pasos** ("Step 1 of 4" … ✓):

**Paso 1 de 4 — datos del track**
- **Track Title** ✓ (en un single sale bloqueado con candado, heredado del release; en un álbum, el primer track puede heredar el título del álbum: corrígelo).
- **What language is your track title in?** ✓ · **Recording year** ✓ (propone el año actual) · **Version (optional)** ✓.
- **ISRC (optional)** ✓ (formato mostrado `CCXXXYYNNNNN`) — vacío si es nuevo (la distribuidora lo asigna); el existente si ya salió.
- **Vocals** ✓ — "Does this track contain any singing, rapping, or other vocals?" `Yes` / `No`. Si hay voces, aparece también el idioma de la letra (solo audio).
- **Explicit Content** ✓ (con ayuda "?"): en una captura salen `Explicit` / `Clean version` / `Not explicit` ✓
  ("Clean version" = hay otra versión con groserías). Marca lo que sea verdad: **no marques "limpio" para que lo acepten más fácil**.

**Paso 2 de 4 — Lyrics (optional)** ✓
- Interruptor **"Add lyrics to this track"** ✓ ("You can add lyrics to tracks with vocals" ✓). Es opcional.
- Si se activa, aparece **"Lyrics requirements"** ✓. Resumen: deben coincidir con lo que se oye; repetir las líneas completas
  (nada de "2x"); saltos de línea y de sección; cada línea empieza con mayúscula; sin punto ni coma al final de línea;
  sin nombres de vocalistas; escritas tal como se cantan, incluidas las groserías.

**Paso 3 de 4 — origen, Content ID y TikTok**
- **Track origin** ✓: `Original` ("the original recording of this song, or a remix of my own song") / `Cover` (la canción es de otra persona).
  Un cover exige tratamiento aparte y derechos de terceros: **no lo marques como Original para ahorrar pasos**.
- **Content ID (optional)** ✓ — casilla/interruptor **"Protect with Content ID"**. **Déjalo desmarcado** (tiene comisión según el plan ✓ y exige derechos exclusivos
  sobre todo el audio, incluido cualquier beat o sample ✓). Según un tutorial, Amuse **excluye de Content ID los lanzamientos hechos con IA**.
- **TikTok Start Time (optional)** ✓ — casilla **"Add TikTok start time"** ✓. Si el usuario quiere elegir dónde empieza el fragmento, se indican minutos y segundos; si no, déjala desmarcada (empieza en 00:00).

**Paso 4 de 4 — créditos y reparto** (botón final **`FINISH`** ✓)
- **Performer credits** ✓ → **Add performer role**: "Credit at least one person that performed on the recording. One individual can have multiple roles, but don't enter band names here" ✓.
  Campos: **Role** ✓ (lista con casillas: Vocals, Violin, etc. ✓), **First Name** ✓, **Last Name** ✓, botones `CANCEL` / `ADD` ✓.
- **Production credits** ✓ → `+ ADD CONTRIBUTOR` ✓. En la ficha "Production profile" ✓: Role, First name, Last name y botón `ADD CONTRIBUTOR TO TRACK` ✓. Pide **al menos una persona de producción o ingeniería**; el crédito "Producer" se asigna aparte ✓.
- **Songwriter credits** ✓ → `+ ADD WRITER` ✓ (roles vistos: `Composer` ✓; el audio menciona `Lyricist`). Un tutorial dice que sin al menos un compositor no se activa `FINISH` (solo audio).
- **Royalty split** ✓ → `+ ADD SPLIT` ✓: reparto por persona (se ve "100.00 %" ✓). **Los porcentajes deben sumar 100.**
- **Marca de IA en los créditos** ✓: junto a roles como "Vocals" hay un interruptor **"Generated by AI"** ✓. Texto de la página ✓: *se puede
  acreditar qué partes se generaron con IA, se mostrará en ciertas tiendas, y no cambia el proceso de revisión ni las políticas*.
  Si el usuario usó IA para música, voces o letra, **actívalo donde aplique**; si no sabe, pregúntale cómo se hizo. **Nunca lo omitas para ahorrar pasos.**
- `FINISH` cierra el panel. Hay indicadores de progreso por canción: revisa que no falte ninguna sección.
- **En un álbum se repite todo por cada canción**: un tutorial no encontró opción de "aplicar a todas". No des por hecho que los créditos son iguales.
4. Cuando todos los tracks estén completos, `NEXT` (queda activo solo entonces).

### 7. Paso "Delivery Options"
- **Music Stores** ✓ — por defecto `All available`; al abrirlo sale la lista **"Music Stores"** con `Select all` y casillas (Spotify, Apple Music, YouTube Music, Deezer, TIDAL, NetEase Cloud Music, Amazon… ✓) y botón `SAVE` ✓. **Pregunta al usuario** si quiere todas; que aparezca una tienda no garantiza que acepte el release (según un tutorial, para música con IA hay restricciones por tienda y conviene leer las condiciones vigentes).
- **Countries** ✓ — por defecto `All available`. Solo restringe si el usuario lo pide.
- **Store Sync** ✓ — casilla que entrega el release automáticamente a **tiendas futuras**. En una cuenta salió como
  "**Enable Store Sync** … Included in the Artist owner's plan" ✓ y en otra como "Automatically deliver release to future stores" **con un cargo único** y "or upgrade your plan" ✓.
  **Depende del plan: no la marques sin que el usuario lo pida.**
- **Release Timing** ✓ — `Release as soon as possible` ("goes live as soon as stores accept it") o `Select a release date` ("required for playlist pitching, pre-saves, timed releases…") ✓.
  Con fecha aparece **Release Date** ✓ con una leyenda del tipo "You can schedule your release to go live in 7 days on the … plan. The earliest date is …" ✓ (el plazo cambia por plan). Pregunta al usuario cuál quiere; si quiere pre-save o pitch a playlists, que fije fecha con margen.
- `NEXT`.

### 8. Paso "Review" y envío
1. `browser_screenshot` + `browser_read`. Verás ✓: la lista de tracks y un resumen del tipo "1 track (Single)", "N music services (… stores)",
   "N Countries (0 excluded)" y **"Estimated release on …"**, más un aviso: Amuse revisará el release y escribirá por correo en pocos días hábiles si hay algo que corregir ✓.
2. Resume al usuario en 5 líneas: título, artista, tracks, fecha, tiendas y extras marcados (deben ser ninguno).
3. Abajo hay la casilla ✓ **"I hereby guarantee that I own the rights to distribute and monetize all contents of this release."**
   Es una declaración suya: léesela y **márcala solo con su "sí" explícito**. Mientras no se marca, `SUBMIT` ✓ está desactivado.
4. Pregunta "¿Lo envío así?" y espera un sí explícito. Avisa antes: "Voy a enviar el release; te va a pedir Allow en la página."
5. `SUBMIT`. Si el usuario dice que no, no reintentes: pregunta qué corregir.
6. Tras enviar aparece una pantalla ✓ "Promote your release … was successfully submitted" con una oferta de **Promote** (`TRY FOR FREE`).
   **No la abras**: es una oferta de promoción, no parte del envío.

### 9. Cierre
- En **Music** (`/studio/music/`) el release muestra una barra de estado ✓ **Received → In Review → Delivered** ("Sent to stores"), con la fecha de subida, el tipo (Single), "Release: As soon as possible" o la fecha, "Delivered to stores" y el **UPC** ("Available on approval" hasta que lo aprueban ✓).
- Reporta: título, artista, fecha elegida y "enviado a Amuse, en revisión".
- Qué sigue (de los tutoriales): primero revisa el equipo de Amuse, después cada tienda; no todas publican el mismo día. En un caso visto en pantalla, un release "As soon as possible" subido el 10 de junio de 2026 figuraba entregado a tiendas el 11 de junio ✓; los narradores hablan de uno o dos días, pero **no es una promesa**.
- Recuérdale revisar el correo: si hay algo que corregir, escriben ahí.

## Cobros opcionales (no marcar sin petición expresa)

| Opción | Qué es |
|---|---|
| Protect with Content ID ✓ | Reclama ingresos de contenido de usuarios en YouTube y TikTok. Con comisión según plan; exige derechos exclusivos del audio. Un tutorial dice que se excluyen los lanzamientos de IA. |
| Store Sync ✓ | Entrega automática a tiendas nuevas. Según el plan: incluida o con cargo único. |
| Promote ✓ ("TRY FOR FREE") | Pre-save propio y anuncios en Facebook e Instagram. Se ofrece al terminar el envío. |
| Adelanto de regalías en Wallet | Un tutorial vio una oferta de adelanto con una comisión alta. **No tocar**; es decisión financiera del usuario y fuera de este flujo. |
| Ofertas de Member Offers / Tools ✓ | Descuentos de socios (merch, copyright, mastering…). No son parte del release: no abrir. |

Los precios y las comisiones **cambian por plan y país**: no cites cifras.

## Troubleshooting
- **La página cambió:** vuelve a `browser_read` y `browser_screenshot`; no uses refs viejos.
- **No encuentras un botón:** `browser_screenshot`, `browser_scroll` y `browser_read` otra vez; el panel "Track details" y la lista "Music Stores" se abren encima y tienen su propio scroll.
- **`NEXT` / `FINISH` / `SUBMIT` desactivado:** falta algún campo o sección (créditos, compositor, casilla final). Mira los indicadores de progreso y el mensaje de la página.
- **Portada rechazada por tamaño:** el mínimo es 1400×1400 y se recomienda 3000×3000; redimensiónala (cuadrada) y vuelve a subirla.
- **Aviso de que el nombre del artista en la portada no coincide con el de los detalles** (un tutorial): quita de la portada y del título cualquier subtítulo, género o palabra clave extra; deja solo artista y título como están en los datos aceptados. Según ese tutorial, hubo que quitarlo **de las dos partes**.
- **Error de metadata:** lee el mensaje exacto y corrige solo ese campo.
- **Sesión expirada:** vuelve al paso 2.
- **El WAV no sube:** confirma que la URL esté en el almacenamiento de Chatmu (`data.chatmu.io`, `*.chatmu.io` o R2) y que Chatmu Browser sea 0.1.6 o más reciente; si es anterior o el archivo solo está en el disco del usuario, que lo arrastre él al campo y tú continúas.
- **Audio de otra versión:** la página no lo detecta; usa el reproductor y confirma con el usuario que sube el master final.
- **Pago/checkout:** si hay que pagar (suscripción, Store Sync…), **detente** y deja que el usuario pague. Nunca ingreses tarjetas.

## Discrepancias entre fuentes (qué se dejó y por qué)
- **Nombres de pasos:** la web dice `Cover Art` y `Review` ✓; la app móvil dice `Artwork` y `Submit` ✓. Se usan los de la web.
- **Plazo mínimo de fecha:** 7 días en un plan (captura ✓), 14 días en otro tutorial (audio), unas dos semanas en el tercero. Se dejó "depende del plan".
- **Store Sync:** incluida en un plan y de pago único en otro. Se trata como extra a no marcar.
- **Content ID:** casilla en la web, interruptor en la app. Ambos desmarcados por defecto.
- **Explicit:** una captura muestra tres opciones (Explicit / Clean version / Not explicit); otra solo muestra "Explicit" antes de responder las voces. Se deja lo que muestre la pantalla.
- **Label:** vacío en una cuenta, relleno y bloqueado en otra.

## Éxito
El release queda en la barra **Received / In Review** en Music, con tipo, fecha y UPC pendiente, y la pantalla de envío dice
"was successfully submitted". Si Amuse manda correo de confirmación o de correcciones, recuérdale revisarlo.

## Pendiente de validar con una cuenta real
Esto salió solo de tutoriales. Cuando alguien con cuenta corra el flujo con Chatmu Browser, confirma o corrige:
el nombre exacto del botón tras `RELEASE` (Music release), si `/releases/new` abre directo, cómo se ve el
selector de tipo (single/EP/álbum) y si un álbum pide algo más, el desplegable de idioma del titular, las etiquetas del
selector de fecha y de hora de lanzamiento, la opción de pre-save, cómo se sube la letra con saltos de sección, el
interruptor "Generated by AI" en los roles de producción y composición, el plazo mínimo real de fecha según el plan,
cómo cambiar el idioma de la interfaz, si el panel "Track details" admite `browser_upload` del audio y si el envío por
Chatmu Browser dispara algún aviso anti-bot.
