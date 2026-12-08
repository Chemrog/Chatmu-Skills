---
name: chatmu-royalty-songtrust
description: >
  Registra canciones en Songtrust (administración de publishing global) usando el
  navegador del propio artista con la extensión Chatmu Browser. Úsala SIEMPRE que el
  usuario pida "registrar mi canción en Songtrust", "cobrar mi publishing",
  "reclamar mis regalías de composición", "dar de alta mi catálogo en Songtrust",
  "agregar el ISRC / ISWC a una canción", o cuando haya que cruzar el catálogo de
  Chatmu con lo que Songtrust tiene registrado, aunque no mencione la palabra "skill".
compatibility: claude.ai
category: ops
subcategory: royalties
shortDesc: >-
  Registra obras en Songtrust (publishing administrado) con el navegador del artista.
tags: [royalties, recaudacion, cobrar-regalias, publishing_admin, songtrust, global]
version: "1.1"
---

# Songtrust — Registro de obras (administración de publishing)

**Tipo:** artist (compositor/artista independiente) · **Región:** global · **API:** none

- Web: https://www.songtrust.com
- Panel (tras iniciar sesión): Dashboard con menús **Songwriters**, **Songs**, **Royalties**, **YouTube**.
- Qué cobra: la parte de **publishing** (composición: letra y música), no la grabación. Según los tutoriales,
  recoge regalías internacionales y también las domésticas de entidades como The MLC y Music Reports.
- Perfil de flujo: self_serve_upload (alta de obras una por una)
- Precio: el alta del compositor es de pago; los tutoriales citan cifras y modelos de cobro que no se
  verificaron aquí: **no prometas un precio**, que lo vea el usuario en pantalla.

## Estado del flujo (léelo antes de actuar)

La sección **Flujo** sale de **2 tutoriales de 2026 con pantalla** (canales distintos), más un tercero
**conceptual** (sin pantalla de Songtrust) usado solo para las reglas de fondo.
**Está de tutorial, sin probar con una cuenta propia.** Si la pantalla real no coincide, **manda la pantalla**
(`browser_screenshot` + `browser_read`) y sigue lo que ves, no esta página.

Fuentes:
1. WesTheTech Productions, *HOW TO REGISTER A SONG ON SONGTRUST*, 2026-01-22 — https://www.youtube.com/watch?v=4gpCTeabQEw
2. CBee SUPREME, *How to Register with Songtrust (2026)*, 2026-07-31 — https://www.youtube.com/watch?v=bV6adQRAOxA (video corto, 2:47)
3. Sir Gamma, *Are You Missing Out? IPRS vs Songtrust for Independent Artists*, 2026-03-24 — https://www.youtube.com/watch?v=SvYk6LPAheY
   (en hindi/inglés, centrado en India: solo para entender publisher share vs writer share y el riesgo de doble registro; no tiene pantallas de Songtrust)

**✓** = la etiqueta se vio en una captura del video. Sin ✓ = solo se dijo en el audio: confírmala en pantalla.
La interfaz está en **inglés** en los videos; si la cuenta sale en otro idioma, busca por significado.

## Regla de oro

Sesión del propio artista, **un registro a la vez**. Nunca tipos contraseñas, datos de tarjeta ni datos fiscales.
Cada clic que envíe, guarde, publique o pague **espera el Allow del usuario**. Si no está presente, detente.

Además, en Songtrust:
- **Nunca compres ni aceptes un cobro** (el alta de compositor, "purchase writer's credit") sin que el usuario lo pida
  y lo haga él en el checkout. Tú te detienes ahí.
- **La casilla final es una declaración legal del usuario** (confirma que los splits son correctos y asume la
  responsabilidad por reclamos erróneos). No la marques tú: léele el texto y márcala solo con su "sí" explícito.
- **`Submit` es definitivo en la práctica**: la página avisa que ya no se pueden cambiar los datos una vez enviada la canción a
  las sociedades; los cambios luego se piden por soporte con documentación o split sheet. Verifica todo antes.
