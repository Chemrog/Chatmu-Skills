---
name: chatmu-pro-bmi
description: >
  Registra obras musicales (composición y letra) en BMI, la sociedad de
  derechos de autor de Estados Unidos, usando el navegador del propio artista.
  Úsala SIEMPRE que el usuario pida "registrar mi canción en BMI",
  "dar de alta mi obra", "cobrar regalías de autor en Estados Unidos",
  "registrar mi composición", o cuando un artista de Estados Unidos necesite
  que sus obras queden declaradas para performance, aunque no diga "skill".
compatibility: claude.ai
category: ops
subcategory: publishing
shortDesc: >-
  Da de alta obras y splits en BMI (Estados Unidos) con el navegador.
tags: [pro, performance, royalties, register-work, copyright, regalias, registro-de-obra, derechos-de-autor, bmi, us]
version: "1.1"
---

# BMI — Registro de obras (Estados Unidos)

**País:** Estados Unidos · **Región:** NORTH_AMERICA

- Web: https://www.bmi.com
- Portal: https://www.bmi.com/login
- Ruta típica: Online Services → Register a New Work (en la barra lateral) → botón verde **Add New Work**
- Auth detectado: form
- URL final de login: https://www.bmi.com
- Hosts vistos en las barras de direcciones de los videos: `ols.bmi.com` (inicio de Online Services) y
  `applications.bmi.com` (listado "In-Process Works" y asistente "New Work").

## Estado del flujo (léelo antes de actuar)

La sección **Flujo** sale de **3 tutoriales de 2026 de canales distintos**, vistos por audio y por
capturas de pantalla. **Es de tutorial, sin probar con una cuenta propia.** Si la pantalla real no
coincide, **manda la pantalla** (`browser_screenshot` + `browser_read`) y sigue lo que ves, no esta página.

Fuentes:
1. Youngman Empire, *Register You Works With BMI 2026*, 2026-01-23 — https://www.youtube.com/watch?v=OXX5z_AV4eU
2. Taiwan Barber (Mixleplix Academy), *How to Set Up a BMI Account & Register Your First Song | Step-by-Step Guide*, 2026-09-01 — https://www.youtube.com/watch?v=VIvvRALVkbk
3. Supa Hendo, *How to Register Music on BMI*, 2026-10-18 — https://www.youtube.com/watch?v=ms51xS3lB14

**✓** = la etiqueta se vio en una captura del video. Sin ✓ = solo se dijo en el audio: confírmala en pantalla.
Las etiquetas están en **inglés**. Si la cuenta sale en otro idioma, usa el selector **Language** de la
cabecera del asistente ✓ (en el inicio de Online Services hay un selector "English" ✓) o busca por significado.

## Qué es y qué no

BMI es una sociedad de gestión (PRO): recauda **derechos de performance/composición** (no distribuye audio y
no pide el master para registrar la obra: el resumen final dice que no hace falta subir ninguna grabación ✓).
El registro es para que las regalías de autor lleguen a las personas correctas. Si el artista además quiere
registrar la obra como evidencia legal, eso es el registro nacional (otra skill).

Dos entidades distintas en BMI (un tutorial): el **escritor** (compositor/letrista) y la **editorial**
(publisher). Quien registra obras entra con su cuenta de **afiliado** y, al empezar, elige a nombre de qué
cuenta (escritor o editorial) se da de alta la obra (ver paso 3).

## Buscador público de BMI / Songview (Chrome, 5 dic 2026, sin cuenta)

