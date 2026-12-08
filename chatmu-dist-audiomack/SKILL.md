---
name: chatmu-dist-audiomack
description: >
  Distribuye un lanzamiento (single, EP o álbum) en Audiomack usando el navegador
  del propio artista con la extensión Chatmu Browser. Úsala SIEMPRE que el
  usuario pida "subir mi canción a Audiomack", "distribuir en Audiomack", "lanzar
  mi sencillo", "publicar mi EP", "subir el master", o cuando ya tenga cuenta en
  Audiomack y quiera hacer el release sin llenar formularios a mano, aunque no
  mencione la palabra "skill".
compatibility: claude.ai
category: ops
subcategory: distribution
shortDesc: >-
  Sube y publica un release en Audiomack con el navegador del artista.
tags: [distribution, release, upload, distributor, spotify, apple-music, dsp, distribuir, lanzamiento, audiomack, global]
version: "1.1"
---

# Audiomack — Distribución de un lanzamiento

**Tipo:** artist · **Región:** global · **API:** none · **Riesgo ToS:** medium

- Web: https://audiomack.com
- Login: https://audiomack.com/login
- Dashboard: https://creators.audiomack.com
- **Subida (web): https://creators.audiomack.com/upload** (el botón **UPLOAD** de la esquina superior derecha de audiomack.com lleva ahí)
- Precio/plan: la página de subida dice que el almacenamiento es ilimitado y gratis (✓). No prometas precios de nada más.
- Notas: sin notas
- Perfil de flujo: direct_sale
- Auth detectado: google+apple+facebook
- URL final de login: https://audiomack.com/login
- Verificación: URL verificada.

## Estado del flujo (léelo antes de actuar)

Audiomack **no entrega a Spotify ni a Apple**: la música se publica en Audiomack y punto.
La sección **Flujo** sale de **4 tutoriales de 2026 de canales distintos**. **Está de tutorial, sin probar con una cuenta propia.**
Ojo con lo que cubre cada uno:
- **Web** (lo que maneja Chatmu Browser): solo un video (Glen Knows Everything) y solo las **dos primeras pantallas** (elegir tipo y elegir archivo). Vistas en captura.
- **Formulario de detalles** (artwork, artista, título, género, release, explicit, metadata): lo muestran **3 videos, todos en la app móvil "Audiomack Creator"**, no en la web. Las etiquetas coinciden entre los tres, pero **que la web tenga el mismo formulario no está confirmado**.
Si la pantalla real no coincide, **manda la pantalla** (`browser_screenshot` + `browser_read`) y sigue lo que ves, no esta página.

Fuentes (consultadas el 2026-12-04):
1. Glen Knows Everything, *How To Add Music To Audiomack (Quick Tutorial)*, 2026-01-22 — https://www.youtube.com/watch?v=CaePsjdU9Co (web; solo 2:16 de duración)
2. Mr Doctor 11, *How to Upload Music to Audiomack and Get More Streams*, 2026-07-26 — https://www.youtube.com/watch?v=7xB9cyMvh_k (app, iPhone)
3. Guia Sem Segredos, *SUBA SUA MÚSICA AINDA HOJE NO AUDIOMACK*, 2026-09-01 — https://www.youtube.com/watch?v=2R6ujVUa4qc (app, Android; en portugués)
4. KIDAAX KLEIN, *How to Upload Music to Audiomack Using Android (Step-by-Step Guide)*, 2026-10-17 — https://www.youtube.com/watch?v=qYBYUIOFZtM (app, Android)

**✓** = la etiqueta se vio en una captura del video. Sin ✓ = solo se dijo en el audio: confírmala en pantalla.
Etiquetas en **inglés**. Si la cuenta sale en otro idioma, busca por significado.

## Regla de oro

Trabajas **en la sesión del propio artista**, con su permiso, **un release a la vez**.
Nunca tipos contraseñas ni datos de tarjeta. Nunca haces acciones masivas.
Cada clic que envíe, guarde, publique o pague **espera el Allow del usuario** en
la página (salvo que haya activado "Let the agent decide"). Si el usuario no está
presente para dar Allow, detente y pídeselo.

