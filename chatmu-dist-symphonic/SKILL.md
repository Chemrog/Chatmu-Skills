---
name: chatmu-dist-symphonic
description: >
  Distribuye un lanzamiento (single, EP o álbum) en Symphonic Distribution usando el navegador
  del propio artista con la extensión Chatmu Browser. Úsala SIEMPRE que el
  usuario pida "subir mi canción a Symphonic Distribution", "distribuir en Symphonic Distribution", "lanzar
  mi sencillo", "publicar mi EP", "subir el master", o cuando ya tenga cuenta en
  Symphonic Distribution y quiera hacer el release sin llenar formularios a mano, aunque no
  mencione la palabra "skill".
compatibility: claude.ai
category: ops
subcategory: distribution
shortDesc: >-
  Sube y publica un release en Symphonic Distribution con el navegador del artista.
tags: [distribution, release, upload, distributor, spotify, apple-music, dsp, distribuir, lanzamiento, symphonic, global]
version: "1.1"
---

# Symphonic Distribution — Distribución de un lanzamiento

**Tipo:** both · **Región:** global · **API:** none · **Riesgo ToS:** high

- Web: https://symphonic.com
- Login: https://symphonic.com/login
- **Panel donde se sube (SymphonicMS): https://symphonicms.com** (la barra de direcciones de los 3 tutoriales muestra este dominio, no `symphonic.com`)
- **Crear release: https://symphonicms.com/release/create** ✓ (en los 3 tutoriales el usuario ya tenía sesión)
- Precio/plan: suscripción / %. Un tutorial usa el plan **Starter** y dice que solo deja **un artista** por cuenta (un tutorial). **No prometas un precio.**
- Notas: Prohibe bots/scrapers y comparte credenciales ('one account, one owner').
- Perfil de flujo: self_serve_upload
- Auth detectado: cloudflare_access+otp
- URL final de login: https://symphonic.com/login
- Verificación: la subida directa por el propio artista existe y funciona con cuenta propia (3 tutoriales de 2026). El inicio de sesión **no se vio** en ningún video: queda como estaba (pendiente de validar).

## Estado del flujo (léelo antes de actuar)

La sección **Flujo** sale de **3 tutoriales de 2026 de canales distintos**, vistos por audio y por
capturas de pantalla. **Está de tutorial, sin probar con una cuenta propia.** Symphonic no es
por invitación en estos videos: los tres son artistas con cuenta que suben su propio release. Si la
pantalla real no coincide, **manda la pantalla** (`browser_screenshot` + `browser_read`) y sigue lo que ves, no esta página.

Fuentes (la fecha real se comprobó en las capturas):
1. Ruddy Tutoriales, *Como DISTRIBUIR tu primera CANCION facil en Symphonic*, subido 2026-06-02 (reloj de Windows en pantalla: 24/5/2026; release de mayo-julio 2026) — https://www.youtube.com/watch?v=uRPjnp56A2o
2. Galiano Mensch, *Cómo subir tu música a Spotify y Apple Music en 2026 (Guía Symphonic)*, subido 2026-03-12 (el archivo de audio en pantalla dice "uploaded 2026-03-12") — https://www.youtube.com/watch?v=IMYlj5f0OK0
3. Flakito Gil, *Cómo Lanzar Tu Música en Todas las Plataformas con Symphonic*, subido 2026-07-17 (no hay reloj; "Año de grabación 2026" y © 2026 en pantalla, y los números de release y de cuenta son mayores que los del video 1, o sea posterior) — https://www.youtube.com/watch?v=Khz-m5eDVh8

Los tres enlazan un descuento/afiliado: se ignora.

**✓** = la etiqueta se vio en una captura. Sin ✓ = solo se dijo en el audio: confírmala en pantalla.
**Idioma de la interfaz:** la base está en **inglés**; los videos 1 y 3 la muestran en **español** y el video 2 dice que
"generalmente la página va a estar en inglés, pero pueden traducir al español" (con el traductor del navegador).
Por eso hay etiquetas con mezcla de idiomas (p. ej. "Assigned on submission", "Primary"). Abajo van las dos: **EN / ES**.
Si el traductor del navegador cambia las etiquetas, desactívalo o busca por significado y posición.

