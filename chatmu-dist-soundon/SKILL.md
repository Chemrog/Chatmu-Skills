---
name: chatmu-dist-soundon
description: >
  Distribuye un lanzamiento (single, EP o álbum) en SoundOn (la distribuidora de
  TikTok) usando el navegador del propio artista con la extensión Chatmu Browser.
  Úsala SIEMPRE que el usuario pida "subir mi canción a SoundOn", "distribuir en
  SoundOn", "lanzar mi sencillo", "publicar mi EP", "subir el master", o cuando
  ya tenga cuenta en SoundOn y quiera hacer el release sin llenar formularios a
  mano, aunque no mencione la palabra "skill".
compatibility: claude.ai
category: ops
subcategory: distribution
shortDesc: >-
  Sube y publica un release en SoundOn (TikTok) con el navegador del artista.
tags: [distribution, release, upload, distributor, spotify, tiktok, dsp, distribuir, lanzamiento, soundon, global]
version: "1.1"
---

# SoundOn — Distribución de un lanzamiento

**Tipo:** artist · **Región:** global · **API:** none · **Riesgo ToS:** medium

- Web: https://soundon.global
- Login: https://soundon.global (redirige a https://www.soundon.global/)
- Panel: https://soundon.global/library
- **Elegir tipo de release: https://soundon.global/library/publish** · formulario de single: `/library/publish/single` · de EP/álbum: `/library/publish/album`
- Mis releases: `/library/list?type=submitted` · borradores: pestaña **Drafts** (o menú **Releases → Drafts**)
- Plan: subida gratis con un **cupo mensual de canciones** y extras de pago (ver tabla). Los tutoriales dan cupos distintos según el mes: **no prometas un número**, lee el contador del menú **Upload**.
- Notas: servicio de TikTok. Un tutorial dice que a veces tarda en aprobar y que rechaza o cuesta con música hecha con IA; otro dice que la verificación de identidad de la cuenta se ha rechazado varias veces.
- Perfil de flujo: self_serve_upload
- Auth detectado: form
- Verificación: el dominio `soundon.global/library` se vio en la barra de direcciones de los 3 tutoriales de flujo (mayo a julio de 2026). No se ha probado con Chatmu Browser.

## Estado del flujo (léelo antes de actuar)

La sección **Flujo** sale de **3 tutoriales de 2026 de canales distintos**, vistos por audio y por capturas
(más un cuarto video solo para la verificación de identidad). **Está de tutorial, sin probar con una cuenta propia.**
Si la pantalla real no coincide, **manda la pantalla** (`browser_screenshot` + `browser_read`) y sigue lo que ves, no esta página.

Fuentes (la fecha real de cada una se comprobó con el reloj de Windows o con el calendario de la propia página, no solo con la fecha de subida):
1. Tutorial Bisnis Digital, *Tutorial Step by Step Cara Rilis Musik di SoundOn…*, subido 2026-07-29, grabado el 2026-07-26 (reloj de la captura) — https://www.youtube.com/watch?v=gwDpdBOgJtA — interfaz en **inglés** (`?lang=en`), álbum de 6 canciones. Fuente principal.
2. Bubor Padas, *Cara Upload Lagu di SoundOn Terbaru 2026…*, subido 2026-06-20, grabado a finales de mayo de 2026 (el calendario de la página muestra junio de 2026) — https://www.youtube.com/watch?v=B_8O1L4tCuE — interfaz en **indonesio**, single.
3. DJ JUNYOR SOUZA, *Como subir música na SoundOn passo a passo*, subido 2026-05-24, reloj de la captura 24/05/2026 — https://www.youtube.com/watch?v=yjGqOdik29I — interfaz en **portugués**, single.
4. Aaron Fantazii Music, *SoundOn Rejection FIXED*, 2025-12-28 — https://www.youtube.com/watch?v=aNKIbQLj6N8 — sin pantallas del formulario; solo se usa lo que dice de la verificación de identidad (un tutorial).

**✓** = la etiqueta se vio en una captura del video. Sin ✓ = solo se dijo en el audio: confírmala en pantalla.
Las etiquetas citadas están en **inglés**. La interfaz sale en el idioma de la cuenta o del navegador (se vieron indonesio y portugués):
añade `?lang=en` a la URL (`https://soundon.global/library?lang=en` ✓) o busca por significado. Equivalencias vistas ✓:

| Inglés | Indonesio | Portugués |
|---|---|---|
| Upload | Unggah | Carregar |
| Next / Back | Selanjutnya / Kembali | Próximo / Voltar |
| Save to my drafts | Simpan ke draf saya | Salvar em meus rascunhos |
| Release Settings | Pengaturan Rilis | Configurações de lançamento |
| More release options | Opsi rilis lainnya | Mais opções de lançamento |
| Review | Peninjauan | Revisão |
| Under Review | Sedang Ditinjau | — |

## Regla de oro

Trabajas **en la sesión del propio artista**, con su permiso, **un release a la vez**.
Nunca tipos contraseñas ni datos de tarjeta. Nunca haces acciones masivas.
Cada clic que envíe, guarde, publique o pague **espera el Allow del usuario** en
la página (salvo que haya activado "Let the agent decide"). Si el usuario no está
presente para dar Allow, detente y pídeselo.

Además, en SoundOn:
- **Nunca actives un extra de pago** (ver tabla "Cobros opcionales") sin que el usuario lo pida con nombre. Un tutorial advierte de que en esta página es fácil marcar uno sin querer y acabar pagando: el release gratis solo sale si no hay ninguno.
- **Las opciones de derechos y monetización son declaraciones del artista** (porcentaje de autoría, CapCut, Biblioteca Musical Comercial, Content ID, "Instrumental"): léele el texto y márcalas solo con su "sí" explícito. No las dejes como estén por defecto sin preguntar.
- **No subas covers ni música ajena como propia.** Un tutorial menciona releases etiquetados "Cover"; el formulario de pista tiene "Previously released?" y autores obligatorios.

## Pre-flight (antes de abrir el navegador)

1. `browser_status`. Si no está conectado: dile "Conecta Chatmu Browser en Chrome
   (icono → Connect this browser)" y espera. No sigas sin navegador.
2. Reúne del usuario o del catálogo de Chatmu:
   - **Artista principal** (nombre exacto). Si ya publicó con SoundOn, el artista aparece en el buscador del campo "Primary artists"; si es nuevo hay que pedir a SoundOn que cree el perfil (un tutorial).
   - **Cuántas canciones**: 1 = single; 2 o más = EP/álbum (la pantalla de tipo lo dice así ✓).
   - Título del release y de cada track. Reglas de título ✓: sin "Explicit Version", "Clean Version" ni "Final Version"; sin nombres genéricos ("Track 1"); sin emojis ni símbolos como "@"; sin traducciones al lado; sin nombres del artista, invitados o productores. Un tutorial dice que si el título es muy raro SoundOn lo modifica.
   - Idioma del título y **género principal** (obligatorio ✓); subgénero opcional ✓. El subgénero depende del género: en un tutorial el dangdut estaba bajo "World" y el brega funk se eligió bajo "Latin".
   - **Idioma de la letra** y si es **Explicit** o no. La letra (hasta 20000 caracteres ✓) es opcional.
   - **Instrumental: Sí/No**. La página avisa ✓: si el audio tiene letra y marcas "Yes", el release se rechaza.
   - **Autores con nombre completo** ✓: compositor y letrista (no pongas el nombre de una banda ni "N/A"); y los contribuyentes (p. ej. grabación y voz) y el productor.
   - Fecha y hora de lanzamiento y si es **local o global** (ver paso 7).
   - Qué porcentaje de la canción escribió/compuso el artista (100 %, 0 % u otro) y, si lo tiene, ISWC y si está registrada en una sociedad (PRO/CMO).
   - ISRC y UPC: **opcionales**, SoundOn los crea si no hay ✓. Solo se llenan si el usuario ya los tiene (casilla "I want to use my existing ISRC/UPC" ✓).
   - Audio **WAV o FLAC** ✓ (otros formatos los convierte a FLAC; 16 o 24 bits, entre 44.1 kHz y 96 kHz, máximo 200 MB por archivo ✓ en 2 tutoriales).
   - Portada **cuadrada JPG o PNG** ✓: mínimo 1400×1400, máximo 6000×6000, recomendada 3000×3000, nítida. **No puede llevar** texto que no sea idéntico a los datos del release (artista, título, sello), logos de marca ni de redes sociales, datos de contacto ni publicidad ✓.