Además, en Audiomack:
- **Nunca inicies prueba ni suscripción de Audiomack+** (los banners "Start a FREE Trial" / "Get Plus" ✓ son de oyente) **ni promociones de pago** sin que el usuario lo pida con nombre.
- **La página advierte que no se suba música ajena** ✓ ("DO NOT upload your personal music collection or unauthorized content"; hay detección de copyright con ACRCloud ✓ y se banean cuentas que suben material ajeno). Subir implica aceptar **Terms of Service** y **Privacy Policy** ✓: son declaraciones del usuario. Léele el aviso y continúa solo con su "sí" explícito de que la música es suya.
- **Public publica de inmediato.** Nunca lo elijas por tu cuenta: pregunta si lo quiere público, privado o programado.

## Pre-flight (antes de abrir el navegador)

1. `browser_status`. Si no está conectado: dile "Conecta Chatmu Browser en Chrome
   (icono → Connect this browser)" y espera. No sigas sin navegador.
2. Reúne del usuario o del catálogo de Chatmu:
   - **Artista principal** (nombre exacto; campo obligatorio).
   - **Single o Album / EP**.
   - **Título** de la canción (obligatorio) y de cada track si es álbum.
   - *Featured artists* (si hay; se separan con comas) y productor(es).
   - **Género** (obligatorio) y, si quiere, subgénero. Mood y descripción son opcionales.
   - ¿Público, privado o programado?; ¿explicit o clean?
   - ISRC, UPC, label, línea P, titular del copyright de la grabación: opcionales. **No los inventes**; si el usuario no los tiene, déjalos vacíos (dos tutoriales dicen que los entrega el sello o el distribuidor).
   - Audio: la página de subida acepta **Zip, MP3, WAV, AIFF, OGG, FLAC y M4A** ✓. Tope: **250 MB por canción** ✓ en la primera pantalla; la siguiente pantalla dice **500 MB por archivo** ✓. Las dos salen en la misma web: usa el menor como seguro.
   - Portada **mínimo 500×500, JPG o PNG** ✓ (cuadrada es lo normal; no hay otra medida en los tutoriales).
3. Verifica que audio y portada tengan **URL pública HTTPS en el almacenamiento de Chatmu**
   (`data.chatmu.io`, `*.chatmu.io` o R2) para `browser_upload`.

> **`browser_upload` ya no tiene tope de 10 MB.** Con Chatmu Browser 0.1.6 o más reciente, la
> extensión descarga el archivo y lo pasa a la página por partes, así que un WAV master grande
> sube bien **si está en el almacenamiento de Chatmu** (`data.chatmu.io`, `*.chatmu.io` o R2). Si el
> archivo está solo en el disco del usuario, primero hay que subirlo a Chatmu (Chatmu Desktop lo hace
> solo; en la web, el usuario lo adjunta al chat y usas esa URL). Si la extensión es anterior, pide
> al usuario que arrastre el WAV al campo y sigues con el resto.

### Perfil: venta directa

No entrega a DSPs; publica en la plataforma. No prometas Spotify/Apple. Los videos solo hablan de subir a Audiomack; el envío a otras tiendas no se cubre.

**Login:** OAuth (Google/Apple/Facebook; un tutorial dice que también hay correo y contraseña). El usuario elige el proveedor y entra; el agente espera.

## Flujo

### 1. Permisos y apertura
1. `browser_allow_sites` con `["https://audiomack.com", "https://creators.audiomack.com"]`
   (máx. 20). Pide al usuario que apruebe en Chrome.
2. `browser_open` en `https://creators.audiomack.com/upload`.

### 2. Detectar sesión (sin tocar contraseñas)
1. `browser_read`.
2. Si ves "Sign in", "Log in", "Iniciar sesión", un campo `password` o la URL de
   login: **DETENTE**. Dile: "Inicia sesión tú en Audiomack; cuando estés dentro,
   dime 'listo' y sigo." No escribas credenciales.
3. Cuando confirme, `browser_open` otra vez en `https://creators.audiomack.com/upload`.
   (Alternativa: desde audiomack.com, el botón **UPLOAD** ✓ de arriba a la derecha.)