## Regla de oro

Trabajas **en la sesión del propio artista**, con su permiso, **un release a la vez**.
Nunca tipos contraseñas ni datos de tarjeta. Nunca haces acciones masivas.
Cada clic que envíe, guarde, publique o pague **espera el Allow del usuario** en
la página (salvo que haya activado "Let the agent decide"). Si el usuario no está
presente para dar Allow, detente y pídeselo.

Además, en Symphonic:
- **Nunca compres un extra de pago** (ver tabla "Cobros opcionales", p. ej. FastLane) sin que el usuario lo pida con nombre.
- **El envío acepta el Acuerdo de Distribución Digital** ✓ ("By submitting this release you agree to abide by all of the terms under the Digital Distribution Agreement…").
  Es una declaración del usuario: léesela y envías **solo con su "sí" explícito**.
- **Las preguntas de IA se responden con la verdad** (portada y audio). Si dudas, pregunta al usuario.
- **No subas música ni portadas con logos o material que el usuario no tenga permiso de usar** (un tutorial avisa de que pueden restringirla).

## Pre-flight (antes de abrir el navegador)

1. `browser_status`. Si no está conectado: dile "Conecta Chatmu Browser en Chrome
   (icono → Connect this browser)" y espera. No sigas sin navegador.
2. Reúne del usuario o del catálogo de Chatmu:
   - Artista principal (nombre exacto como debe aparecer). Debe existir ya en su cuenta; en el plan Starter un tutorial dice que solo cabe uno.
   - Tipo: single o varias pistas (EP/álbum): el flujo es el mismo y se agregan pistas.
   - Título del release y de cada track; versión (opcional).
   - Género y subgénero (listas desplegables con búsqueda) e idioma de los metadatos.
   - Fecha de lanzamiento: el propio formulario ✓ pide fijarla **entre 4 y 6 semanas en el futuro** (dos tutoriales muestran el aviso). Un tutorial dijo 18 días en el audio: **no uses ese número**; si el usuario quiere menos, avísale del aviso de la página.
   - Sello: se elige de una lista; por defecto sale el nombre del artista. **© y ℗** (año + titular) vienen rellenados con el nombre del artista; confirma con el usuario.
   - **Nombre y apellido reales** de cada escritor/compositor/letrista ✓ (no el nombre artístico).
   - Créditos: escritores (rol Songwriter u otro), producción e ingeniería (producer, mixing, mastering…). Los intérpretes figuran como opcionales pero ✓ **"Requerido para Apple"**.
   - ISRC: si la canción ya tiene uno, el existente; si no, se genera con un botón. ISWC es opcional.
   - Estilo de audio (instrumental o vocal), explícito / no explícito / censurado, idioma vocal; letra (opcional).
   - **Cuánta IA generativa** hay en la portada y en el audio (ninguna, alguna, toda).
   - Audio: **WAV, FLAC o AIFF a 44,1 kHz o más, estéreo de 16 o 24 bits** ✓ (texto de la página). Debe ser el **master final** (dos tutoriales lo recomiendan: aunque se puede cambiar, conviene no volver a subirlo).
   - Portada **cuadrada de 3000×3000 px** (dos tutoriales). Formato (JPG/PNG) y modo de color: Pendiente de validar.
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

**Login:** detrás de Cloudflare Access/SSO corporativo. Puede pedir un código al correo (dato de la ficha, no visto en video). El usuario entra; el agente espera y nunca escribe credenciales ni OTP.

## Flujo

Menú superior ✓: **Catalog / Catálogo · Marketing · Analytics / Analítica · Royalties / Regalías · SplitShare · Rights / Derechos**.
El release se arma en **pantallas separadas**: (A) datos del release → (B) resumen con pistas → (C) detalle de cada pista → (D) disponibilidad (fecha, territorios, tiendas) → (E) resumen final y envío.
Usa `browser_screenshot` al entrar a cada una: los refs cambian en cada lectura.