- **Los splits suman 100 %.** Solo la parte de composición; nada de porcentajes de la grabación.

## Pre-flight (antes de abrir el navegador)

1. `browser_status`. Si no está conectado: dile "Conecta Chatmu Browser en Chrome (icono → Connect this browser)" y espera.
2. **Quién se registra:** el **compositor/escritor** (songwriter) por su **nombre legal**, no el nombre artístico. Si hay
   co-escritores (letristas, productores, artistas invitados), también cuentan como creadores de la obra.
3. **Requisitos previos** (dos tutoriales coinciden; uno de ellos los llama obligatorios):
   - La canción **ya está distribuida/lanzada**, porque hay que enlazar la grabación y su **ISRC**.
   - El compositor **ya está registrado en una sociedad de gestión (PRO)** y tiene su **IPI**. Si no tiene PRO, Songtrust lo
     manda primero a afiliarse (BMI, ASCAP u otra asociada): hazlo **antes** de seguir. (Un tutorial.)
   - Un tutorial recomienda esperar **un par de semanas tras el lanzamiento** para que la grabación aparezca al buscarla.
4. Reúne del usuario o del catálogo de Chatmu (MCP), por canción:
   - Título (y títulos alternos si existen), idioma.
   - **Compositores con nombre legal, IPI y porcentaje** (deben sumar **100 %**). Mismo split que otra canción: se puede copiar.
   - **ISWC**: lo asigna la PRO al registrar la obra. **No lo inventes**: si aún no lo tiene, pídelo a la PRO o déjalo vacío (ver Pendiente).
   - **ISRC** de la grabación (el de la distribuidora) y nombre de artista exactamente como salió en Spotify.
   - Letra completa y, si hay, el coro por separado; si es instrumental, sin letra.
   - ¿Es dominio público? ¿Se usó IA generativa en la creación o producción? (el usuario responde, no tú).
5. Arma la tabla de trabajo antes de tocar el navegador:
```
Obra | Compositores (nombre legal / IPI / %) | ISWC | ISRC | Letra | Dominio público | IA | Estado en Songtrust
```
   Si los porcentajes no suman 100, **detente y pregunta**. Muestra la tabla y espera el visto bueno.

## Flujo

### 1. Permisos y apertura
1. `browser_allow_sites` con `["https://www.songtrust.com"]`.
2. `browser_open` en `https://www.songtrust.com`.

### 2. Detectar sesión (sin tocar contraseñas)
1. `browser_read`. Si ves login o campo de contraseña: **DETENTE**. Dile: "Inicia sesión tú en Songtrust; cuando estés dentro, dime 'listo' y sigo."
2. Crear la cuenta es gratis según un tutorial; el cobro llega al dar de alta al compositor. Si no hay cuenta, que el usuario la cree.
3. Al confirmar, ubica el panel: barra con **Dashboard, Songwriters, Songs, Royalties, YouTube** ✓ y el saludo de la cuenta.

### 3. Abrir el alta de canción
Menú **Songs** ✓ → **Add Song** ✓ (el menú también ofrece **Manage Songs** ✓). Abre la página **"Add new song"** ✓ con la etiqueta
`Draft` ✓ y un contador **"Required fields: Save as draft 0/2 · Submit for registration 0/4"** ✓ que sirve de guía de lo que falta.

### 4. Song information
- **Song Title** ✓ (obligatorio). **Alternate song titles** ✓: botón `Add an alternate song title`, opcional.

### 5. Songwriters
Sección **Songwriters (Required)** ✓: "List everyone who contributed to the song's composition (lyrics or music)…" y una nota ✓ de que
se refiere **solo a la composición, no a la grabación**. Hay un contador **Total Ownership** ✓ que debe llegar a 100 %.
1. Botón **Copy previous splits** ✓ si el reparto es igual al de otra canción.
2. Al elegir songwriter aparece el cuadro **"Writer Ownership Agreement"** ✓: "Did you … collaborate with anyone on this work…?"
   con `Yes, this song has co-creators` ✓ / `No, I am the only creator` ✓ y `Submit`. Responde según el split real del usuario.