URL: https://repertoire.bmi.com/ ("BMI | Songview Search"). Campos de búsqueda ✓: **Title, Performer, Writer/Composer, Publisher, BMI Work ID, ISWC** (selector + caja "starts with") y alcance **Songview** (por defecto: BMI + obras reconciliadas de otras sociedades), **BMI Repertoire** (solo obras con interés BMI) o **100% BMI Works**.
Songview (https://www.songview.com/) es la fuente conjunta de ASCAP y BMI (GMR y SESAC colaboran): "más de 40 millones de obras" con compositores, editoras y shares de uso público. Sus botones llevan a https://www.ascap.com/repertory y https://repertoire.bmi.com/.
- **Puerta de términos:** al buscar, BMI redirige a "Disclaimer / Restrictions regarding the use of the data platform" con botón **Accept**. Aceptarla es decisión del usuario; el 5 dic 2026 el usuario dio su permiso en chat y se aceptó una vez. Si pide aceptar de nuevo, confirma con el usuario.
- **Resultados (probado, "Get Lucky" → 165 results found):** tabla ✓ **Title, BMI Work ID, Writers / Composers, Performers**; leyenda "Reconciled" y "BMI Award Winning Song"; botones Help, Print All, Expand All. Al abrir una obra: **Total % Controlled** (BMI 62.50%), **ISWC**, tabla de escritores con **Name, Affiliation (BMI/GMR/…), IPI #** y su % BMI, y de editoras con Name, Affiliation, IPI # y % BMI.
- Cómo leerlo: el % Controlled es lo que controla BMI; escritores/editoras de otra sociedad (GMR, PRS…) aparecen con su afiliación (vía Songview). Muchos resultados con el mismo título: distingue por escritores e ISWC.
- Pendiente de validar: filtros por Performer/Publisher y "100% BMI Works".

## Regla de oro

Sesión del propio artista, una obra a la vez, sin contraseñas, sin pagos.
Cada clic que envíe, guarde o declare **espera el Allow del usuario** en la página.
Además:
- **La casilla final es una declaración legal del usuario** (que la información es exacta y que aceptó los
  Terms & Conditions ✓). No la marques tú: léele el texto y márcala solo con su "sí" explícito.
- **Nunca inventes porcentajes ni datos de coautores.** Si no los tienes, pregunta.
- **No crees cuentas ni afilies al usuario.** Afiliarse a BMI es un trámite aparte, de datos personales y de
  pago/contrato bancario: lo hace el usuario.

## Pre-flight (antes de abrir el navegador)

1. `browser_status`. Si no está conectado, pídele conectarlo.
2. Confirma que el artista **ya es afiliado de BMI** y puede entrar a Online Services. Si no lo es, este
   flujo no aplica: primero debe afiliarse desde **Join BMI** en bmi.com (los tutoriales lo mencionan como
   solicitud en línea con verificación de correo; el trámite lo hace el usuario). Avísale. Un tutorial dice que
   solo se puede estar en **una** sociedad (BMI, ASCAP, SESAC…) a la vez.
3. **Quién puede registrar:** el propio afiliado (cuenta de escritor) o su **editorial** afiliada
   (cuenta de editorial: en el listado aparece como una entidad distinta). Un coautor que **no** está
   afiliado no registra nada: se le añade como escritor con nombre y apellido.
4. Pregunta si ya hay **editorial o administrador** (publisher) que represente al usuario. Un tutorial advierte que
   si registras "sin editorial" una obra que luego administra un tercero, los porcentajes pueden chocar al
   sincronizarse con otras sociedades: confírmalo con el usuario antes de contestar "No" en el paso de editoriales.
5. Reúne, **para cada obra**:
   - **Título** (un tutorial recomienda copiarlo exacto; el sistema lo guarda en mayúsculas) y, si aplica, títulos alternos con su idioma.
   - **Contenido:** música y letra, o solo música. **Idioma.** Duración (opcional).
   - ¿Es **dominio público / arreglo / versión con letra traducida**? ¿Lleva **samples o medleys**? (la mayoría: No.)
   - **Autores/compositores:** nombre legal, rol (compositor, letrista o ambos), **IPI** si lo tiene (el campo se llama
     **IP NAME #**; para un afiliado de BMI aparece solo), sociedad (affiliation) y **porcentaje**.
   - **Editorial** de cada autor, si la hay: nombre, **ownership %** y **collection %**.
   - **Artista(s)** que graban la obra, y la **grabación**: formato (single, EP, LP/álbum), título, fecha de lanzamiento (opcional) y sello (si hay).
   - ¿Se creó para cine, TV, teatro o librería musical? (casi siempre No.)
   - **ISWC:** ningún tutorial muestra un campo ISWC en el formulario. No lo pidas ni lo escribas (ver "Pendiente de validar").
     Un tutorial dice que un **UPC o ISRC** ya existente puede ir en el campo opcional "Additional Related Information" del resumen.
6. **Verifica los porcentajes antes de abrir nada** (reglas en el paso 5 del flujo). Si no cuadran, corrígelo con el usuario.

## Flujo

El asistente **New Work** tiene 5 pasos, con pestañas ✓: `1. WORK INFO` · `2. OTHER WORKS` ·
`3. PUBLISHERS & WRITERS` · `4. ARTISTS & RECORDINGS` · `5. SUMMARY`. Arriba a la derecha hay **Save and Exit** ✓
(en el paso 1 solo **Exit**). Cada paso termina con **Next** (y **Back**). Usa `browser_screenshot` al entrar
a cada paso: muchos campos están en ventanas emergentes (modales).

### 1. Permisos y apertura
1. `browser_allow_sites` con `["https://www.bmi.com", "https://ols.bmi.com", "https://applications.bmi.com"]`.
2. `browser_open` en `https://www.bmi.com/login`.

### 2. Sesión (sin tocar contraseñas)
1. `browser_read`. Si hay login/password o la pantalla "Affiliate Login / Licensing Login": **detente**.
   Dile: "Entra tú a BMI con tu login de **afiliado** (no el de licencias); cuando estés dentro, dime 'listo' y sigo."
   No escribas credenciales.
2. Al confirmar, `browser_read` y comprueba que ves el inicio de **Online Services** (cabecera "BMI Home" ✓ y menú lateral).

### 3. Llegar a Add New Work
1. En el menú lateral (hamburguesa ☰ en móvil ✓) busca **Register a New Work** (un tutorial lo llama "register new works").
2. Se abre **In-Process Works** ✓ con el nombre del afiliado, el botón verde **Add New Work** ✓, el botón
   **Submit All Selected Works** ✓, las pestañas **All Works** / **Ready to Submit** ✓ y la tabla `TITLE · STATUS · ACTION` ✓.
   **Busca la obra en esa tabla** (hay buscador **Search**) antes de crear otra: así evitas duplicados.
3. `browser_click` en **Add New Work**.

### 4. Paso 1 — WORK INFO
1. **"Search and select the account you'd like to add this work to"** ✓ (select, aparece si la cuenta tiene más de una
   entidad, p. ej. el escritor y su editorial): elige la del usuario. Si solo hay una, la página dice "The new musical
   work will be created using the following account" ✓ con el nombre y el número de cuenta.
2. **"Select the type of work you are registering"** ✓: `Classical` / `All Other Genres` ✓ (con un "?" de ayuda).
   Para pop, rock, urbano, etc.: **All Other Genres**. Classical es solo obra de concierto de cámara u orquesta. **Next.**
3. Se abre el modal **Add Basic Work Info** ✓:
   - **Work Title** (obligatorio ✓).
   - **Duration (Optional)** ✓: dos selects, minutos y segundos.
   - **Work Content** (obligatorio ✓): `Music and Lyrics` / `Music Only` ✓ (empieza en `Please select`). *Music and Lyrics* si el usuario aporta letra y música; *Music Only* si solo la música.
   - **Language** (obligatorio ✓): select; por defecto salió `English` ✓.
   - **Alternate Title** + **Language** y el botón **Add Alternate Title** ✓: opcional (remixes, título con el que ya salió).
   - **Next** del modal.

### 5. Paso 2 — OTHER WORKS
Dos preguntas Yes/No ✓:
- *"If your work is a public domain arrangement or foreign lyric version (translation) please select 'Yes' below.
  If your work is a new original work please select 'No'."* → **No** para una obra original.
- *"Does this work contain samples or medleys?"* → **No**, salvo que haya una muestra que haya que **licenciar con un tercero**
  (un tutorial aclara que soltar un sonido de un pack de samples en el DAW no cuenta). Con **Yes**, la página
  abre campos extra (no vistos: **Pendiente de validar**). **Next.**

### 6. Paso 3 — PUBLISHERS & WRITERS
1. **"Are there any publishers on this work?"** ✓ `Yes` / `No`. Ayuda en rojo ✓: *"For works without a publishing company, please select no."*
   - **No** → no hay editorial. Los escritores reparten **200%** (ver cuadro abajo).
   - **Yes** → aparece la tabla **Publishers** y el botón **Add Publisher** ✓.
   **Next.**
2. **Editorial (solo si Yes)** — modal **Add Publisher** ✓: `Pick a previous publisher` (select de las ya usadas) **o**
   `Enter a new publisher name`; **AFFILIATION** (obligatorio ✓), **IP NAME #**, **OWNERSHIP %** (obligatorio ✓),
   **COLLECTION %** (obligatorio ✓). Ayuda en rojo ✓: normalmente *ownership* y *collection* son iguales.
   Botones **Save & Add Another Original Publisher** / **Next** ✓. La página dice además que **no** pongas a una persona
   (ni al propio autor) como editorial si no tiene editorial real.
3. **Escritores** — botón **Add Writer** ✓ → modal **Add Writer** ✓:
   - **Pick a writer** (select con los escritores ya conocidos de la cuenta, p. ej. el propio afiliado, con su IPI: se llenan **IP NAME #** y **AFFILIATION** solos ✓) **o**
     **Enter a new writer name** con **LAST NAME** y **FIRST NAME** ✓ (para un coautor nuevo; si no está afiliado a ninguna sociedad, un tutorial dice que se escribe con su nombre y apellido legales y el IPI se deja vacío).
   - **ROLE** (obligatorio ✓): `Composer/Author` ✓ (hizo música y letra), `Composer` ✓ (solo música), `Author` ✓ (solo letra).
   - **AFFILIATION** (obligatorio ✓): sociedad del escritor (BMI, etc.). **IP NAME #** ✓ (IPI).
   - **WRITER SHARE** (obligatorio ✓): porcentaje.
   - Botones **Save & Add Another Writer** / **Next** ✓.
   Cada escritor y editorial queda en una tarjeta/tabla con **Edit** y **Delete** ✓ (columnas `WRITER NAME · AFFILIATION · ROLE · IP NAME # · WRITER SHARE · PUBLISHER LINK` ✓). Si hay editorial, cada escritor se enlaza a ella (**PUBLISHER LINK**); sin editorial dice `No Publisher` ✓.
4. Al final de la lista aparece **Total Writer Share** / **Writer Total** ✓ (y **Publisher Total** con editorial ✓). Revisa que sea el esperado (cuadro siguiente) antes de **Next**.

**Cómo cuadran los porcentajes (importante, el "suma 100" genérico no aplica tal cual):**

| Caso | Escritores (suma) | Editorial |
|---|---|---|
| Sin editorial | **200%** ✓ (ayuda de la página: *"For works without publishers, total writer share(s) must equal 200%"*) | — |
| Con editorial | **100%** (un tutorial: 35 + 15 + 50 = 100) | **Ownership 100%** y **Collection 100%** (un tutorial) |

Para una obra de **un solo autor sin editorial**, ese autor lleva **200**. Con **varios autores sin editorial**, el reparto entre ellos
suma 200 (por ejemplo 100 + 100): los tutoriales no lo muestran con varios, así que confirma con la pantalla. Si se pasa o no llega, la página marca error
(un tutorial lo vio con 300%). **No expliques esto como "suma 100" al usuario sin aclarar** que BMI cuenta
la parte de escritor y la de editor por separado. Si el usuario habla en 100%, traduce a la escala de BMI y enséñale la tabla.
Los porcentajes los acuerdan los autores: no los decides tú.

### 7. Paso 4 — ARTISTS & RECORDINGS
Primero, tres preguntas ✓/audio: *¿hay artistas?* Yes · *¿hay grabaciones?* Yes · *"Was this work created for film, TV,
theater or music library?"* → **No** salvo encargo explícito para ese uso (la pregunta es para qué se creó, no dónde podría usarse; con Yes pide datos extra, no vistos). **Next.**
La pantalla muestra tres bloques ✓: **Artists**, **Recordings** y **Recording Use**.
1. **Add Artist** ✓ → modal con **Last Name/Band Name** (obligatorio ✓) y **First Name** ✓; botones **Save & Add Another Artist** / **Next** ✓.
   Un tutorial recomienda poner el **nombre artístico** o de la banda ahí (sin separar nombre y apellido).
2. **Add Recording** ✓ → modal:
   - **TYPE/FORMAT** (obligatorio ✓): select con `Single` ✓ (los tutoriales hablan también de EP y LP/álbum).
   - **RECORDING TITLE** (obligatorio ✓): el mismo título de la obra.
   - **RELEASE DATE** ✓ (opcional según la captura: no lleva asterisco).
   - **Record Label** ✓: *"Was this recording released by a Record Label?"* `Yes` / `No`. Con **Yes** aparecen **RECORD LABEL** (obligatorio ✓) y **CATALOG #** ✓.
   - **Save & Add Another Recording** / **Next** ✓.
3. **Next** para ir al resumen.

### 8. Paso 5 — SUMMARY, declaración y envío
1. El resumen muestra ✓ los bloques **Work Info** (idioma, tipo de obra, contenido), **Publishers & Writers** y **Artists & Recordings**,
   cada uno con **Edit** ✓. Arriba, un aviso azul ✓: *"Sound Recordings: You do not need to provide any type of sound recording to register your work with BMI."*
   `browser_screenshot` + `browser_read` de todo el resumen.
2. **Additional Related Information (Optional)** ✓: un campo de comentarios; la página avisa que **usarlo retrasa el proceso** ✓.
   Déjalo vacío salvo que el usuario quiera añadir un UPC o ISRC (un tutorial lo hace).
3. **Revisión humana (obligatoria).** Muestra al usuario la tabla:
   ```
   Obra            Autor/Editorial     Rol            Share
   ...             ...                 ...            ...
   Total escritores                                    ___ (200 sin editorial / 100 con editorial)
   Total editorial                                     100 ownership / 100 collection (solo si hay)
   ```
   Un tutorial advierte que **corregir una obra ya enviada exige escribir a BMI y esperar su respuesta**: revisar bien ahora.
4. **Casilla requerida** ✓ (en rojo): *"By checking this box, I represent that, to the best of my knowledge and belief, the information that I
   am submitting is accurate, and that I have read and agreed to the Terms & Conditions."* **Declaración legal del usuario:** léesela y márcala solo con su "sí".
5. Botón **Submit** ✓ (queda apagado hasta marcar la casilla). Pregunta "¿La envío así?" y espera un sí. **Submit es el envío**: avisa
   "Voy a enviar la obra; te va a pedir Allow en la página." Sale una confirmación *"Are you ready to submit?"* → `Yes`. Si el usuario dice que no, no reintentes.
6. Aparece el cuadro ✓ **"Successfully Submitted"** con los botones **Print** · **Copy Work** · **Return to In Process Works** ✓.

### 9. Cierre
- Reporta: título, autores y porcentajes, y "enviada a BMI" (estado `Submitted` ✓ en el listado).
- Texto de la página ✓: la mayoría de los registros se procesan **en unos días**; algunos requieren revisión y **pueden tardar hasta 4 semanas**;
  llega un **correo** cuando la obra se aprueba o se rechaza. Recuérdale revisar el correo.
- **Print** del cuadro final sirve de comprobante. Los tutoriales no muestran un folio: **no inventes un número de registro**;
  anota la fecha y el título.
- **Copy Work** ✓ (útil para un EP o álbum): crea otra obra con casi los mismos datos (editorial, artistas, grabación). Revisa y
  cambia título, duración, autores y porcentajes de cada canción.

## Después del envío (opcional, a petición del usuario)

- **Guardar sin enviar:** **Save and Exit** ✓ deja la obra en el listado con estado **Ready to Submit** ✓. Se envía luego marcando su casilla
  y pulsando **Submit All Selected Works** ✓ (el botón se activa al seleccionar).
- **Borrar un borrador:** menú **Action** de la fila ✓ → eliminar (un tutorial lo hace con una obra no enviada).
- **Editar tras enviar:** un tutorial dice que hay que escribir a BMI; **Pendiente de validar** si hay otra vía.
- **Regalías:** el inicio de Online Services ✓ muestra las próximas fechas de pago trimestral y accesos a *Royalty Dashboard* y
  estados de cuenta (menú *Royalty Distribution*, un tutorial). **BMI Live** es otro apartado para declarar actuaciones en vivo (un tutorial); no es parte de esta skill.

## Troubleshooting
- **No eres afiliado / no entras a Online Services:** detente; explica la afiliación (trámite del usuario) y que el login de **licencias** no sirve.
- **No aparece "Search and select the account…":** la cuenta tiene una sola entidad; sigue.
- **Los porcentajes no cuadran (error en rojo):** revisa la tabla del paso 6 (200 sin editorial; 100/100 con editorial). Edita con **Edit**, no con *Back*.
- **No aparece el escritor en "Pick a writer":** usa **Enter a new writer name** con apellido y nombre legales.
- **Título con signos raros:** un tutorial dice que a veces dan problemas los signos de exclamación y los emojis; BMI lo pasa a mayúsculas solo.
- **Obra duplicada:** busca en el listado antes de crear; con **Copy Work** cambia el título.
- **Un modal tapa el formulario / "?" de ayuda:** ciérralo con la ✕ y repite `browser_read`.
- **Sesión expirada:** vuelve al paso 2.
- **Error de validación:** lee el campo exacto (los obligatorios llevan `*` ✓) y corrige solo eso.

## Éxito
Aparece **"Successfully Submitted"** ✓, la obra figura como `Submitted` en **In-Process Works** y los porcentajes coinciden con los acordados.

## Pendiente de validar con una cuenta real
Esto salió solo de tutoriales. Cuando alguien con cuenta lo corra con Chatmu Browser, confirma o corrige:
- **ISWC:** ningún tutorial muestra un campo ISWC. ¿Existe, lo asigna BMI y cuándo se ve?
- La **URL de login** y la ruta exacta del menú (*Register a New Work*), y el selector de idioma.
- El reparto con **varios autores y sin editorial** (¿suma 200 entre todos?) y con **varias editoriales**.
- Los campos extra cuando **samples/medleys**, **dominio público/traducción** o **cine/TV/librería musical** se contestan `Yes`.
- Los valores del select **AFFILIATION** (otras sociedades) y los de **TYPE/FORMAT** (EP, LP).
- Cómo se **edita o retira** una obra ya enviada y el plazo real de aceptación.
- Si existe un **folio/número de registro** visible tras el envío.
