---
name: chatmu-dist-believe
description: >
  Distribuye un lanzamiento (single, EP o álbum) en Believe usando el navegador
  del propio artista con la extensión Chatmu Browser. Úsala SIEMPRE que el
  usuario pida "subir mi canción a Believe", "distribuir en Believe", "lanzar
  mi sencillo", "publicar mi EP", "subir el master", o cuando ya tenga cuenta en
  Believe (Backstage) y quiera hacer el release sin llenar formularios a mano,
  aunque no mencione la palabra "skill".
compatibility: claude.ai
category: ops
subcategory: distribution
shortDesc: >-
  Sube y envía un release en Believe Backstage con el navegador del artista.
tags: [distribution, release, upload, distributor, spotify, apple-music, dsp, distribuir, lanzamiento, believe, backstage, global]
version: "1.1"
---

# Believe — Distribución de un lanzamiento

**Tipo:** label · **Región:** global · **API:** partner · **Riesgo ToS:** medium

- Web: https://www.believe.com
- Panel donde se sube el release (**Believe Backstage**): https://www.believebackstage.com/ (así sale en la barra de direcciones de los 3 tutoriales; el release se arma en `/smartentry/<id>`, el catálogo en `/catalog/manager`)
- Acceso: **por invitación / a través de un sello o distribuidor de Believe.** No hay registro abierto en Backstage; el usuario tiene que tener ya su acceso (ver "Acceso" abajo).
- Precio/plan: lo fija el sello o distribuidor que da el acceso. **No prometas un precio.**
- Notas: Dueño de TuneCore. API/partner vía acuerdo.
- Perfil de flujo: label_workflow (invitación) (panel Backstage de un sello/sub-dashboard); API solo con acuerdo de partner
- Auth detectado: no visto (los tutoriales empiezan ya dentro del panel). El usuario entra por su cuenta.
- Verificación: el flujo sale de tutoriales; el dominio `believebackstage.com` se vio en la barra de direcciones. No se probó con una cuenta propia.

## Estado del flujo (léelo antes de actuar)

La sección **Flujo** sale de **3 tutoriales de canales distintos** (junio–noviembre de 2026), vistos por audio y por
capturas de pantalla. **Está de tutorial, sin probar con una cuenta propia.** Los tres canales ofrecen
sub-cuentas de Believe (son revendedores, con lo que eso implica) y hablan en bengalí, hindi e inglés: las
etiquetas de la interfaz se leyeron en las capturas, que están en **inglés**.
Si la pantalla real no coincide, **manda la pantalla** (`browser_screenshot` + `browser_read`) y sigue lo que ves, no esta página.

Fuentes:
1. TrackLab Music Distribution, *Believe Music Distribution Tutorial 2026* (en bengalí), 2026-06-09 — https://www.youtube.com/watch?v=d8GuxN9j6_I
2. One Cut Pro, *Believe Backstage Par Music Distribution: Complete Guide* (en hindi), 2026-08-20 — https://www.youtube.com/watch?v=u9GgfEyITRs
3. JIGGY DISTRO, *Believe music Distribution How to Upload an Album or EP to your Artist Dashboard* (en inglés), 2026-11-29 — https://www.youtube.com/watch?v=j0NAyxgDR0E
   (las capturas de este video llevan fecha de junio de 2025: probablemente es una grabación vieja resubida; la interfaz coincide con las otras dos)

**✓** = la etiqueta se vio en una captura del video. Sin ✓ = solo se dijo en el audio: confírmala en pantalla.
Las etiquetas están en **inglés**. Si la cuenta sale en otro idioma, busca el selector de idioma del panel o ubica por significado.

## Regla de oro

Trabajas **en la sesión del propio artista**, con su permiso, **un release a la vez**.
Nunca tipos contraseñas ni datos de tarjeta. Nunca haces acciones masivas
(**no uses "Multiple releases"**: es la carga masiva).
Cada clic que envíe, guarde, publique o pague **espera el Allow del usuario** en
la página (salvo que haya activado "Let the agent decide"). Si el usuario no está
presente para dar Allow, detente y pídeselo.

Además, en Believe:
- **Las tres casillas finales de Terms & Conditions son declaraciones legales del artista** (ISRC, YouTube, contenido de Believe).
  No las marques tú: léele el texto y márcalas solo con su "sí" explícito.
- **Solo contenido original.** Si el usuario dice que es un cover, no lo subas por este panel (ver paso 6).
- **Si el release acaba en borrador o rechazado, no lo reenvíes tú.** Dile al usuario que contacte a su representante del sello (ver Troubleshooting).