### 1. Permisos y apertura
1. `browser_allow_sites` con `["https://symphonic.com", "https://symphonicms.com"]`. Pide al usuario que apruebe en Chrome.
2. `browser_open` en `https://symphonicms.com/release/create` (o `https://symphonic.com/login` si no hay sesión).

### 2. Detectar sesión (sin tocar contraseñas)
1. `browser_read`.
2. Si ves "Sign in", "Log in", "Iniciar sesión", un campo `password`, una página de Cloudflare Access o la URL de
   login: **DETENTE**. Dile: "Inicia sesión tú en Symphonic; cuando estés dentro,
   dime 'listo' y sigo." No escribas credenciales ni códigos.
3. Cuando confirme, `browser_open` otra vez en `https://symphonicms.com/release/create`.

### 3. Crear el release y el UPC
1. En el inicio también hay una tarjeta **"Nuevo lanzamiento / Create Release"** ✓ con el botón **`CREAR LANZAMIENTO`**
   ("Crear un lanzamiento con un UPC nuevo o existente"). Úsala o abre la URL de arriba.
2. Pantalla **"Crea tu lanzamiento"** ✓ ("¿Tiene éste lanzamiento un UPC asociado?"):
   - Release nuevo → botón **`Necesito un UPC`** ✓ (Symphonic asigna uno).
   - Ya salió en otra distribuidora → campo **`UPC`** ("Ingresa el UPC") + **`Verificar UPC`**; hay un enlace "No sé cuál es mi UPC".
3. Los tres videos eligen "necesito un UPC". El campo UPC del formulario sale gris con "Assigned on submission" ✓: no se escribe.

### 4. Pantalla A: datos del release
Llena en el orden de la página (los nombres EN / ES):
- **Cover art / `Subir la portada`** ✓: botón que abre el selector de archivos → `browser_upload` de la portada (3000×3000).
  Debajo, una pregunta de **cuánta IA generativa** se usó en la portada, con opciones ninguna / alguna / todo
  (visto a medias en una captura; el texto exacto: Pendiente de validar). Responde con la verdad.
- **Título del Lanzamiento** ✓ y **Versión del lanzamiento (opcional)** ✓.
- **Idioma de los metadatos** ✓ (select, p. ej. Spanish/English) y **`+ Agregar traducción (Opcional)`** ✓: omitir.
- **Artistas principales** ✓: se elige de la lista de la cuenta. Casilla **"Varios artistas"** ✓ (solo si son 5 o más).
- **UPC** ✓: gris, "Assigned on submission".
- **Género** ✓ y **Subgénero** ✓ (listas con búsqueda: p. ej. Latin → Reggaeton; Rock → un subgénero de la lista).
- **Nombre del sello / Label name** ✓ (select), **© Cline / CLine** ✓ y **℗ PLine / Línea P** ✓ (año + texto), **# de catálogo / Catálogo #** ✓ (se rellena solo, es un identificador interno).
- **Compilación / Compilation** ✓: `Sí, esto es una recopilación` / `No, esto es un lanzamiento estándar` (EN: "No, this is a standard release"). Casi siempre **No**.
- **`Guardar` / `Save`** ✓. Los campos opcionales no hace falta llenarlos (lo dicen dos tutoriales).

### 5. Pantalla B: resumen del release y pistas
Tras guardar se abre `…/release/overview/<id>` ✓: "Revisa tu lanzamiento para detectar cualquier problema antes de enviarlo…", **Estado: `Sin terminar`** ✓, botón `Eliminar Lanzamiento` ✓.
- Salen avisos rojos ✓: "Falta la fecha de lanzamiento", "No se han seleccionado plataformas digitales", "Por favor añade un escritor a la(s) siguiente(s) pista(s)", "No se ha revelado el uso de IA en el audio estéreo". **Es normal al principio**
  (un tutorial lo avisa): se van quitando al completar. El botón **`Mostrar problemas` / `Show problems`** ✓ los lista.
- Dos tarjetas ✓: **`Crear nueva pista`** (botón `Crear pistas`) y **`Reutilizar pista existente`** (botón `Reutilizar pista`; para usar una pista de un release ya aprobado sin volver a subir el audio).