### 3. Elegir el tipo de subida
Pantalla ✓ **"Please select your upload type:"** (subtítulo "Audiomack gives you unlimited storage, for free."), con tres opciones y botón **NEXT**:
- **Song** ✓ — un single.
- **Album / EP** ✓ — un proyecto completo.
- **Non-Musical** ✓ — podcasts y similares: **no la uses** para música.
1. `browser_screenshot` + `browser_read` para ubicar los círculos de selección.
2. Marca **Song** o **Album / EP** y pulsa **NEXT** (el botón está en gris hasta elegir).
3. Para **Album / EP** ningún tutorial muestra los pasos siguientes: ver "Pendiente de validar".

### 4. Subir el audio
Pantalla ✓ **"Upload your music to Audiomack!"** (URL `/upload/songs`): **"Browse for files or drag and drop them here"** ✓ y botón **Browse to your file** ✓. Debajo, el aviso de Terms of Service y Privacy Policy.
1. Antes de seguir, léele al usuario el aviso legal (ver Regla de oro) y espera su "sí".
2. `browser_upload` del audio al selector de archivo. Revisa que el nombre mostrado sea el del track correcto.
3. Espera a que el archivo muestre **Completed** ✓ (en la app aparece junto al nombre del archivo con su tamaño).

### 5. Detalles del track
*(Etiquetas vistas en la app móvil; confirma en la web con `browser_screenshot`.)* Llena en el orden en que la página los pida y haz `browser_read` antes de cada `browser_type`/`browser_select` porque **los refs cambian en cada lectura**.
- **Add Artwork** ✓ — portada, "Minimum 500x500 size, JPG or PNG" ✓. `browser_upload` de la portada.
- **Artist** ✓ (obligatorio). **Revisa que no venga con el correo de la cuenta**: un tutorial dice que lo trae precargado así; pon el nombre artístico exacto.
- **Song Title** ✓ (obligatorio).
- **Featured Artist(s)** ✓ — "Separate multiple artists with commas" ✓.
- **Producer(s)** — texto libre (un tutorial lo deja en blanco sin problema).
- **Genres & Moods** ✓ (obligatorio): abre una pantalla con dos opciones, **Music** y **Non-Musical** ✓ (elige **Music**), y **Choose a Genre** ✓ con estas etiquetas: Hip-Hop/Rap, Afrosounds, Latin, Caribbean, Pop, R&B, Gospel, Electronic, Country, Rock, Punjabi, Instrumental, Podcast ✓. Abajo, **Add a subgenre** ✓ y los moods (un tutorial los muestra; el nombre no se vio). Botón **Save** ✓. Si ninguna etiqueta calza, pregunta al usuario cuál se acerca más.
- **Release** ✓ (pantalla "Choose your type of release"): **Public**, **Private**, **Schedule / Premium Access** ✓ y el campo **URL** ✓ (`audiomack.com/<artista>/song/<código>`) que se puede personalizar. Un tutorial recomienda **dejarlo en Private** hasta terminar todos los datos y luego pasarlo a Public (o programarlo). **Schedule / Premium Access** no se muestra a detalle: no lo elijas sin que el usuario lo pida; si pide programar, `browser_screenshot` y sigue lo que se vea. Botón **Save**.
- **Explicit content** ✓ — "Set this song as explicit or clean": **Explicit** / **Clean** ✓. Pregunta, no supongas. Botón **Save**.
- **Description** ✓ — "Your followers will see this note in their feed tab" ✓. Opcional.
- **Additional Metadata** ✓ — "ISRC, UPC, label, and more" ✓. Opcional; al abrirla muestra ✓ **UPC**, **ISRC**, **Accounting Code**, **Sound recording copyright owner(s)**, **Producer Name(s)**, **P Line** y **Release Date** (más campos debajo). Solo llena lo que el usuario te dé; no inventes códigos. Botón **Save**.

### 6. Revisión humana (obligatoria)
1. `browser_screenshot` + `browser_read` de la pantalla principal del upload (los resúmenes de Release, Explicit, Description y Genres).
2. Resume al usuario en 5 líneas: artista, título, género, visibilidad (Public / Private / programado) y explicit o clean.
3. Pregunta: "¿Lo envío así?" y espera un sí explícito.