## Acceso (léelo antes de empezar)

Backstage es el panel de un **sello / sub-dashboard de Believe**. Según los videos, el acceso lo da un sello o distribuidor
y no se le da a todo el mundo; uno de ellos dice que pide contenido original propio y cierta audiencia en YouTube
(sin cifras confirmadas por otra fuente). **Si el usuario no tiene ya un acceso, no hay nada que subir:** dile que primero
tiene que conseguirlo con un sello o distribuidor de Believe. No intentes registrarlo ni crear cuentas.

## Pre-flight (antes de abrir el navegador)

1. `browser_status`. Si no está conectado: dile "Conecta Chatmu Browser en Chrome
   (icono → Connect this browser)" y espera. No sigas sin navegador.
2. Reúne del usuario o del catálogo de Chatmu:
   - Artista principal (nombre exacto). **Enlace o ID de su perfil de artista en Spotify y en Apple Music** si ya existen (si no, se pide crear la página nueva).
   - Tipo: single, EP o álbum (el panel lo llama "One release: Audio Release, EP or Single" ✓).
   - Título del release y de cada track. **El título del track debe ser idéntico al del release** en un single (un tutorial lo exige).
   - Género principal y subgénero (opcional; un tutorial recomienda no poner subgénero).
   - Idioma del título y de la letra.
   - Fecha de lanzamiento. La página recomienda una fecha y dice que el material debe entregarse **dos semanas antes** ✓ (ver paso 5).
   - **Nombre del sello** (se pide a mano: "Label"), líneas **P Line** y **C Line** (el tutorial hindi dice que se llenan solas al poner el sello; el bengalí las ve vacías: confírmalo).
   - **Nombre civil completo** (nombre y apellido, **no alias**) del compositor y del autor de la letra ✓.
   - Roles: intérprete (instrumento, p. ej. Voice), productor, autor, compositor; ingeniero de sonido opcional.
   - Explicit / not explicit / cleaned, y si es instrumental o con letra.
   - **ISRC:** la página lo genera ("Generated by Believe" ✓). Si el track ya tiene un ISRC de antes, dilo: pregúntale al usuario cómo manejarlo con su sello; no lo inventes.
   - Año de producción.
   - Audio **WAV** (la guía de la página también acepta FLAC ✓), 16 o 24 bits, 44.1 a 192 kHz; **no 32 bits** ✓. Todas las pistas del release con el mismo formato y los mismos bits/kHz ✓.
   - Portada **JPEG, sRGB, cuadrada**, de **3000×3000** (la guía de la página dice "entre 1440×1440 y 3000×3000" ✓; los tres videos usan 3000×3000; un tutorial vio rechazada una de 3150×3150: "Image dimensions are not correct"). Sin textos ni elementos no deseados.
3. Verifica que audio y portada tengan **URL pública HTTPS en el almacenamiento de Chatmu**
   (`data.chatmu.io`, `*.chatmu.io` o R2) para `browser_upload`.

> **`browser_upload` ya no tiene tope de 10 MB.** Con Chatmu Browser 0.1.6 o más reciente, la
> extensión descarga el archivo y lo pasa a la página por partes, así que un WAV master grande
> sube bien **si está en el almacenamiento de Chatmu** (`data.chatmu.io`, `*.chatmu.io` o R2). Si el
> archivo está solo en el disco del usuario, primero hay que subirlo a Chatmu (Chatmu Desktop lo hace
> solo; en la web, el usuario lo adjunta al chat y usas esa URL). Si la extensión es anterior, pide
> al usuario que arrastre el WAV al campo y sigues con el resto.

### Perfil: invitación (sello / sub-dashboard)

Believe tiene API de partner, pero solo con acuerdo. Si el usuario es partner con credenciales de API, úsala; si solo tiene Backstage, sigue el flujo de UI.

**Login:** no visto en los tutoriales. El usuario entra; el agente espera.

## Flujo

El panel guía **pregunta por pregunta** en la columna derecha, mientras a la izquierda se arma la ficha del release (portada, pistas,
fechas, territorios). Usa `browser_screenshot` al entrar y antes de cada pantalla: hay botones que el HTML no etiqueta.

### 1. Permisos y apertura
1. `browser_allow_sites` con `["https://www.believebackstage.com"]`. Pide al usuario que apruebe en Chrome.
2. `browser_open` en `https://www.believebackstage.com/`.