3. Verifica que audio y portada tengan **URL pública HTTPS en el almacenamiento de Chatmu**
   (`data.chatmu.io`, `*.chatmu.io` o R2) para `browser_upload`.

> **`browser_upload` ya no tiene tope de 10 MB.** Con Chatmu Browser 0.1.6 o más reciente, la
> extensión descarga el archivo y lo pasa a la página por partes, así que un WAV master grande
> sube bien **si está en el almacenamiento de Chatmu**. El límite que queda es el de SoundOn
> (200 MB por archivo). Si el archivo está solo en el disco del usuario, primero hay que subirlo a
> Chatmu (Chatmu Desktop lo hace solo; en la web, el usuario lo adjunta al chat y usas esa URL). Si la
> extensión es anterior, pide al usuario que arrastre el WAV al campo y sigues con el resto.

### Perfil: autoservicio

El artista sube su propio release. Sigue el flujo tal cual; si la pantalla cambia, prioriza las etiquetas visibles.

**Login:** formulario de SoundOn. El usuario entra; el agente espera. **Cuenta nueva:** dos tutoriales dicen que el
alta pide verificación de identidad (documento) y uno que ha rechazado documentos nítidos: eso lo hace el usuario, el agente no sube documentos de identidad.

## Flujo

La barra lateral del formulario muestra los pasos ✓. **Álbum/EP:** 1 Album Information (Album Details, Cover art, Track distribution) → 2 Track information →
3 Release Settings (Release Time, Select music platforms) → 4 More release options → 5 Review.
**Single:** el mismo recorrido con la información de la canción, el audio y la portada juntos en el paso 1 (4 pasos en total).
Abajo siempre hay `Back`, `Save to my drafts` y `Next` ✓. Usa `browser_screenshot` al entrar y antes de cada sección.

### 1. Permisos y apertura
1. `browser_allow_sites` con `["https://soundon.global", "https://www.soundon.global"]`.
2. `browser_open` en `https://soundon.global/library/publish?lang=en` (o `https://soundon.global/library?lang=en`).
   Confirma en la barra de direcciones que el dominio es `soundon.global`.

### 2. Detectar sesión (sin tocar contraseñas)
1. `browser_read`. Si ves "Sign in", "Log in", "Iniciar sesión", un campo de contraseña o la portada pública:
   **DETENTE**. Dile: "Inicia sesión tú en SoundOn; cuando estés dentro, dime 'listo' y sigo." No escribas credenciales.
2. Al confirmar, `browser_open` otra vez en `https://soundon.global/library/publish?lang=en`.
3. Mira el menú **Upload** de arriba a la derecha ✓: muestra "Currently available" y **"Free uploads / Remaining: x/y"** con la fecha del reinicio (el cupo mensual
   se cuenta por **canción**, no por álbum: un tutorial). Si ya no quedan, **no sigas**: pregunta al usuario (esperar al reinicio o comprar el extra "Extra uploads").

### 3. Elegir tipo de release
Pantalla **"Choose your release type"** ✓: dos tarjetas, **Single Song** ("Only 1 song") y **EP / Album** ("2 songs or more"). Elige según el número de canciones.

### 4. Datos del release (álbum/EP: Album Information)
`browser_read` antes de cada `browser_type`/`browser_select`: **los refs cambian en cada lectura**.
- **Album Details** ✓: `Title` (en un álbum no tiene que coincidir con ninguna canción; en un single sí), `Title language`, `Version (Optional)`, `Genre`, `Subgenre (Optional)`.
- **Primary artists** ✓ → botón `Add` abre un cuadro "Add primary artist" con el campo "Artist name" (escribe o busca) y `Cancel` / `Submit`. Elige el artista **existente** si ya publicó, para que el release caiga en su perfil.
- **Record label (Optional)** ✓: texto; la página pide "Exclude the year to prevent errors".
- **Cover art** ✓: cuadro `+` para subir la imagen (`browser_upload`). Hay un botón **"Generate AI cover"**: no lo uses salvo que el usuario lo pida. Si falta la portada o no cumple, la página no deja pasar.
- **Track distribution** ✓ — "Previously released?": `Yes, I want to move my music from another distributor to SoundOn` / `No, I want to distribute a new release`.
  Para un release nuevo: **No**. Debajo, **UPC (Optional)** con casilla "I want to use my existing UPC".