### 6. Subir el audio (por pista)
1. Tarjeta **`Crear nueva pista` → `Crear pistas`**: sube el audio. Se abre (a veces en otra pestaña) la pantalla
   **"Cargar audio estéreo para <título>"** ✓ ("Arrastra y suelta tus archivos o **explora**"; `Volver al lanzamiento` ✓).
   Texto de la página ✓: *AIFF, FLAC o WAV @ 44,1 kHz o más / estéreo de 16 bits o estéreo de 24 bits.*
2. `browser_upload` del WAV (URL pública de Chatmu). Espera a que termine ("uploaded"/"complete"); luego cierra o vuelve atrás.
3. De vuelta en el release, en `Crear nueva pista` pon la **cantidad de pistas** (1 para single; más para EP/álbum) y `Agregar`.
   Cada pista nueva aparece con **`Actualizar` / `Editar`** (pista "Sin título · Pista 1").
4. Para un EP/álbum, repite la creación de pistas hasta llegar al total: una pantalla de detalle por pista.

### 7. Pantalla C: detalle de la pista (`…/product/edit_track/…`)
**Sección "Audio Details / Detalles de audio"** ✓:
- **Audio File / `Archivo de audio`** ✓ (select con el WAV subido, muestra la fecha de subida) y botón **`Upload Audio / Subir Audio`** ✓. Revisa que el archivo mostrado sea el correcto: hay forma de onda y botón de play.
- **"What amount of generative AI tools were used in the creation of the stereo track?" / "¿Cuántas herramientas de IA generativa se utilizaron en la creación de la pista estéreo?"** ✓ — opciones **`None` / `Some` / `All`** ✓. **Responde con la verdad**; nunca `None` por ahorrar pasos. Si el usuario no sabe, pregúntale cómo se hizo.
- **ISRC** ✓ con botón **`Generate ISRC / Generar ISRC`** ✓: si la canción ya tiene ISRC, pégalo; si es nueva, genéralo. **ISWC** ✓ es **opcional**.
- **Clip Start Time / `Tiempo de inicio del clip`** ✓ (formato `00:00:00`): desde qué segundo suena la vista previa en las tiendas. Pregunta al usuario; un tutorial usa el coro.
- **"¿Es esto una versión de canciones?" – OPCIONAL** ✓ (`Sí` / `No`). Qué cuenta como "versión" aquí: Pendiente de validar. **No marques `Sí` ni subas un cover como propio sin que el usuario lo confirme.**

**Sección "Track Details"** (EN) con *Song Name*, *Version (Optional)*, *Metadata Language* ✓ y las listas de créditos:
- **Artistas de la pista** ✓: "Nombre del artista" + "Rol" (`Primary` ✓ para el artista principal). `+ Agregar artista` ✓.
- **Colaboradores / Contributors** ✓. Apple exige roles de intérprete y de producción/ingeniería en lo que se envía a Apple Music ✓ (texto de la página).
  - **Escritores / Writers** ✓: el nombre real del escritor y un rol (`Songwriter` ✓ y otros: compositor, arreglista, letrista…). Si el escritor no existe en la lista, se crea con `crear artista` (en el tutorial 1) con nombre y apellido reales. **Obligatorio**: cada pista necesita un escritor.
  - **Intérpretes / Performers – OPCIONAL\*** ✓ con la nota **"\*Requerido para Apple"** ✓ (instrumentos, voz…).
  - **Producción e ingeniería** ✓: nombre + rol (`Producer`, `Art Production` ✓, mixing, mastering…).
- **Género / Subgénero** ✓, **Año de grabación / Recording Year** ✓, **País de grabación / Country of Recording** ✓ (país donde se grabó/produjo).
- **Estilo de audio / Audio Style** ✓: `Instrumental` / `Vocal`.
- **Contenido explícito / Explicit Status** ✓: `No explícito` / `Explícito` / `Censurado` ✓ (EN: Non-Explicit / Explicit / Censored). Un tutorial avisa de marcar bien explícito para evitar problemas después. **Pregunta al usuario; no adivines.**
- **Lenguaje vocal / Vocal Language** ✓ (solo si es vocal) y **Letras / Lyrics** ✓: textarea opcional. La página pide letra en **formato lírico estándar, sin encabezados de sección ([Verso], [Coro]…) y con los coros repetidos escritos completos**; hay un botón **`Transcribir letras con IA`** ✓ (no lo uses sin que el usuario lo pida).
- **`Guardar` / `Save`** ✓. Vuelves al resumen; revisa que la pista ya no tenga avisos.