### 2. Detectar sesión (sin tocar contraseñas)
1. `browser_read`. Si ves un login, un campo de contraseña o una pantalla de acceso: **DETENTE**.
   Dile: "Inicia sesión tú en Believe Backstage; cuando estés dentro, dime 'listo' y sigo." No escribas credenciales.
2. Dentro ves el panel **"Welcome to Backstage!"** ✓ con el menú izquierdo: `One release`, `Multiple releases`, `Overview`, `Catalog`,
   `Analytics` (Powered by Datamusic), `Promotion`, `Finance`, `Legal` ✓. (La cuenta del tutorial bengalí no mostraba `Promotion` ni `Legal`: depende de la cuenta.)

### 3. Crear el release
1. Clic en **`One release`** ✓ (botón azul arriba del menú). No uses `Multiple releases`.
2. Ventana **"New release"**, paso 1/2 ✓: *"What is the type of your new release?"* con opciones de tipo (la primera es **Audio** ✓, y otras como `Video` y `Ringtone` ✓).
   Elige **Audio** y no marques otro; **`NEXT`** ✓.
3. Pide el **título del release** (en los videos se escribe y se pulsa `Create`; este paso no se vio en captura: confírmalo). El título del track debe ser el mismo.
4. Se abre **"Ready to upload your assets?"** ✓ con la "Guide to uploading" (specs de audio, portada y consistencia) y la zona
   *"Drag and drop your files here or select them from your device"* ✓ con "Accepted assets: Audio (wav, flac), Cover (jpeg…)" ✓. También hay un botón **`CREATE TRACK`** ✓ para crear la pista sin archivos y subirlos después.

### 4. Archivos
1. Sube **portada y audio en la misma zona** (los tutoriales los arrastran juntos). `browser_upload` con la URL pública del WAV y de la portada.
2. Abajo a la derecha sale un panel "Uploading 2 files" con el avance, y luego **"Upload complete"** ✓. Espera al 100 % (`browser_wait` con "Upload complete").
3. **Sube pocas pistas a la vez.** Un tutorial (un álbum de 13 pistas) vio que al soltar demasiadas juntas no subían ("No asset yet" en cada pista) y
   tuvo que repetir en tandas; también dice que hace falta buena conexión. Para álbumes, sube por tandas y confirma que cada pista muestre su archivo.
4. Cuando termina, la cabecera oscura de la izquierda muestra la portada ("Cover uploaded" ✓) y el nombre de la pista.

### 5. Datos del release (**`EDIT RELEASE INFO`** ✓, o las ventanas que el panel va abriendo)
La ficha "Release information" ✓ lista: `Release title *`, `Version` (None), `Genre *`, `Contributing artist(s)`, y en "Main information" `Label *`, `Production year`, `P Line *`, `C Line *`, `UPC *` ("Generated by believe"), `Producer catalog number`, `Price range` ("Default price"), `Release type` (SINGLE). Lo marcado con asterisco es obligatorio ✓.
- **Genre** ✓: ventana *"What is the genre of this release?"* con lista, `Sub-genre` y `APPLY` ✓. Dos tutoriales ponen el género según la música (p. ej. World Music, Indian / Hindi; Blues / Traditional Blues).
- **Label** ✓: ventana *"What is the label name?"* (texto) y `APPLY`. Tras ponerlo, `P Line` y `C Line` deberían rellenarse (un tutorial); si siguen vacías, pídeselas al usuario (año + titular).
- **Release date** ✓: ventana *"When will this release be live?"* con una fecha recomendada ("We recommend setting your release date to …"), el texto de que el producto debe entregarse **dos semanas antes** de la fecha, y la casilla **"The release has already been released before (digitally or physically)"** ✓ (déjala vacía salvo que sea un relanzamiento real). `APPLY`.
  Los tutoriales no coinciden: el hindi y el bengalí recomiendan poner hoy o mañana para salir rápido (si no, "se alarga 15–20 días"); la página recomienda ~2 semanas. **Usa la fecha recomendada salvo que el usuario pida otra** y avísale del riesgo de retraso si es menor de dos semanas.
- En la pestaña **Release dates** hay **`ADD EXCLUSIVE RELEASE DATE (OPTIONAL)`** y **`ADD PREORDER DATE (OPTIONAL)`** ✓: déjalos vacíos salvo petición. En **Distribution restrictions**: "Distributed Territories: All Eligible Territories" y "Distributed Stores: All Eligible Stores" ✓; pregunta al usuario antes de restringir.
- **Price range:** déjalo en `Default price` salvo que el usuario diga otro.