3. Campo **Songwriter** ✓ (escribe 2 o más caracteres): busca al compositor ya dado de alta. Si no está, el desplegable ofrece
   **Add new Songtrust writer** ✓ → lleva a la compra del crédito de compositor (un tutorial lo llama "purchase writer's credit"). **Aquí te detienes**:
   el usuario decide y paga él. Al volver, escribe el nombre legal y elígelo de la lista.
4. Campo **Percentage** ✓ por compositor. **Add another co-writer** ✓ para más. Un tutorial dice que Songtrust solo trabaja con el total de 100 %.

### 6. ISWC
Campo **ISWC** ✓ con formato de ejemplo `T-123456789-1` ✓ (con guiones, sin puntos). La caja de ayuda **"What is an ISWC?"** ✓ lo describe
como el código que permite rastrear la obra globalmente. Lo da la PRO al registrar la obra: **no lo inventes**. Si la pantalla
rechaza el formato, ajusta guiones tal como el ejemplo (ver Discrepancias).

### 7. Lyrics
Sección **Lyrics** ✓: **Language** ✓ (select), **Full Lyrics** ✓, **Chorus Lyrics** ✓ (déjalo vacío si no hay coro). Hay guía de formato
de LyricFind ✓. Si la canción es instrumental, un tutorial la registró sin letra. Copia la letra tal cual la dio el usuario.

### 8. Declaraciones de la obra
- **Public domain song** ✓: `Yes, this is a public domain song` / `No, this is not a public domain song` ✓. La página avisa ✓ de que las obras en
  dominio público ganan tasas menores. Responde con la verdad (pregunta al usuario).
- **AI involvement** ✓: "Was any generative AI tool used in the creation or production of this work?" `Yes` / `No` ✓.
  **Nunca respondas `No` para ahorrar pasos**; si el usuario no sabe, pregúntale cómo se hizo la canción. (Solo lo mostró un tutorial; el otro, de enero, no lo enseña.)

### 9. Confirmar y enviar (revisión humana obligatoria)
1. Al final: texto "Please confirm all splits and collaborator information are accurate, and you agree to assume liability…" ✓ con la casilla
   **"Yes, I confirm and agree."** ✓ (declaración del usuario: **solo con su "sí"**).
2. Aviso **"Before you submit"** ✓: no se pueden hacer cambios una vez enviada la canción a las sociedades; los cambios se piden por **Support Form** con documentación o split sheet.
3. Botones **Go back** ✓ y **Submit** ✓ (el botón se activa al marcar la casilla; el segundo tutorial lo llama "Submit for registration").
4. Resume al usuario en pocas líneas: título, compositores y %, ISWC, ISRC, letra sí/no, dominio público, IA. Pregunta: "¿La envío así?" y espera sí explícito.
5. **`Submit` es el envío.** Avisa antes: "Voy a enviar la obra; te va a pedir Allow en la página."

### 10. Añadir la grabación (ISRC) — no se acaba al enviar
Tras `Submit` aparece **"Song Added"** ✓: "But wait, you're not done! … you must add a recording…" con `Skip for now` ✓ y `Add ISRC` ✓. Dice ✓
que el ISRC puede añadirse después, **pero es obligatorio para el registro de la canción**.
1. `Add ISRC` → página **"Add Recording"** ✓ con dos pestañas: **Search Spotify** ✓ y **Manual** ✓.
2. En **Search Spotify**: escribe el **nombre del artista** y pulsa **Search by artist** ✓. La tabla muestra Artwork, Artist, Track, Album, **ISRC**, Preview y Recording ✓.
3. Localiza la fila con el título e ISRC correctos y pulsa **+ Add** ✓. Un cuadro confirma que se añadió la grabación y el botón **Add & back to song** ✓ regresa a la canción.
4. Si la canción no aparece en la búsqueda, usa la pestaña **Manual** ✓ (Pendiente de validar: sus campos no se vieron).
5. Confirma que ISRC y título coinciden con lo que entregó la distribuidora.