### 8. Pantalla D: disponibilidad del lanzamiento (fecha, territorios, tiendas)
En el resumen, sección **"Disponibilidad del lanzamiento / Release Availability"** ✓ → `Editar` ✓ (`…/release/stores/<id>`).
Texto ✓: "…establece la fecha de lanzamiento **entre 4 y 6 semanas** en el futuro" (para correcciones del equipo de revisión y para aprovechar ofertas como *Marketing Drivers*).
1. **Cronograma de lanzamiento / Release Timeline** ✓ → **Fecha de lanzamiento / Release Date** ✓ ("Fecha de lanzamiento general para todas las plataformas"), campo `YYYY-MM-DD` con calendario. La hora por defecto es las **12:00 AM** ✓ ("lanzamiento general a las 12:00 AM"). Hay opciones opcionales de hora por territorio y **"Exclusive Window – OPTIONAL"** ✓: omitir.
2. **Derechos por territorio** ✓: por defecto **En todo el mundo** ✓ ("todos los territorios actuales y futuros"). Quitar "Todo el mundo" obliga a agregar territorios nuevos a mano (texto de la página). Pregunta si quiere limitar.
3. **Selección de plataformas / Partners** ✓: encabezado "N plataformas seleccionadas" y lista **"Disponible 23" / "Streaming and Download"** con casillas (Apple Music / iTunes, Spotify, Amazon, Deezer, Tidal, Pandora, Audiomack, etc.) y **`Seleccionar todas las plataformas` / `Select All Partners`** ✓.
   Hay también una lista **"Unavailable / No disponible"** ✓ (en la cuenta del video 2: Carbon, Gracenote, Music Worx, Promo Only, USEA) y una sección de redes sociales (Facebook, Instagram, YouTube, TikTok, SoundCloud; la dijo un tutorial). **Pregunta al usuario cuáles quiere**: un tutorial las marca todas, otro solo unas cuantas. No marques tiendas "unavailable".
4. `Guardar` y vuelve al resumen.

### 9. Pantalla E: revisión humana (obligatoria) y envío
1. En el resumen, el **Estado** pasa de `Sin terminar` a **"listo para enviar"** (lo dicen dos tutoriales) cuando no quedan avisos rojos. Opcional ✓: **"Configuración de SplitShare / SplitShare Setup – OPCIONAL"** (ver "Después del envío").
2. `browser_screenshot` + `browser_read` del resumen. Resume al usuario en 5 líneas: título, artista, pistas, fecha, tiendas.
3. Léele el texto ✓ de arriba del botón: *"Al enviar este lanzamiento, aceptas cumplir con todos los términos del Acuerdo de Distribución Digital que firmaste con Symphonic, así como nuestros Términos de Uso y Política de Privacidad"* / EN "By submitting this release you agree to abide by all of the terms under the Digital Distribution Agreement…".
4. Pregunta: "¿Lo envío así y aceptas eso?" y espera un sí explícito.
5. **`Enviar Lanzamiento` / `Submit Release`** ✓ es el envío. Avisa antes: "Voy a enviar el release; te va a pedir Allow en la página." Si dice que no, no reintentes.
6. Resultado ✓: una página `…/release/confirmation/<id>` con el banner verde **"<título> Enviado"** ✓ (el tutorial 1). En **Catálogo → Lanzamientos** el release sale como `Enviado` (lo dijo un tutorial).