### 6. Datos de cada pista
En cada pista (panel "Track(s)" a la izquierda) el panel va abriendo preguntas:
1. **Track title** ✓: *"What is the title of track 01?"* → `NEXT`.
2. **Artista principal** ✓: *"What is the Artist Page on Spotify for <artista>?"* con una lista de perfiles parecidos (con seguidores y un icono de enlace para abrirlos).
   Elige el del artista **comprobando el enlace**; si no está: `NOT IN THE LIST` (un tutorial) o, para un artista nuevo, **`REQUEST NEW PAGE CREATION`** ✓ —
   sale un aviso ✓ *"Are you sure? Next releases from this artist will be delivered to the newly created artist page. Be sure to check if this artist already has an artist page."* con `REQUEST NEW PAGE CREATION` / `CHECK AGAIN`.
   Solo pide la página nueva si el usuario confirma que **no** tiene perfil. También se puede pegar el enlace o ID en **"Paste your Artist Page link or ID"** ✓.
   **Repite lo mismo para Apple Music** (los tutoriales lo hacen igual). Al terminar, el artista muestra los iconos de Spotify y Apple.
3. **Roles** ✓: *"What are the roles for this contributor?"* — `Main Artist` con **`Instrument(s)`** ("Select up to 3 instruments"; para un cantante, `Voice`) ✓.
   Si el instrumento queda vacío, un tutorial dice que el envío final falla: **no lo dejes vacío**. Botones `PRODUCER ROLE`, `SOUND ENGINEER ROLE`, `ADD ANOTHER ROLE`, `ADD ANOTHER CONTRIBUTOR` ✓ y un desplegable de pistas (para aplicar el rol a varias a la vez) ✓.
   Si el artista es también autor/compositor/productor, se añaden esos roles al mismo contribuyente (`Author`, `Producer` ✓). Si no, `NEXT`.
4. **Composer** ✓: *"Who is the Composer of track 01?"* — **nombre civil completo (nombre y apellido), no alias** ✓. Si no sale en la lista, `NOT IN THE LIST` ✓. El **autor** (letra) es obligatorio igual (un tutorial). Sound engineer es opcional.
5. **Lyrics** ✓: *"What are the lyrics for track 01?"* — `With lyrics` / `Instrumental` ✓, `Select a language` ✓ (el idioma de la letra), el texto de la letra, y `Not explicit` / `Explicit` / `Cleaned` ✓; `APPLY`.
   Un tutorial dice que se debe elegir `Not explicit` si no lo es; los demás marcadores, no.
6. **Main information** de la pista ✓: `Track type *` (**`Original`** ✓), `Track title language *` (p. ej. Bengali, Bangla ✓), `Genre *`, `Lyrics`; **Additional information** ✓: `ISRC *` ("Generated by Believe"), `Production year *`, `Price range`, y el tiempo de inicio del preview (`Start time`: segundos desde donde arrancan TikTok y redes; **sin ✓**, un tutorial lo muestra con 120 s por defecto; conviene poner un punto de 15 a 40 s donde está lo mejor de la canción).
   - **Track type:** solo `Original` (tu propia canción). **Si es cover, no lo subas aquí**: pregunta al usuario y que consulte con su representante del sello (un tutorial).
   - Los títulos y nombres: cada palabra con inicial mayúscula (un tutorial).
   `CLOSE` ✓ cuando todo esté completo; si falta algo obligatorio, la página lo marca.

### 7. Revisión humana (obligatoria)
1. `browser_screenshot` + `browser_read` de la ficha completa (cabecera con título, artista, label, género, tipo; pistas; fecha; territorios y tiendas).
2. Resume al usuario en 5 líneas: título, artista, tracks, fecha, tiendas/territorios.
3. Pregunta: "¿Lo envío así?" y espera un sí explícito.

### 8. Declaraciones y envío
1. Aparece **"Terms & Conditions"** ✓: *"Please confirm that you have understood and that you agree to the following Terms & Conditions, and delivery guidelines."* con tres casillas ✓:
   - `I understand and agree to the ISRC Terms and Conditions`
   - `I understand and agree to the Youtube Content Guidelines`
   - `I understand and agree to the Believe Content Guidelines`
   Léele cada una (con su enlace) y márcalas **solo con el "sí" explícito del usuario**. Luego `AGREE` ✓ y al final `SUBMIT` ✓ (queda gris hasta aceptar).
