---
name: chatmu-dist-distrokid
description: >
  Distribuye un lanzamiento (single, EP o álbum) en DistroKid usando el navegador
  del propio artista con la extensión Chatmu Browser. Úsala SIEMPRE que el
  usuario pida "subir mi canción a DistroKid", "distribuir en DistroKid", "lanzar
  mi sencillo", "publicar mi EP", "subir el master", o cuando ya tenga cuenta en
  DistroKid y quiera hacer el release sin llenar formularios a mano, aunque no
  mencione la palabra "skill".
compatibility: claude.ai
category: ops
subcategory: distribution
shortDesc: >-
  Sube y publica un release en DistroKid con el navegador del artista.
tags: [distribution, release, upload, distributor, spotify, apple-music, dsp, distribuir, lanzamiento, distrokid, global]
version: "1.1"
---

# DistroKid — Distribución de un lanzamiento

**Tipo:** artist · **Región:** global · **API:** none · **Riesgo ToS:** high

- Web: https://distrokid.com
- Login: https://distrokid.com/signin
- Dashboard: https://distrokid.com/dashboard
- **Formulario de subida: https://distrokid.com/new/** (sin sesión redirige a `/signin/?forward=/new/`)
- Precio/plan: de pago anual. Los tutoriales de 2026 citan cifras distintas y cambia por plan y región: **no prometas un precio**.
- Notas: Prohibe 'high volume, automated, or electronic means… robots, spiders or scripts'. Terminación at-will.
- Perfil de flujo: self_serve_upload
- Auth detectado: password+email+google+apple+sso
- Verificación: dominio y login confirmados con Chatmu Browser (nov 2026): `/new/` redirige a `/signin/`.

## Estado del flujo (léelo antes de actuar)

La sección **Flujo** sale de **3 tutoriales de 2026 de canales distintos**, vistos por
audio y por capturas de pantalla. **Está de tutorial, sin probar con una cuenta propia.**
Si la pantalla real no coincide, **manda la pantalla** (`browser_screenshot` + `browser_read`)
y sigue lo que ves, no esta página.

Fuentes:
1. Gee Man, *How to upload and release a song with Distrokid in 2026*, 2026-11-06 — https://www.youtube.com/watch?v=5-cj6D1Jikg
2. Spotify Music Marketing, *DistroKid Step by Step: How to Upload & Optimize Your Music (2026)*, 2026-05-24 — https://www.youtube.com/watch?v=2YbsqTue_YM
3. ZigZag Production Studio, *How to Release AI Music on DistroKid*, 2026-09-01 — https://www.youtube.com/watch?v=U6mzzuGaRj4

**✓** = la etiqueta se vio en una captura del video. Sin ✓ = solo se dijo en el audio: confírmala en pantalla.
Las etiquetas están en **inglés**; si la cuenta del usuario está en otro idioma (en su sesión salió en
español), cambia el selector de idioma del pie de página a English o busca por significado.

## Regla de oro

Trabajas **en la sesión del propio artista**, con su permiso, **un release a la vez**.
Nunca tipos contraseñas ni datos de tarjeta. Nunca haces acciones masivas.
Cada clic que envíe, guarde, publique o pague **espera el Allow del usuario** en
la página (salvo que haya activado "Let the agent decide"). Si el usuario no está
presente para dar Allow, detente y pídeselo.

Además, en DistroKid:
- **Nunca marques un extra de pago** (ver tabla "Cobros opcionales") sin que el usuario lo pida con nombre.
- **Las casillas finales son declaraciones legales del artista** (que tiene los derechos, que no usa
  servicios de promoción…). No las marques tú: léele el texto y márcalas solo con su "sí" explícito.
- **La pregunta de IA se responde con la verdad** (ver paso 6). Si dudas, pregunta al usuario.

## Pre-flight (antes de abrir el navegador)

1. `browser_status`. Si no está conectado: dile "Conecta Chatmu Browser en Chrome
   (icono → Connect this browser)" y espera. No sigas sin navegador.