- `Next`. SoundOn procesa y pasa al paso 2.

**Single:** estos mismos campos van en una sola página: primero el audio, luego los datos de la canción (paso 5), la portada y "Track distribution".

### 5. Información de cada pista (Track information)
Por cada canción (en un álbum: botón `Add Tracks` y `Add Released Tracks`; `Reorder` para el orden ✓):
- **Upload the full song file** ✓ → `+ Add file`: `browser_upload` del WAV/FLAC. **Espera a que termine ("Uploading 62%" → completo)**: mientras no termina, no funciona "Trim online". Revisa que el nombre mostrado sea el del track correcto.
- **"Create several official sounds for TikTok"** ✓: `Trim online` (recorta el fragmento para TikTok; un tutorial lo deja con la selección por defecto y `Confirm`) o `Add file` (un clip propio de hasta 1 min, según un tutorial).
  La casilla **"2 extra sounds for this song" lleva la etiqueta Add-on ✓ (de pago): déjala desmarcada.**
- **Title** ✓, **Title language** ✓, **English title (Optional)** ✓, **Version (Optional)** ✓ (p. ej. acústica o en vivo). Género y subgénero vienen del álbum.
- **Instrumental** ✓ `Yes` / `No` (ver aviso del pre-flight). Con `No` aparecen **Lyrics language** ✓, **Explicit** ✓ (lista desplegable; un tutorial describe tres valores: explícito, no explícito y limpio, sin captura de todos) y **Lyrics (Optional)** ✓.
- **Primary artists** ✓, **Featured artists (Optional)** ✓, **Contributors** ✓ (obligatorio, con rol: un tutorial usa *recorder* y *vocalist*), **Production and additional contributors** ✓ (con rol: un tutorial exige al menos un productor), **Songwriters** ✓ y **Lyricists** ✓ (obligatorios, nombre completo, no el de una banda), **Additional writers (Optional)** ✓.
- **Previously released?** ✓ (`Yes, I want to move my music from another distributor to SoundOn` / `No, I want to distribute a new release`) y **ISRC (Optional)** ✓ — "We will create ISRC if you don't have one".
- Al terminar todas las pistas verás la lista numerada con su título; `Next`.

### 6. Reglas que SoundOn te pone en pantalla
Los paneles de ayuda ✓ de la derecha repiten: la portada no admite texto ajeno a los datos ni logos; los títulos no pueden llevar versión, genéricos ni emojis; con letra no se marca instrumental.
Un tutorial añade que si el título de la canción está en inglés la plataforma puede cambiar mayúsculas y minúsculas.

### 7. Release Settings (Release Time y plataformas)
- **Time synchronization** ✓: `Local release` (cada zona horaria a su medianoche) o `Global release` (a la misma hora en todo el mundo). Dos tutoriales eligen *global* por simple; un tercero abre con *local* marcado. Pregunta al usuario.
- **Release date** ✓ (calendario) y **Release time** ✓ (por defecto `12:00 AM (00:00)`, con la zona horaria de la cuenta y un enlace `Change time zone`). Las **fechas más cercanas salen en rojo ✓**: los tutoriales discrepan (uno dice evitarlas y dejar margen; otro usa la más próxima, "la más rápida", y avisa de que puede retrasarse). **Valor seguro: dejar margen** y confirmar con el usuario.
- **TikTok pre-release** ✓: `Turn on TikTok pre-release` lleva etiqueta **Add-on** (de pago) y `Skip for now`. **Marca `Skip for now`** salvo petición expresa; dos tutoriales dicen que si no lo saltas, te piden pagar y el release deja de ser gratis. Si se activa, el clip debe salir al menos 24 horas antes del lanzamiento (texto de ayuda ✓).
- **Select music platforms** ✓ ("22 platforms selected / Select all 25 available platforms", el número cambia según el día):
  - **Social platforms → In-house partners**: TikTok y Douyin, ya marcados y bloqueados ✓.
  - **External partners**: **Meta** (Facebook e Instagram) lleva etiqueta **Add-on** ✓ y viene desmarcado; Peloton viene marcado ✓. **No marques Meta** sin petición del usuario.
  - **Streaming platforms** ✓: casillas por plataforma (Spotify, YouTube Music, Amazon Music, Deezer, Anghami, Qobuz, Tencent, KKBox…). Por defecto salen marcadas las incluidas. Apple Music, Line Music y SoundCloud pertenecen al extra "Extra platforms" (de pago) ✓, no a las gratis. **Pregunta al usuario** si quiere quitar alguna.
  - Un tutorial recomienda tener el extra de Meta porque "casi obligatorio" para estar en Instagram y Facebook; otro, grabado en mayo, lo describe como antes gratis y ahora de pago. Es decisión del usuario.