2. **`SUBMIT` es el envío.** Avisa antes: "Voy a enviar el release; te va a pedir Allow en la página." Si dice que no, no reintentes.
3. Éxito: ventana ✓ *"Your release has been successfully submitted"* — "will shortly appear in your catalog and will soon be reviewed by our teams. In the meantime, you can update the promotional information for your release." con `BACK TO HOME` y `PROMOTE MY RELEASE` ✓. No pulses `PROMOTE MY RELEASE` sin que el usuario lo pida (es otra sección, puede tener cobros).

### 9. Cierre
- Reporta: título, artista, fecha y "enviado a revisión en Believe Backstage".
- **Catalog → All Releases** ✓ (`/catalog/manager`): ahí aparece el release. En un tutorial: una **palomita** = publicado/entregado; un **reloj** = en revisión.
- Si pasa a **borrador** tras enviarlo, no lo edites ni lo reenvíes: ver Troubleshooting.
- Los tutoriales no dan tiempos de revisión fiables. No prometas una fecha de salida.
- Recuérdale revisar el correo del sello o distribuidor.

## Requisitos de archivo (de la guía "Guide to uploading" de la página ✓ y los tutoriales)

| Cosa | Requisito |
|---|---|
| Audio | WAV (también FLAC ✓), 16 o 24 bits, 44.1 a 192 kHz; no 32 bits ✓. Mismo formato y mismos bits/kHz en todas las pistas ✓ |
| Portada | JPEG, sRGB, cuadrada; la guía dice entre 1440×1440 y 3000×3000 ✓; los videos usan 3000×3000. Sin textos no deseados |
| Nombres de compositor/autor | Nombre civil completo, no alias ✓ |

## Cobros opcionales

En los tres tutoriales no se ve ningún extra de pago en el flujo de subida. La sección **`Promotion`** y el botón **`PROMOTE MY RELEASE`** ✓ existen aparte:
**nunca los uses sin que el usuario lo pida con nombre.** Si aparece cualquier cargo o pantalla de pago, **detente** y deja que el usuario decida.

## Troubleshooting
- **La página cambió:** vuelve a `browser_read` y `browser_screenshot`; no uses refs viejos.
- **No encuentras un botón:** `browser_screenshot`, `browser_scroll` y `browser_read` otra vez; las ventanas de pregunta se abren en la columna derecha.
- **"Image dimensions are not correct":** la portada no cumple (un tutorial: una de 3150×3150 fue rechazada). Reexporta a 3000×3000 JPEG sRGB.
- **Las pistas dicen "No asset yet":** no subieron (un tutorial lo vio al soltar un álbum entero). Vuelve a subir en tandas pequeñas y revisa la conexión.
- **No sube el envío / `SUBMIT` gris:** falta un campo obligatorio (instrumento del artista, label, P/C Line, compositor, autor, idioma) o no se aceptaron las tres casillas. Revisa el marcado con asterisco.
- **El release pasó a borrador (draft) tras enviarlo:** un tutorial insiste en **no editarlo ni reenviarlo**, y contactar al representante del sello: dice que reenviarlo sin hablar con él puede dejar la canción bloqueada para siempre. Haz eso: avisa al usuario y detente.
- **Cover o contenido ajeno:** `Track type` solo `Original`; los covers se consultan con el representante del sello.
- **Sesión expirada:** vuelve al paso 2.
- **El WAV no sube:** confirma que la URL esté en el almacenamiento de Chatmu (`data.chatmu.io`, `*.chatmu.io` o R2) y que Chatmu Browser sea 0.1.6 o más reciente; si es anterior o el archivo solo está en el disco del usuario, que lo arrastre él al campo y tú continúas.
- **Pago/checkout:** si hay que pagar, **detente** y deja que el usuario pague. Nunca ingreses tarjetas.

## Éxito
Sale "Your release has been successfully submitted" y el release aparece en **Catalog → All Releases** en revisión.
Si el sello manda correo de confirmación, recuérdale revisarlo.

## Pendiente de validar con una cuenta real
Esto salió solo de tutoriales. Cuando alguien con acceso a Backstage corra el flujo con Chatmu Browser, confirma o corrige:
la URL real de entrada y el login (el usuario entra solo; no se vio en ningún video), la pantalla del título del release y el botón `Create`,
si `P Line` y `C Line` se rellenan solas, el campo de **Start time** (etiqueta y valor por defecto), el selector de instrumento (dejarlo vacío bloquea el envío),
cómo se maneja un ISRC existente, qué ven los álbumes con muchas pistas, la medida exacta de portada aceptada (3000×3000 vs. el rango 1440–3000),
la regla de las dos semanas frente a "poner hoy o mañana", el tiempo de revisión, y qué pasa con la sección `Promotion`.