### 10. Cierre
- Reporta: título, artista, fecha y "enviado a Symphonic" (estado `Enviado` / "in review" si lo ves).
- Qué sigue (solo lo que dicen los videos): Symphonic lo revisa y el release queda a la espera de aprobación; mientras tanto, desde el resumen se pueden editar portada, pistas, territorios y tiendas (un tutorial). El tiempo de revisión no se dio: Pendiente de validar.
- Recuérdale revisar el correo y la sección Catálogo.

## Cobros opcionales y ofertas (no comprar sin petición expresa)

| Opción | Qué es |
|---|---|
| FastLane (Beta) ✓ | Mejora de pago que aparece **tras enviar** (botón `Comprar`): prioriza la revisión y aprobación; la página dice que puede aparecer aunque ya se haya pagado. Solo si el usuario lo pide. |
| Songtools ✓ | Promoción pagada (playlists y anuncios) que se ofrece tras enviar (botón `COMENZAR`). No es parte de la distribución. |
| Planes de la cuenta | Un tutorial usa el plan **Starter** (un artista); hay otros planes. Cambiar de plan es decisión del usuario. |

No cites precios (cambian y cada video muestra uno distinto).

## Después del envío (opcional, a petición del usuario)

- **SplitShare** ✓: reparto automático de regalías entre colaboradores hacia **su propia cuenta de Symphonic**. En el resumen aparece **"Configuración de SplitShare – OPCIONAL"** con la leyenda de que "1/1 pistas no se han asignado a una división"; la página **recomienda asignar los splits dentro de los 45 días posteriores a la publicación** ✓. Botón `Editar`. Los porcentajes deben ser datos del usuario; el detalle de la pantalla de splits: Pendiente de validar (ningún video la abrió).
- **Video musical** ✓: tarjeta "Nuevo video musical / Subir video musical" en el inicio (otro flujo; no cubierto aquí).

## Troubleshooting
- **La página cambió:** vuelve a `browser_read` y `browser_screenshot`; no uses refs viejos.
- **Etiquetas en otro idioma o a medias:** el panel está en inglés y el traductor del navegador cambia nombres (p. ej. "Catalog" sale como "Catalogar", "SplitShare" como "Participación dividida"). Apágalo o busca por posición.
- **No aparece el botón:** `browser_scroll` y `browser_read` de nuevo; usa `browser_screenshot` (hay botones que el HTML no etiqueta).
- **Avisos rojos al guardar el release:** son normales hasta crear la pista, poner escritor, IA, fecha y tiendas. Usa `Mostrar problemas` y corrige solo lo que dice.
- **"Por favor añade un escritor":** falta un escritor con **nombre y apellido reales** en esa pista.
- **Error de metadata:** lee el mensaje exacto y corrige solo ese campo.
- **Audio rechazado:** debe ser WAV/FLAC/AIFF a 44,1 kHz o más, estéreo de 16 o 24 bits.
- **El WAV no sube:** confirma que la URL esté en el almacenamiento de Chatmu (`data.chatmu.io`, `*.chatmu.io` o R2) y que Chatmu Browser sea 0.1.6 o más reciente; si es anterior o el archivo solo está en el disco del usuario, que lo arrastre él al campo y tú continúas.
- **Sesión expirada:** vuelve al paso 2.
- **Pago/checkout:** si hay que pagar (FastLane, plan), **detente** y deja que el usuario pague. Nunca ingreses tarjetas.

## Éxito
Aparece el banner **"<título> Enviado"** ✓ y el release figura como enviado en Catálogo → Lanzamientos.
Si Symphonic manda correo de confirmación, recuérdale revisarlo.

## Pendiente de validar con una cuenta real
Esto salió solo de tutoriales. Cuando alguien con cuenta corra el flujo con Chatmu Browser, confirma o corrige:
el inicio de sesión (Cloudflare Access / código por correo; ningún video lo mostró), cómo se abre una cuenta nueva y qué planes limitan el número de artistas,
la fecha mínima real (el aviso dice 4 a 6 semanas, un audio dijo 18 días), el texto exacto de la pregunta de IA de la **portada**,
formato y modo de color de la portada, qué significa "¿Es esto una versión de canciones?",
la pantalla de splits (SplitShare), el tiempo de revisión y los estados posteriores a `Enviado`.