2. Reúne del usuario o del catálogo de Chatmu:
   - Artista principal (nombre exacto). Si ya publicó con ese nombre, DistroKid lo reconoce ("Artist already on Spotify?").
   - **Cuántas canciones**: 1 = single; más de 1 = álbum/EP.
   - Título del release y de cada track; si hay *featured artist* o "version info" (radio edit, 12" version…).
   - Género principal y secundario (opcional), idioma. Para que salga en **Beatport** el género debe ser **Electronic** y es una tienda de pago extra.
   - Fecha de lanzamiento. Los tutoriales recomiendan **subirlo con antelación** (uno dice 3 a 4 semanas) para poder pitchear a Spotify. No inventes un mínimo: el selector de fecha muestra las fechas permitidas.
   - Sello: el campo "Record label" se llena con texto; un tutorial dice que un sello propio requiere un plan superior y que sin él sale como DistroKid.
   - **Nombre real de cada compositor** (obligatorio, también para música con IA) y su rol (música, letra).
   - **Créditos de Apple Music**: al menos un *performer* y un *producer* por canción (o desmarcar Apple Music e iTunes).
   - ISRC: **vacío** si la canción es nueva; si ya salió antes, el **ISRC existente** (si no, las reproducciones previas no se conectan). Se copia de la página del release anterior.
   - Explicit / clean, instrumental o con letra, y **si hay música, voz o letra generada por IA**.
   - Audio **WAV** (el más fiel; un video menciona FLAC también). Un MP3 se acepta pero suena peor.
   - Portada **cuadrada**. Los tutoriales no dan medidas: el formulario valida y avisa del error.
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

**Login:** correo y contraseña, Google o Apple. El usuario entra; el agente espera.

## Flujo

El formulario es **una sola página larga** en `https://distrokid.com/new/` que se recorre
hacia abajo. Usa `browser_screenshot` al entrar y antes de cada sección: ahí se ven botones
que el HTML no etiqueta y los banners que tapan.

### 1. Permisos y apertura
1. `browser_allow_sites` con `["https://distrokid.com"]` (un solo aviso en Chrome).
2. `browser_open` en `https://distrokid.com/new/`.

### 2. Detectar sesión (sin tocar contraseñas)
1. `browser_read`. Si la URL es `/signin/` o ves un campo de contraseña: **DETENTE**.
   Dile: "Inicia sesión tú en DistroKid; cuando estés dentro, dime 'listo' y sigo." No escribas credenciales.
2. Al confirmar, `browser_open` otra vez en `https://distrokid.com/new/`.

### 3. Arriba del formulario: cuántas canciones y dónde se publica
1. **Number of songs** (select): 1 para single; más para álbum/EP.
2. **Tiendas y servicios**: casillas de las plataformas. Por defecto quedan marcadas las principales;
   **Snapchat, Roblox y la biblioteca comercial de TikTok suelen venir desmarcadas**. Un tutorial las
   marca todas, otro avisa de que la de TikTok puede no aparecer hasta pedirla a DistroKid. **Pregunta al usuario** cuáles quiere.
3. **"Monetize your album on social media"** (Social Media Pack, **de pago**): déjalo **desmarcado**.
   Los tutoriales no coinciden (uno lo recomienda, otro dice que no vale la pena). Según uno de ellos, la música
   ya llega a YouTube, Instagram, Facebook y TikTok con la membresía, y el pack solo suma reconocimiento y
   monetización de usos no autorizados (el texto de la página lo describe así ✓). Solo se marca si el usuario lo pide.

### 4. Datos del release
Llena en el orden en que los pida la página; `browser_read` antes de cada `browser_type`/`browser_select`
porque **los refs cambian en cada lectura**.
- **Has this album been previously released?** ✓ — `No` / `Yes`. Si `Yes`, aparece **Original release date** (selector de fecha).
- **Artista**: elige uno existente de la lista si ya publicó (así el release cae en su perfil, no en uno nuevo).
  Cada artista principal ocupa un lugar de la suscripción: **un *featured artist* se agrega en el bloque del
  track, no como artista principal**, y no ocupa lugar.
- **Release date** (selector). Deja como están *release time* y *Spotify only time sync*.
- **Pre-order? (iTunes and Amazon)** ✓ — `No, don't let anyone buy it until the release date` / `Yes, let people pre-order it before the release date`. Por defecto: No.
- **Record label** ✓ — texto.
- **Album price** (solo álbumes): select; el valor por defecto está bien salvo que el usuario diga otro.
- **Language** ✓ (select), **Primary genre** ✓ (`Select a genre`), **Secondary genre (optional)** ✓.
- **Album title** y **Album cover** ✓ (subida de imagen; si falta, la página avisa antes de dejarte terminar).

### 5. Un bloque por canción ("Track 1", "Track 2"…)
- **Song title**. Para *featured artist* y *version info* hay enlaces que abren los campos extra.
- **Audio**: `browser_upload` del WAV. Revisa que el archivo mostrado sea el track correcto.
- **ISRC**: vacío si es canción nueva; el existente si ya salió. Un ISRC con una canción distinta la hace rechazar como otra.
- **Dolby Atmos / spatial audio**: `No` salvo que el usuario tenga esa mezcla.
- **¿Es un cover?** Si otro artista escribió la canción hay que marcarlo: es de pago extra y exige artista y título originales. **No subas un cover diciendo que es tuyo.**
- **Songwriter real name(s)**: nombre real + rol (música y letra). Si es el mismo en todos los tracks, usa **Copy songwriters to all tracks**.
- **Explicit lyrics** ✓ `No` / `Yes`.
- **Is this a "radio edit"?** ✓ `No - This song is clean, and always has been` / `Yes - There is an explicit version…`.
- **Instrumental?** ✓ `This song contains lyrics` / `This song is instrumental and contains no lyrics`.
- **Does this song include AI-generated music, vocals, or lyrics?** ✓ — ver paso 6.
- **Preview clip start time (TikTok, Apple Music, iTunes)** ✓ — `Let streaming services decide` (por defecto) o `Let me specify when the good part starts`. Si hay música viral en TikTok, vale la pena elegir el fragmento.
- **Track Price (iTunes and Amazon)** ✓ — select, por defecto USD 0.99.

### 6. La pregunta de IA (sé honesto, aquí DistroKid y las tiendas están vigilando)
Texto de la página: *"Using AI for mastering or mixing doesn't count."* ✓ Auto-tune, mezcla y mastering con IA **no** cuentan.
Si la canción tiene música, voz o letra generada por IA, responde `Yes`: se abre un cuadro ✓
**"Which parts of this song were AI-generated?"** con casillas:
- `Lyrics (written by AI)`, `Music (composed by AI)`
- `All of the audio (performed by AI)` → pregunta **"Human artist or group"** / **"AI persona"** (persona = artista ficticio).
- `Part of the audio (performed by AI + humans)`
- `Apply these selections to all songs on this release` (ahorra tiempo en álbumes) · botones `Cancel` / `Save`.
**Nunca respondas `No` para ahorrar pasos.** Si el usuario no sabe, pregúntale cómo se hizo.

### 7. Créditos de Apple Music
Sección **"Add credits for each song on this release"** ✓. Apple Music exige **al menos un performer y un producer
por canción** ✓. Hay botones para copiar el performer y el producer a todas las canciones. Si el usuario no
quiere dar créditos, se puede **desmarcar Apple Music e iTunes** arriba (se pueden añadir después).

### 8. Cobros opcionales y casillas finales
**"Extras (optional but awesome)"** ✓: son casillas de **pago**. **Déjalas todas desmarcadas**
salvo petición expresa del usuario con el nombre del extra. Mira la tabla de abajo.
Al final hay casillas obligatorias (derechos sobre el audio y la portada, no usar servicios de promoción…):
**sin marcarlas el release no se procesa**, pero son declaraciones del usuario: léeselas y márcalas solo con su "sí".

### 9. Revisión humana (obligatoria) y envío
1. Cuando todo lo anterior esté completo, la página muestra un resumen con el **Track list** y la pregunta ✓
   **"Looks good? 🎉"** con el botón azul **`Done`**. `browser_screenshot` + `browser_read` de esa pantalla.
2. Resume al usuario en 5 líneas: título, artista, tracks, fecha, tiendas y extras de pago marcados (deben ser ninguno).
3. Pregunta: "¿Lo envío así?" y espera un sí explícito.
4. **`Done` es el envío.** Avisa antes: "Voy a enviar el release; te va a pedir Allow en la página." Si dice que no, no reintentes.
5. Tras `Done` sube los archivos (segundos o un par de minutos según tu conexión). Al terminar sale ✓
   **"Hooray, your music is on its way!"** (URL `/new/done/?albumuuid=…`). Con errores, la página los marca y puedes corregirlos.

### 10. Cierre
- Reporta: título, artista, fecha y "enviado a DistroKid".
- Qué sigue (de los tutoriales): DistroKid revisa portada y audio y lo manda a las tiendas; puede tardar **el mismo día
  o varios días, y hasta una semana en el primer release de un artista** (las tiendas crean sus perfiles).
- En **My Music** el release sale con un punto amarillo "processing". Mientras procesa se puede **editar** (géneros, fecha,
  letra, créditos) o **retirarlo de todas las tiendas**.
- Después: la página del release tiene el enlace de **HyperFollow** (pre-save de Spotify antes de la fecha).
- Recuérdale revisar el correo de confirmación.

## Cobros opcionales (no marcar sin petición expresa)

| Opción | Qué es |
|---|---|
| Social Media Pack ("Monetize your album on social media") | Content ID / reconocimiento en YouTube, TikTok, Instagram y Facebook. De pago. |
| Leave a Legacy ✓ | DistroKid nunca borra el release aunque se cancele la cuenta. Pago único. |
| Discovery Pack ✓ | Reconocimiento de la canción (Gracenote, SoundScan, Jaxsta, ACRCloud). Pago anual por canción. |
| Store Maximiser ✓ | Entrega automática a tiendas nuevas. Pago anual. |
| DistroVid Music Video Distribution ✓ | Distribución de video musical. Pago anual. |
| Loudness Normalisation ✓ | Nivela el volumen al estándar de Spotify. Pago único. |
| Mixea | Mastering en línea de DistroKid. De pago. |
| Cover song | Cargo mensual o anual por canción. |
| Lyric Blaster ✓ | Letras en Spotify, Tidal, Instagram y Facebook (las gratis llegan a Apple Music, Google, YouTube, Amazon, Deezer, Shazam). Pago anual. |
| Beatport | Tienda extra de pago; solo recibe género Electronic. |

Los precios **cambian por región y plan** (el mismo extra salía en dólares en un video y en libras en otro): no cites cifras.

## Después del envío (opcional, a petición del usuario)

- **Letras** ✓: en la página del release → *lyrics*. Elegir dónde aparecen: `Basic (free)` o `Lyric Blaster`; marcar
  `I have read and agree to the terms of the DistroKid Lyric Agreement` (declaración del usuario) y `Save lyrics`.
  Las letras deben ir **en formato de oración** (cada frase empieza con mayúscula). Las letras sincronizadas solo existen en los planes superiores.
- **Splits**: botón **Splits** del menú superior → elegir la canción → agregar colaborador y porcentaje; el total debe sumar 100.
- **Pitch a Spotify**: se hace en Spotify for Artists, no en DistroKid.

## Troubleshooting
- **La página cambió:** vuelve a `browser_read` y `browser_screenshot`; no uses refs viejos.
- **No encuentras un botón:** `browser_screenshot` (ahí se ven los que el HTML no etiqueta), `browser_scroll` y `browser_read` otra vez.
- **Un banner tapa el formulario:** ciérralo primero; la extensión rechaza clics sobre elementos tapados.
- **Error de metadata:** lee el mensaje exacto y corrige solo ese campo.
- **Sesión expirada:** vuelve al paso 2.
- **Etiquetas en otro idioma:** cambia el selector de idioma del pie a English.
- **Audio de otra versión:** la página no lo detecta; confirma con el usuario que sube el master final.
- **Pago/checkout:** si hay que pagar, **detente** y deja que el usuario pague. Nunca ingreses tarjetas.

## Éxito
Aparece "Hooray, your music is on its way!" y el release queda en "processing" en My Music.
Si DistroKid manda correo de confirmación, recuérdale revisarlo.

## Pendiente de validar con una cuenta real
Esto salió solo de tutoriales. Cuando alguien con cuenta corra el flujo con Chatmu Browser, confirma o corrige:
las medidas de portada, el selector de número de canciones, la casilla del Social Media Pack, los campos de
compositor, el ISRC, las casillas obligatorias finales y los splits.