### 11. Cierre
- Reporta: título, compositores/%, ISWC, ISRC y "enviado a Songtrust".
- Qué sigue (de los tutoriales): se puede ver el **estado del registro** en la canción; cuando llega a **"monitoring"** ya está en seguimiento.
  Un tutorial dice que el cobro tarda **de 3 a 6 meses en algunas canciones y hasta 1 o 2 años en otras** (un tutorial, sin confirmar).
- Repetir por **cada canción**, también las de un álbum (un tutorial).

## Reglas de fondo (publishing)

- **Publisher share vs writer share:** la regalía de composición se divide en parte de escritor y parte de editor (publisher). Songtrust actúa para el
  independiente que **no cobra su parte de editor** (un tutorial). El editor es quien posee letra/composición; un compositor que cedió sus derechos ya no es editor.
- **No registres la misma obra en dos administradores de publishing** (por ejemplo, Songtrust y la cuenta de editor de una sociedad local): puede quedar
  **en disputa y sin pago**, a veces sin aviso (un tutorial, centrado en India). Si el usuario ya tiene editor o administrador, **pregúntalo antes**.
- **PRO ≠ Songtrust:** la PRO recoge la parte de escritor/ejecución; Songtrust se apoya en el IPI del compositor y su PRO para cobrar el publishing (dos tutoriales).

## Cobros opcionales

| Opción | Qué es |
|---|---|
| Alta de compositor ("Add new Songtrust writer" / "purchase writer's credit") ✓ | Pago al dar de alta por primera vez a un compositor. Lo paga el usuario. No cites cifras. |

No hay más extras vistos en pantalla. Si aparece otro cobro, **detente** y deja que el usuario decida.

## Troubleshooting
- **La página cambió:** vuelve a `browser_read` y `browser_screenshot`; no uses refs viejos.
- **El compositor no aparece en el buscador:** falta el alta de compositor (cobro): vuelve al paso 5.3.
- **"Submit" deshabilitado:** revisa el contador "Required fields … Submit for registration" y la casilla "Yes, I confirm and agree.".
- **La grabación no aparece en Search Spotify:** espera unas semanas desde el lanzamiento, revisa el nombre del artista, o prueba **Manual**.
- **Rechaza el ISWC:** formato `T-123456789-1` (con guiones, sin puntos). Un tutorial habló de "slash" tras la T; probablemente se refería al guion. Confirma en pantalla.
- **Sin PRO / sin IPI:** primero afíliate a una PRO (paso de Pre-flight); no inventes el IPI.
- **Pago o datos fiscales (W-9/W-8BEN):** **detente**; los captura el usuario. Nunca ingreses tarjetas ni datos fiscales.
- **Sesión expirada:** vuelve al paso 2.

## Éxito
Cada obra con estado claro: registrada (con ISRC añadido y estado visible en la canción), pendiente (borrador sin ISRC) o con
disputa/duda anotada, y sin splits distintos de 100 %.

## Pendiente de validar con una cuenta real
Esto salió solo de tutoriales. Confirmar o corregir con Chatmu Browser:
- Si el **ISWC** es obligatorio al enviar o solo recomendado (un tutorial no pudo enviar sin completar secciones; no se vio cuáles) y si se puede dejar vacío.
- La pestaña **Manual** de "Add Recording" y qué pasa con canciones aún no en Spotify.
- La pantalla de **alta de compositor** (campos, IPI/PRO y cobro) y los campos fiscales.
- Si las preguntas **AI involvement** y **Public domain** siguen en la versión actual (el tutorial de enero no las enseña).
- Los **plazos** de procesamiento y de cobro (un tutorial: 3 a 6 meses o 1 a 2 años) y los estados que muestra la canción (**monitoring** y otros).
- El flujo para **cargas masivas, reclamar obras ya existentes o corregir splits** (no se vio; por ahora solo por soporte).
