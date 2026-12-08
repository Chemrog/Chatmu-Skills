---
name: chatmu-dist-bandcamp
description: >
  Publica un lanzamiento (single, EP o álbum) en la página de Bandcamp del
  artista usando su propio navegador con la extensión Chatmu Browser. Úsala
  SIEMPRE que el usuario pida "subir mi canción a Bandcamp", "vender mi álbum en
  Bandcamp", "publicar mi EP en Bandcamp", "subir el master a Bandcamp", o cuando
  ya tenga cuenta de artista en Bandcamp y quiera montar el release sin llenar
  formularios a mano, aunque no mencione la palabra "skill". Bandcamp es venta
  directa a fans: no entrega a Spotify ni a Apple Music.
compatibility: claude.ai
category: ops
subcategory: distribution
shortDesc: >-
  Sube y publica un release en Bandcamp con el navegador del artista.
tags: [distribution, release, upload, direct-sale, bandcamp, venta-directa, lanzamiento, distribuir, album, global]
version: "1.1"
---

# Bandcamp — Publicar un lanzamiento (venta directa)

**Tipo:** artist · **Región:** global · **API:** none · **Riesgo ToS:** medium

- Web: https://bandcamp.com
- Login: https://bandcamp.com/login
- Dashboard: https://bandcamp.com (barra superior: `Dashboard`, `+ Add`, `Stats` ✓)
- **Formulario de álbum:** `https://<artista>.bandcamp.com/edit_album` ✓ (subdominio propio del artista; al editar uno existente la URL lleva `?id=<número>`)
- Precio/plan: Bandcamp cobra una comisión sobre las ventas y tiene un plan de pago (Bandcamp Pro). Las cifras cambian: **no prometas ninguna**.
- Notas: **No distribuye a DSPs; es venta directa.** Un tutorial de 2026 muestra al artista subiendo el mismo release a un distribuidor aparte (DistroKid) para streaming y a Bandcamp para vender. No prometas Spotify ni Apple Music.
- Perfil de flujo: direct_sale
- Auth detectado: password+otp
- URL final de login: https://bandcamp.com/login
- Verificación: URL verificada.

## Estado del flujo (léelo antes de actuar)