### 7. Envío
1. El botón final se llama distinto según el video: **Continue** ✓ en uno y **Complete Upload** ✓ en otro. Pulsa el que veas al pie del formulario.
2. Avisa antes: "Voy a enviar la subida; te va a pedir Allow en la página." Si dice que no, no reintentes: pregunta qué corregir.
3. Espera la pantalla final ✓ con el aviso **"Please allow 1-2 minutes for your content to appear on your profile."**, un cartel "NOW ON AUDIOMACK" ✓ con la portada y los botones **Share** ✓ y **Copy URL** ✓. Arriba a la derecha sale **Done** ✓. La app también ofrece una tarjeta **"Get your music to listeners!"** ✓ ("Boost your track…"): es promoción, **no la toques**.

### 8. Cierre
- Captura el **enlace público** (Copy URL) o el mensaje de confirmación.
- Reporta: título, artista, visibilidad y el enlace. Recuerda que tarda **1 a 2 minutos** en aparecer en el perfil.
- Si se dejó en **Private**, díselo claramente: **nadie lo verá todavía**. Para publicarlo (un tutorial, desde la app): en la pestaña **Promote**, los tres puntos de la canción → **Edit song** → **Release** → **Public** → **Save changes**.
- Si hubo errores de metadata, explica en palabras simples y ofrece corregirlos.

## Cobros opcionales (no marcar sin petición expresa)

| Opción | Qué es |
|---|---|
| Audiomack+ ("Start a FREE Trial", "Get Plus") ✓ | Suscripción para escuchar sin anuncios, con descargas. Es de oyente, no hace falta para subir. No iniciar prueba. |
| "Get your music to listeners!" — Boost your track ✓ | Promoción dentro de la app al terminar la subida. No se vio qué cuesta: no tocar. |
| Schedule / Premium Access ✓ | Opción de la pantalla Release. Los videos no la explican (el nombre sugiere acceso restringido): no elegir sin petición. |
| Monetización (pestaña **Earn**, "apply") | Un tutorial dice que exige un mínimo de reproducciones, país elegible y cuenta verificada; otro menciona otro umbral. No se vio la pantalla: no prometer nada y no aplicar sin que el usuario lo pida. |

Los precios cambian: no cites cifras.

## Troubleshooting
- **La página cambió:** vuelve a `browser_read` y `browser_screenshot`; no uses refs viejos.
- **No aparece el botón:** `browser_scroll` y `browser_read` de nuevo; en la app el botón de subir es una flecha hacia arriba (arriba a la derecha) y en la web es **UPLOAD**.
- **NEXT en gris:** falta elegir Song / Album / Non-Musical.
- **Error de metadata:** lee el mensaje exacto y corrige solo ese campo. Los campos con asterisco rojo ✓ son obligatorios (Artist, Song Title, Genres & Moods; la portada también se pide).
- **Sesión expirada:** vuelve al paso 2.
- **El archivo no sube:** confirma que la URL esté en el almacenamiento de Chatmu (`data.chatmu.io`, `*.chatmu.io` o R2) y que Chatmu Browser sea 0.1.6 o más reciente; si es anterior o el archivo solo está en el disco del usuario, que lo arrastre él al campo y tú continúas. Revisa también el formato y el tope de tamaño.
- **Subida marcada como material ajeno:** el sistema de copyright (ACRCloud) puede rechazarla; no la reintentes con otro archivo: pregunta al usuario.
- **Canción no visible:** puede estar en Private, o faltan 1 a 2 minutos.
- **Pago/checkout:** si hay que pagar, **detente** y deja que el usuario pague. Nunca ingreses tarjetas.

## Éxito
Aparece el aviso de que la subida está completa ("Please allow 1-2 minutes…") con el botón **Copy URL**, y la canción sale en el perfil del artista con la visibilidad elegida.

## Pendiente de validar con una cuenta real
Esto salió solo de tutoriales (el formulario de detalles, de la app móvil). Cuando alguien con cuenta corra el flujo en la web con Chatmu Browser, confirma o corrige:
- Que el formulario web (después de **Browse to your file**) tenga los mismos campos y etiquetas que la app.
- El flujo de **Album / EP** (varios tracks, orden, portada del álbum): ningún tutorial lo muestra.
- El tope real de tamaño (250 MB o 500 MB) y la medida exacta de portada.
- La opción **Schedule / Premium Access**, los moods, y el botón final (**Continue** o **Complete Upload**).
- Si la web pide aceptar Terms of Service con una casilla o solo por el aviso.
- La pantalla de monetización (**Earn**) y sus requisitos.