- `Next`.

### 8. More release options (derechos y monetización)
**Publishing rights** ✓ (por pista; en un álbum se repite en cada canción):
- **"What percentage of this song was written or composed by you?"** ✓: `100%` / `0%` / `Other`. Ayuda ✓: 100 % si es el único autor y no hay editor ni administrador; 0 % si no la escribió o solo controla la grabación; otro valor si hay más autores.
- **ISWC (Optional)** ✓ (el campo trae el prefijo `T-`).
- **"Does this track have an existing publishing administrator or publisher?"** ✓ `Yes` / `No`.
- **"Have you registered this track with a PRO/CMO?"** ✓ `Yes` / `No`.
Son declaraciones del usuario: **pregúntale**.

**Monetization options** ✓: tres interruptores/tarjetas:
- **TikTok Commercial Music Library** (Biblioteca Musical Comercial) y **CapCut** ✓: cada uno es un interruptor con texto de condiciones. CapCut dice que quien sube debe tener el 100 % de control de edición y master ✓; la Biblioteca aclara que marcar no garantiza que entre ✓. Un tutorial deja ambos activados; **no los actives tú**: léele el texto al usuario y actívalos solo con su "sí".
- **YouTube Content ID** ✓: lleva etiqueta **Add-on** (de pago) y, al activarlo, el usuario concede a SoundOn el derecho exclusivo de cobrar la publicidad de YouTube y SoundOn se queda una comisión (el texto de la página la indica) ✓. **Déjalo apagado** salvo petición expresa con nombre. `Pre-release on YouTube Shorts (Optional)` ✓ depende de él.
`Next`.

### 9. Revisión humana (obligatoria) y envío
1. En el paso **Review** ✓ verás el resumen y un **Order summary** ✓: "Added" (debe decir **"No add-ons selected"**) y "Recommended add-ons" con botón `Add`. La página avisa ✓ de que el pago solo se pide al enviar. **No pulses ningún `Add`.**
2. `browser_screenshot` + `browser_read` de esa pantalla. Resume al usuario en 5 líneas: título, artista, tracks, fecha, plataformas y extras de pago marcados (deben ser ninguno).
3. Pregunta: "¿Lo envío así?" y espera un sí explícito.
4. **`Submit` es el envío** ✓ (botón rosa abajo). Avisa antes: "Voy a enviar el release; te va a pedir Allow en la página." Si dice que no, no reintentes.
5. Al terminar sale ✓ **"Submitted successfully!"** con el texto "Your release is now being reviewed" (URL `/library/publish/done?source=sound-on&id=…`).

### 10. Cierre
- Reporta: título, artista, fecha y "enviado a SoundOn, en revisión".
- Pantalla "What's next?" ✓: `Breakthrough Opt-in` (programa promocional), `Create Splits` (invitar colaboradores para repartir regalías de la grabación) y `Auto-Generate Video`. Son opcionales: no los inicies sin que el usuario lo pida.
- Para ver el estado: **Releases → All releases** (menú ✓: All releases, Drafts, Artists) → tabla **My Releases** ✓ con Title, Number of Tracks, Release date, **Release Status** (`Under Review` → `Live`), Action y Pre-save.
  La página de detalle del release (`/library/detail?id=…`) tiene botón **Edit** ✓ mientras está en revisión.
- Plazo: los tutoriales no dan una cifra firme; uno dice que una revisión de álbum tardó "bastante" y otro que SoundOn está lento. No prometas una fecha.
- Recuérdale revisar el correo de la cuenta.