La sección **Flujo** sale de **3 tutoriales de 2026 de canales distintos**. Uno se vio con capturas de pantalla
(Ari's Quest Log); los otros dos solo por audio (uno con la cara de la artista a cámara y otro con lector de pantalla).
**Está de tutorial, sin probar con una cuenta propia.** Si la pantalla real no coincide, **manda la pantalla**
(`browser_screenshot` + `browser_read`) y sigue lo que ves, no esta página.

Fuentes:
1. Ari's Quest Log, *How I Upload My Music to Bandcamp (Real Release Workflow)*, 2026-06-12 — https://www.youtube.com/watch?v=TPlhOCmZBmo (con capturas de la interfaz)
2. Amanda J Sullivan, *How To Put An Album On Bandcamp*, 2026-05-06 — https://www.youtube.com/watch?v=aRnbQq8GIS8 (solo audio, sin pantalla)
3. Leo Da Slowly Movin, *Bandcamp Accessibility: setting up an album release with a screen reader*, 2026-01-26 — https://www.youtube.com/watch?v=PZTJaxjJ2KE (el lector de pantalla lee las etiquetas en voz alta; sin capturas útiles)
4. Solo para la regla sobre IA: Reviewr, *Played vs Bandcamp for AI Music: What Holds Up and What Doesn't*, 2026-11-03 — https://www.youtube.com/watch?v=3T2MXW9dQf4 (un video, de una tienda competidora)

**✓** = la etiqueta se vio en una captura del video 1. Sin ✓ = solo se dijo en el audio: confírmala en pantalla.
Si algo lo dice **un solo tutorial** va marcado "(un tutorial)". Las etiquetas están en **inglés**: la cuenta del
usuario puede salir en otro idioma. Los videos no muestran dónde se cambia (ver "Pendiente de validar"); si sale en otro
idioma, guíate por el orden de la página y por la captura, y pregunta al usuario ante la duda.

## Regla de oro

Trabajas **en la sesión del propio artista**, con su permiso, **un release a la vez**.
Nunca tipos contraseñas ni datos de tarjeta. Nunca haces acciones masivas.
Cada clic que envíe, guarde, publique o pague **espera el Allow del usuario** en
la página (salvo que haya activado "Let the agent decide"). Si el usuario no está
presente para dar Allow, detente y pídeselo.

Además, en Bandcamp:
- **Nunca pulses nada de Bandcamp Pro** ni de pago (ver tabla "Cobros y opciones que no se tocan") sin que el usuario lo pida con nombre.
- **Las declaraciones legales son del artista**: la casilla de que la obra está registrada en una sociedad de gestión (PRO/CMO), los nombres de compositores y editoriales, y el aviso de "Terms of Use" (los términos actualizados) no los aceptas tú. Léele el texto y márcalo solo con su "sí" explícito.
- **Nunca cambies el destino de los pagos** ("Payments will go to … via PayPal"): se configura en la cuenta, no en el release.
- **Música hecha con IA:** un video de 2026 (un tutorial) dice que Bandcamp, desde el 13 de enero de 2026, no permite música generada total o en gran parte por IA y puede retirarla por sospecha. Si el usuario usó IA, **pregúntale cómo se hizo** antes de subir y no lo ocultes.

## Pre-flight (antes de abrir el navegador)

1. `browser_status`. Si no está conectado: dile "Conecta Chatmu Browser en Chrome
   (icono → Connect this browser)" y espera. No sigas sin navegador.
2. Reúne del usuario o del catálogo de Chatmu:
   - **Cuenta de artista de Bandcamp** ya creada (crear la cuenta la hace el usuario; un tutorial dice que es gratis). Subdominio de su página (`<artista>.bandcamp.com`).
   - Nombre del artista. Si el disco es de varios artistas, compilación o sello, el campo `artist:` se llena aparte; si no, se deja vacío.
   - Tipo: single, EP o álbum. Título del release y de cada track y su **orden**.
   - **Precio** del álbum y de los tracks (o gratis) y si los fans pueden pagar más. **No lo decides tú**: pregunta.
   - Fecha de lanzamiento (opcional: vacía usa la fecha en que se publica). Si el usuario quiere vender antes de esa fecha, existe la casilla de **pre-orden digital**; solo se marca si lo pide.
   - Texto de **about this album** (descripción), **créditos** del álbum y de cada track, **letras** (un tutorial insiste en subirlas), y **tags** (palabras clave; un tutorial dice que el límite es de unos 10).
   - UPC/EAN, ISRC por track y número de catálogo: **opcionales**. No los inventes; si el usuario los tiene, se escriben. La página dice que el UPC hace falta para que las ventas cuenten en listas de ventas.
   - Compositores y editorial (opcional; no se muestran en público).
   - Audio **sin pérdida**: la página dice `.wav, .aif or .flac` ✓. **Un MP3 no figura como aceptado** en la página ni lo cita ningún tutorial. Tope visto en la cuenta gratuita: **291 MB por track** ✓; un aviso de Bandcamp Pro habla de archivos de hasta 2 GB (no lo contrates).
   - Portada **cuadrada**. La página pide **mínimo 1400 × 1400 px** ("bigger is better"), `.jpg`, `.gif` o `.png`, **10 MB como máximo** ✓. Un tutorial recomienda 3000 × 3000 JPG: sirve para ambos criterios.
   - Extras opcionales (archivos adicionales: PDF de notas, foto, video): van como **bonus items** y **no pueden ser audio** (un tutorial).
3. Verifica que audio y portada tengan **URL pública HTTPS en el almacenamiento de Chatmu**
   (`data.chatmu.io`, `*.chatmu.io` o R2) para `browser_upload`.

> **`browser_upload` ya no tiene tope de 10 MB.** Con Chatmu Browser 0.1.6 o más reciente, la
> extensión descarga el archivo y lo pasa a la página por partes, así que un WAV master grande
> sube bien **si está en el almacenamiento de Chatmu** (`data.chatmu.io`, `*.chatmu.io` o R2). Si el
> archivo está solo en el disco del usuario, primero hay que subirlo a Chatmu (Chatmu Desktop lo hace
> solo; en la web, el usuario lo adjunta al chat y usas esa URL). Si la extensión es anterior, pide
> al usuario que arrastre el WAV al campo y sigues con el resto.

### Perfil: venta directa

No entrega a DSPs; publica en la propia página de Bandcamp del artista y vende directo a fans. Si el usuario quiere
estar también en Spotify o Apple Music, eso es otra skill (distribuidora): dilo, no lo prometas aquí.

**Login:** correo y contraseña, con código de un solo uso (OTP) si la cuenta lo pide. El usuario entra y teclea el código; el agente nunca lo teclea.

## Flujo

El formulario es **una sola página con dos columnas** en `/edit_album` ✓: a la izquierda el preview del release,
la lista de tracks y los botones de guardar y publicar; a la derecha los **campos del álbum**. Al subir el primer
audio, la columna derecha **cambia a los campos del track** (Leo lo describe como dos vistas: "álbum" y "track").
Usa `browser_screenshot` al entrar y antes de cada sección.

### 1. Permisos y apertura
1. `browser_allow_sites` con `["https://bandcamp.com", "https://<artista>.bandcamp.com"]` (el subdominio del artista; si Chrome pide más, que el usuario apruebe). Pide al usuario que apruebe en Chrome.
2. `browser_open` en `https://bandcamp.com`.

### 2. Detectar sesión (sin tocar contraseñas)
1. `browser_read`.
2. Si ves "Sign in", "Log in", "Iniciar sesión", un campo `password` o la URL de
   login: **DETENTE**. Dile: "Inicia sesión tú en Bandcamp; cuando estés dentro,
   dime 'listo' y sigo." No escribas credenciales ni el código OTP.
3. Cuando confirme, `browser_read` otra vez. Debes ver la barra con `Dashboard`, `+ Add` y `Stats` ✓.

### 3. Crear el álbum
1. Menú **`+ Add`** ✓ → **album** (un tutorial lo llama la sección "add", a veces solo un "+"). Abre `…/edit_album` ✓.
2. Si hay un aviso negro arriba con "We've updated our Terms of Use. **Review**" ✓: **no lo aceptes tú**. Es un aviso de la página; avisa al usuario.
3. Si la cuenta no es de artista, **detente**: crear una cuenta de artista la hace el usuario.

### 4. Datos del álbum (columna derecha)
Usa `browser_read` antes de cada `browser_type` porque **los refs cambian en cada lectura**.
- **Título** (campo grande arriba) ✓.
- **`release date:`** ✓ — formato `mm/dd/yyyy`; el texto dice "leave blank to use publish date".
- **`pricing:`** ✓ — importe en la moneda de la cuenta ("enter zero or more"). Pregunta el precio al usuario. En 0 aparece una opción para pedir el correo del fan (Leo, un tutorial).
- **`let fans pay more if they want`** ✓ — casilla; viene marcada. Respeta lo que pida el usuario.
- **`description:`** ✓ — Bandcamp pone un texto por defecto ("Includes unlimited streaming via the free Bandcamp app, plus high-quality download in MP3, FLAC and more.") y un campo **`add more:`** para añadir lo tuyo (letras de bonus, notas…).
- **`Upload Album Art`** ✓ — `browser_upload` de la portada. Aparece una miniatura con una `x` para quitarla.
- **`add bonus item`** ✓ — solo si el usuario tiene extras (PDF, foto, video). Se muestra un cupo ("98.6MB remaining") ✓ y un enlace "what file types are allowed?". Sin audio aquí.
- **`artist:`** ✓ — vacío ("leave blank to use artist name"); solo para compilaciones, sellos, etc.
- **`about this album:`** ✓ — texto libre.
- **`album credits:`** ✓ — texto libre (productor, compositores, voces…).
- **`tags:`** ✓ — lista separada por comas con sugerencias al escribir. Pon palabras clave **fieles a la música**: un tutorial avisa de que un tag equivocado hace que la gente no te encuentre. Enlace "Why bother tagging?".
- **`album UPC/EAN code:`** ✓ y **`catalog number:`** ✓ — opcionales; solo si el usuario los da.
- **`publishing rights:`** ✓ — casilla `This work is registered with a collection society, like a PRO or CMO.` ✓ **No la marques tú** (declaración del artista). Los campos **`songwriters/composers:`** (formato "first name last name", no se muestran en público) y **`publishers:`** se llenan solo con lo que el usuario dicte.
- **Pre-orden:** casilla `this is a digital pre-order` ✓ (con el enlace "How do I set up a pre-order?"). **Déjala desmarcada** salvo petición expresa.

### 5. Tracks (uno por uno)
1. Botón **`add track`** ✓ (en la lista de tracks; muestra "291MB max per track, lossless .wav, .aif or .flac" ✓). Subes **un archivo por vez** (dos tutoriales; el subir varios a la vez es una opción de Bandcamp Pro: no la uses).
2. `browser_upload` del WAV con la URL pública. Tras el primer audio la columna derecha pasa a los **campos del track** ✓.
3. Campos del track ✓ (cada uno puede variar; confirma en pantalla):
   - **Nombre del track**.
   - **`enable individual track purchase`** ✓ (casilla; si la quitas, el track solo se compra dentro del álbum) y **`track pricing:`** ✓, con `let fans pay more if they want`.
   - **`about this track:`** ✓ (opcional) y **`lyrics:`** ✓ (con el enlace "Why add lyrics? I dislike typing."). Un tutorial recomienda subir letras.
   - **`track credits:`** ✓ (opcional).
   - **`video:`** ✓ (hay un aviso de Bandcamp Pro por video sin anuncios: ignóralo).
   - Compositores del track ("add another songwriter/composer for this track (optional)" ✓) y editorial: solo lo que dicte el usuario.
   - **`track ISWC:`** ✓ (ejemplo "T-000.000.001-0") y **`track ISRC:`** ✓ (ejemplo "US-Z04-99-32243"): opcionales; no los inventes.
   - **`release date:`** del track ✓ — "leave blank to use album release date".
   - **`bonus track`** ✓ (casilla): un tutorial dice que el track se oculta en la página y solo llega en la descarga. Solo si el usuario lo pide.
4. Verifica en la lista: cada track con su ✓ verde de archivo subido, el nombre del archivo, el tamaño y "downloadable, <precio> or more" ✓. Los enlaces **`replace`** y la `x` quitan o cambian un track: no los pulses sin motivo.
5. **Track destacado:** la estrella junto al número ✓ marca el **único** track "Featured": se reproduce al entrar al álbum, al incrustarlo y en Discover (texto de la página ✓ y un tutorial). Elige el que diga el usuario (un tutorial usa el track nuevo).
6. Repite con `add track` para los demás, en el orden del release.

### 6. Guardar como borrador y revisar
1. Botón azul **`Save Album Draft`** ✓ (junto a `Cancel`). Tras guardarlo, el botón queda "Draft Saved" y aparece **`View Album Draft`** ✓.
2. `View Album Draft` abre la página del álbum con un aviso amarillo ✓: "This is a draft album and not visible to fans. To publish it, edit this album." y la etiqueta roja `draft`. Hay botones `Edit`, `Delete` y `Bulk Edit` ✓: **no uses Delete ni Bulk Edit**.
3. Revisa: portada, orden, nombres, precios, letras y el track destacado. Corrige con `Edit` (vuelve al formulario con el borrador).
4. Cualquier campo olvidado que la página marque en rojo ("missing field", un tutorial) se corrige antes de publicar.

### 7. Visibilidad y revisión humana (obligatoria)
En el bloque **Publish** ✓ del formulario hay tres opciones: `public` ✓, `private` ✓ y `subscriber-only` (`enable subscription`, aparece deshabilitada en la cuenta del video) ✓.
- Con **public**: la página avisa "We'll notify your N follower when you click publish" ✓ y ofrece un mensaje opcional para esa notificación ("Add a message (optional)", 1000 caracteres ✓). **Ese mensaje va a los seguidores**: pregúntale al usuario si quiere escribir uno y cuál; no lo inventes.
- Resume al usuario en 5 líneas: título, artista, tracks (y cuál es el destacado), precio, visibilidad y fecha.
- Pregunta: "¿Lo publico así?" y espera un sí explícito.

### 8. Publicar
1. Avisa antes: "Voy a publicar el release; es público y avisa a tus seguidores; te va a pedir Allow en la página." Si dice que no, no reintentes.
2. Pulsa el botón de **publicar** del bloque Publish. **Su etiqueta exacta no se vio en pantalla** (un tutorial habla del botón "publish album" y de un mensaje verde de confirmación con un enlace "view album"); en un álbum ya publicado el botón dice `Update Album` ✓. Confirma con una captura.
3. Si Bandcamp marca algún campo en rojo, corrige solo ese y reintenta con el sí del usuario.

### 9. Cierre
- La página pública del álbum deja de decir "draft" y muestra **`Buy Digital Album`** con "name your price" (si dejó pagar más) ✓.
- Reporta: título, artista, precio, URL de la página del álbum y que está publicado.
- Recuérdale que Bandcamp **no entrega a streaming**: si quiere estar en Spotify o Apple Music, necesita una distribuidora.
- Un tutorial menciona que el release puede quedar gratis por tiempo limitado cambiando el precio a 0: solo si el usuario lo pide.

## Cobros y opciones que no se tocan sin petición expresa

| Opción | Qué es |
|---|---|
| Bandcamp Pro ("Subscribe to Bandcamp Pro…", `Sign up now`) ✓ | Plan de pago con subida por lotes, archivos de hasta 2 GB y video sin anuncios. Nunca pulses `Sign up now`. |
| `add merch` ✓ | Vender artículos físicos (CD, vinilo…). No es parte de subir música. |
| `Schedule Listening Party` ✓ ("New") | Evento con fecha para que fans escuchen y compren. Opcional; solo si el usuario lo pide. |
| `this is a digital pre-order` ✓ | Vende antes de la fecha de lanzamiento. Solo con petición expresa. |
| `private` / `subscriber-only` ✓ | Cambian quién ve el release; la segunda exige activar la suscripción. |
| `Payments will go to … via PayPal` ✓ | Destino de los cobros. No se cambia aquí. |

Los precios y comisiones **cambian por región y plan**: no cites cifras.

## Después de publicar (opcional, a petición del usuario)

- **Editar:** desde la página del álbum, `Edit` (cambia datos, precio, tracks). En un álbum publicado el botón de guardar dice `Update Album` ✓.
- **Notas para compradores:** el campo `add more:` de la descripción y los `bonus items`.
- **Estadísticas:** `Stats` en la barra superior ✓.
- **Promoción:** un tutorial sugiere poner el enlace de Bandcamp en redes y en la descripción de YouTube; Chatmu tiene skills para eso.

## Troubleshooting
- **La página cambió:** vuelve a `browser_read` y `browser_screenshot`; no uses refs viejos.
- **No encuentras un botón:** `browser_screenshot`, `browser_scroll` y `browser_read` otra vez. En la columna izquierda están `add track`, `add merch`, `Save Album Draft`.
- **Un aviso o banner tapa el formulario:** el aviso amarillo de Bandcamp Pro tiene una `x` para cerrarlo; la extensión rechaza clics sobre elementos tapados. El aviso negro de "Terms of Use" no lo aceptes tú.
- **El track no sube / WAV grande:** confirma que la URL sea del almacenamiento de Chatmu y que Chatmu Browser sea 0.1.6 o más reciente; si es anterior o el archivo solo está en el disco del usuario, que lo arrastre él al campo y tú continúas. Si supera el tope de la cuenta gratuita (291 MB por track ✓), pídele al usuario que decida: no se compra Pro.
- **Portada rechazada:** revisa que sea cuadrada, de al menos 1400 × 1400, `.jpg`/`.gif`/`.png` y de 10 MB o menos ✓.
- **Error de metadata o campo en rojo:** lee el mensaje exacto y corrige solo ese campo.
- **Sesión expirada:** vuelve al paso 2.
- **Etiquetas en otro idioma:** guíate por el orden de la página y por la captura; pregunta al usuario.
- **Pago/checkout:** si hay que pagar, **detente** y deja que el usuario pague. Nunca ingreses tarjetas.

## Éxito
La página del álbum (`https://<artista>.bandcamp.com/album/<nombre>`) se abre sin el aviso de "draft" y muestra
**`Buy Digital Album`** ✓. Si Bandcamp manda un correo de confirmación, recuérdale revisarlo.

## Pendiente de validar con una cuenta real
Esto salió solo de tutoriales (uno con capturas, dos por audio). Cuando alguien con cuenta corra el flujo con
Chatmu Browser, confirma o corrige:
- **La etiqueta exacta del botón de publicar** de un borrador y el mensaje de confirmación (no se vio en pantalla).
- Cómo cambiar el **idioma** de la interfaz si la cuenta no sale en inglés.
- Si `browser_allow_sites` acepta el subdominio del artista y qué pasa con el aviso de "Terms of Use".
- El límite real de **tags**, el tope por track en cuentas sin Pro y si hay **otros formatos de audio** admitidos además de `.wav`, `.aif`, `.flac`.
- La **política sobre música con IA** (solo la cita un video de una tienda competidora).
- La opción `subscriber-only` y el flujo de **pre-orden**, que no se recorrieron.
- Si el campo de moneda y el destino de pagos (PayPal) aparecen igual en cuentas de otros países.