## Cobros opcionales (no activar sin petición expresa)

| Opción | Dónde sale | Qué es |
|---|---|---|
| Meta platforms ✓ | Order summary, y "External partners" | Distribuir a Facebook e Instagram. De pago (extra). |
| Extra platforms ✓ | Order summary | Plataformas adicionales: Apple Music, Line Music y SoundCloud. De pago. |
| YouTube Content ID ✓ | Order summary y "Monetization options" | Cobro de publicidad de YouTube; SoundOn se queda una comisión. De pago. |
| Extra uploads ✓ | Order summary | Más canciones al mes sobre el cupo gratis. De pago. |
| TikTok pre-release ✓ | Release Settings | Lanzar el clip de TikTok antes del release. De pago. |
| "2 extra sounds for this song" ✓ | Track information | Más sonidos oficiales de TikTok por canción. De pago. |

La página anuncia además descuentos al comprar 2 extras (ignóralos). Los precios **cambian por región y moneda**: no cites cifras.

## Después del envío (opcional, a petición del usuario)

- **Editar** el release en `Under Review` desde su página de detalle (botón `Edit`).
- **Splits**: "Create Splits" en la pantalla final o desde el release; agrega colaboradores y porcentajes.
- **Pre-save**: la columna Pre-save de **My Releases** tiene accesos por release (iconos sin etiqueta: míralos con `browser_screenshot`).
- **Perfiles de artista** (Spotify/Apple): menú **Releases → Artists**.

## Troubleshooting
- **La página cambió:** vuelve a `browser_read` y `browser_screenshot`; no uses refs viejos.
- **No encuentras un botón:** `browser_screenshot`, `browser_scroll` y `browser_read` otra vez.
- **Etiquetas en otro idioma:** añade `?lang=en` a la URL o usa la tabla de equivalencias de arriba.
- **El "Next" no avanza:** hay un campo obligatorio vacío; los campos marcados "(Optional)" no lo son, el resto sí. Lee el mensaje exacto y corrige solo ese campo.
- **Rechazo por portada:** quita todo texto que no sea artista/título/sello y logos de marca o redes.
- **Rechazo por "Instrumental":** si el audio tiene letra, debe ir `No` ✓ (lo dice la propia página).
- **Sin cupo gratis:** el contador del menú Upload está en 0; esperar al reinicio mensual o pedir al usuario el extra "Extra uploads".
- **Verificación de identidad de la cuenta rechazada** (un tutorial): lo gestiona el usuario con el soporte de SoundOn; el agente no sube documentos.
- **Sesión expirada:** vuelve al paso 2.
- **El WAV no sube:** confirma que la URL esté en el almacenamiento de Chatmu (`data.chatmu.io`, `*.chatmu.io` o R2) y que Chatmu Browser sea 0.1.6 o más reciente; si es anterior o el archivo solo está en el disco del usuario, que lo arrastre él al campo y tú continúas. Si pesa más de 200 MB, SoundOn lo rechaza.
- **Pago/checkout:** si aparece pago, **detente** y deja que el usuario decida. Nunca ingreses tarjetas.

## Éxito
Aparece "Submitted successfully!" y el release queda como `Under Review` en **My Releases**.
Cuando SoundOn lo apruebe pasa a `Live`.

## Pendiente de validar con una cuenta real
Esto salió solo de tutoriales. Cuando alguien con cuenta corra el flujo con Chatmu Browser, confirma o corrige:
- La pantalla de login y a dónde redirige `/library/publish` sin sesión; si el alta pide verificación de identidad.
- **Si hay una pregunta de música hecha con IA**: no se vio ningún campo de IA en las capturas, y los tutoriales discrepan sobre cómo trata SoundOn la música generada con IA.
- El menú **Explicit** (todos sus valores), el selector de roles de **Contributors** y de **Production and additional contributors**, y qué roles son obligatorios.
- El mínimo real de días para la fecha de lanzamiento y qué significa el rojo del calendario.
- Si la **Biblioteca Musical Comercial** y **CapCut** vienen marcadas por defecto.
- El orden exacto de los pasos y los campos del single en inglés (las capturas del single se vieron en indonesio y portugués).
- Los iconos de la columna Pre-save y la pantalla del soporte.
