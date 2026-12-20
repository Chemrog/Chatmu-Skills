---
name: chatmu-royalty-the-mlc
description: >
  Registra, reclama y reconcilia regalías en The MLC (Regalías mechanical) usando el
  navegador del artista. Úsala SIEMPRE que el usuario pida "cobrar regalías",
  "reclamar mis canciones en The MLC", "revisar si me deben", "registrar mi
  catálogo en The MLC", "MLC", "regalías mechanical", o cuando
  haya que cruzar el catálogo de Chatmu con lo que la entidad tiene registrado,
  aunque no diga "skill".
compatibility: claude.ai
category: ops
subcategory: royalties
shortDesc: >-
  Registra y reclama regalías en The MLC (Regalías mechanical).
tags: [royalties, recaudacion, cobrar-regalias, mechanical, the-mlc, us]
version: "1.1"
---

# The MLC — Regalías mechanical

- Web: https://www.themlc.com
- Portal: https://portal.themlc.com/login
- Cubre: Regalías mechanical digitales de EE.UU. para compositores y publishers auto-administrados.
- Herramientas (menú lateral ✓): Catalog Transfer Tool, Claiming Tool, Individual Registration Tool, Bulk Registration Tool, Registration Drafts, Registration History, Overclaims Tool, Matching Tool, Match History, y en Royalties: Summary, Statements, Annual Statements, Rate Sheets. En Member Settings: Banking Information, Member Information, User Permissions, Contact Information, Member Benefits.
- Perfil de flujo: registro de obras y regalías (no es una subida de release).

## Estado del flujo (léelo antes de actuar)

La sección **Flujo** sale de **3 tutoriales de 2026 de canales distintos**, vistos por audio y por
capturas de pantalla. **Está de tutorial, sin probar con una cuenta propia.** Si la pantalla real
no coincide, **manda la pantalla** (`browser_screenshot` + `browser_read`) y sigue lo que ves, no esta página.

Fuentes:
1. Zaycello, *How To Collect Your Music Royalties With The MLC (FULL GUIDE)*, 2026-06-10 — https://www.youtube.com/watch?v=uRgXDYL7bc4 (registro individual completo + Matching Tool; es la fuente principal).
2. The MLC (canal oficial), *How To Get Started with The MLC*, 2026-06-26 — https://www.youtube.com/watch?v=QMMwhhQLDDg (alta de usuario y elección de Hub). El canal tiene otro video corto de 2026-06 (`RbEnw__TTBw`) que no se vio: cuenta como la misma fuente.
3. The Music Business Made Easy, *How to Register Your Works with the MLC*, 2026-04-24 — https://www.youtube.com/watch?v=1NN9ZHqFG-M (3 min; solo narra el inicio, el resto es video sin audio; su interfaz se ve distinta, con la búsqueda más simple).

**✓** = la etiqueta se vio en una captura del video. Sin ✓ = solo se dijo en el audio: confírmala en pantalla.
Las etiquetas están en **inglés** (el portal salió así en los tres videos). The MLC cubre solo
**regalías mechanical digitales de EE.UU.**; SoundExchange (derechos conexos) es otra entidad y esta skill no la cubre.

## Búsqueda pública de The MLC (probada con Chrome, 5 dic 2026, sin cuenta)

URL: https://portal.themlc.com/search ("The MLC Public Work Search"; también enlazada como "Public Search" en themlc.com). No pide login. Aviso de cookies: elige "Use necessary cookies only".
- Pestañas ✓ **Work**, **Writer**, **Publisher**. En Work: selector "Work Title" + caja con sugerencias, interruptor **Exact Match**, **Add Criteria**, **Reset Search**, **Search**.
- La página advierte que la exactitud y completitud de los datos la determinan los miembros y que no es fuente autoritativa para grabaciones. Enlaza los Terms of Use de la base (no obligan a aceptar para buscar).
- Prueba: "Get Lucky" → "Showing 1 - 10 of 10,000 accessible results (Total 216,531)". Solo se pueden ver los **primeros 10,000**: afina con más criterios (escritor, editora) o Exact Match.
- Cada resultado trae: título, **Alternative Titles**, **MLC Song Code**, **ISWC**, **Total Known Shares**, y "Results Per Page".
- Para Chatmu: buscar la obra del cliente por título + escritor, confirmar MLC Song Code, ISWC y que los shares conocidos sumen lo esperado; si no suman, pasa a la skill de correcciones.
- No probado: detalle de una obra, pestañas Writer y Publisher, y todo lo que está tras "Log In".

## Regla de oro

Sesión del propio artista, sin contraseñas, sin pagos. Cada envío espera el
**Allow**. No hagas reclamos masivos sin confirmación: primero muestra el
diagnóstico y luego actúa.

Además, en The MLC:
- **Nunca captures datos fiscales ni bancarios** (W-9/W-8BEN, *Banking Information*): los escribe el usuario.
- **El alta, la contraseña y el código MFA los hace el usuario.** Tú esperas.
- **Los IPI, los porcentajes y los créditos de autoría son declaraciones del usuario**: no los inventes ni los "completes"; toma solo lo que el usuario o su catálogo confirmen.

## Quién se registra (léelo antes de proponer nada)

- **Member Hub**: para quien administra sus propias obras (autor-editor auto-administrado o empresa). Desde aquí se **registran obras** y se reclaman. En los videos se ve como "Member Hub" con el nombre de la empresa del miembro ✓.
- **Songwriter Hub**: según la página oficial ✓, es para quien tiene un publisher o administrador que cobra por él: permite **organizar y exportar el catálogo y enviar correcciones**, no registrar obras. Si el usuario ya tiene editorial o administrador, dile que el registro lo hace ese tercero.
- Tras el alta, el portal hace unas preguntas para personalizar la experiencia y según las respuestas ofrece crear un Member Hub o un Songwriter Hub (audio, un tutorial); en la pantalla de bienvenida ✓ las opciones son **"I am a Songwriter"** y **"I work for a Company"**. Si el usuario duda cuál le toca, que contacte al Support Team de The MLC.

## Pre-flight (antes de abrir el navegador)

1. `browser_status`. Si no está conectado: dile "Conecta Chatmu Browser en Chrome (icono → Connect this browser)" y espera.
2. Con el MCP de Chatmu, obtén el catálogo del artista y reúne, **por obra**:
   - Título de la obra, **ISWC** si existe (opcional en el formulario ✓, y **no se puede cambiar tras enviar**), idioma (opcional, tampoco cambia).
   - **Cada autor**: nombre, apellido, rol (p. ej. Composer, Author) y su **IPI**. Si no encuentras el IPI, los tutoriales lo buscan en Songview (ASCAP) o en el sistema de BMI y copian los datos de ahí, no de memoria.
   - **Publisher**: nombre, **IPI** del publisher y **collection share** (%). Si no hay publisher, un tutorial dice que se cobra por el writer (no confirmado: valida).
   - Reparto de autoría de la obra (split): tómalo de la hoja de splits o contrato; un tutorial da como ejemplo un 50/50 cuando el productor hizo el beat y el artista rapea encima, pero **manda el split firmado, no el ejemplo**.
   - **Grabación**: título, artista, **ISRC**, sello, duración, fecha de lanzamiento (todo opcional salvo título y artista ✓, pero con el ISRC la obra "engancha" mejor en la base).
3. Si falta algún IPI, ISRC o split, **detente y pregunta**; no registres con huecos inventados.

## Flujo

### 1. Diagnóstico con Chatmu (antes del navegador)
1. Pregunta qué quiere: **registrar**, **reclamar**, **revisar regalías** o **corregir shares**.
2. Arma una tabla de trabajo:
```
Obra/Track | ISRC | ISWC | Autores (nombre, rol, IPI) | Shares | Estado en The MLC
```

### 2. Navegador y sesión (sin tocar contraseñas)
1. `browser_allow_sites` con `["https://www.themlc.com", "https://portal.themlc.com/login"]`.
2. `browser_open` en `https://portal.themlc.com/login` y `browser_read`.
3. Si hay formulario de login o pide código: **DETENTE**. Dile: "Inicia sesión tú en The MLC (y teclea el código MFA); cuando estés dentro, dime 'listo' y sigo." El código MFA es de un solo uso y caduca a los 15 minutos ✓ (en el video oficial llega por mensaje de texto; en otro tutorial dice que llega por correo: es lo que muestre la pantalla).
4. Al confirmar, entra a la pantalla de bienvenida (**"Welcome to The MLC Portal"** ✓) y pulsa **View Member** ✓ para abrir el Member Hub. Con `browser_screenshot` confirma el menú lateral.

### 3. Alta de cuenta nueva (solo si el usuario aún no tiene)
De The MLC (2026-06-26): en themlc.com botón azul **Get Started** → baja y pulsa el botón azul **Sign Up Now** ✓ → pantalla **"Sign up for The MLC Portal"** ✓: datos personales (First Name, Last Name, Date Of Birth, dirección con Country) ✓, aceptar **Terms of Use** y **Privacy Policy**, casilla opcional de **Marketing Communications** (déjala desmarcada salvo petición) → **Sign Up**. La página avisa que verifica la identidad por *Know Your Customer* ✓. Después llega un correo con un enlace para crear la contraseña y se configura MFA (**"Confirm Phone MFA"** ✓). **Todo esto lo teclea el usuario**; tú no escribes sus datos personales ni sus códigos.

### 4. Buscar antes de registrar
Menú **Works Registration → Individual Registration Tool** ✓, pantalla **Register Work** ✓ con barra de pasos: **Search → Enter Work Details → Add Writers → Add Publishers & Shares → Add Recording → Review** ✓.
1. Paso **Search** ✓: la página dice que primero se busca en la base de The MLC para no duplicar. Campos: **Work Title** y **Writer Name** (cada uno con selector de criterio, interruptor **Exact Match** y **Add Criteria**) ✓; botones **Reset Search** y **Search**.
2. Un tutorial anota que, al buscar con datos de una obra pequeña, casi nunca aparece y entonces va directo a **Create New Work**; otro (el de 3 min) insiste en buscar siempre primero por nombre de la obra.
3. Si la obra **ya aparece**: ábrela y pulsa **Claim shares on this work** ✓ (texto de la página) en vez de crear otra. Antes confirma que el writer que aparece es realmente el usuario comparando el **IPI** (el tutorial de 3 min lo recomienda).
4. Si **no aparece**: botón **Create New Work** ✓.

### 5. Registrar la obra (paso a paso)
**Enter Work Details** ✓: **Work Title** (obligatorio ✓), **Language** (opcional; no se cambia tras enviar ✓), **ISWC** (opcional; no se cambia tras enviar ✓), **Duration** (opcional ✓), **Member Work Identifier** (opcional ✓), **Alternative Titles** (opcional ✓). Uno de los tutoriales deja duración y demás en blanco y los llena al final.

**Add Writers** ✓ (al menos un writer, se ve marcado como requerido ✓): en el panel **Add Writer** ✓ hay dos modos, **Search for a writer** y **Create a writer** ✓. Se puede buscar por nombre o por **IPI** (un tutorial usa el IPI) y, si no existe, crear uno. En **Create a writer**: **Writer First Name**, apellido, **Writer Role** (p. ej. Composer) ✓ e IPI. Texto de la página ✓: si se usa un solo nombre o seudónimo, va en el campo de apellido y el nombre se deja en blanco. Botones **Save & Add Another Writer** y **Continue** ✓. El tutorial agrega primero al compositor y luego al artista con rol **author**.

**Add Publishers & Shares** ✓: aparece la tabla **Publishers (1) REQUIRED** ✓ con las columnas **Publisher Name, Publisher IPI, Publisher Number, Collection Share, Add Administrator, Represented Writers, Remove** ✓, el botón **Add Publisher** y un contador **Total shares** ✓. Se busca el publisher en el sistema o se crea con su nombre e IPI. **Collection Share** es el porcentaje; **Link Writer** ✓ vincula al writer que representa ese publisher. Un tutorial deja sin completar al publisher del otro autor porque no sabe qué editorial usa, y cobra solo su parte. **Antes de continuar, confirma con el usuario que el reparto cuadra** (el contador **Total shares** debe reflejar el total esperado; la regla exacta de "sumar 100" **no se vio escrita**: valídala en pantalla).

**Add Recording** ✓ (la sección dice **Recordings (0) OPTIONAL** ✓): botón **Add Recording** → panel con **Recording Title** y **Recording Artist Name** (obligatorios ✓), **ISRC, Label, Duration, Release Date** (opcionales ✓); botones **Save & add another recording** y **Add Recording** ✓. Para encontrar el ISRC los tutoriales usan un buscador de ISRC o copian el enlace de la canción desde Spotify; tú toma el ISRC del catálogo de Chatmu, que es la fuente fiable.

**Review → next → Submit** (audio, un tutorial; el botón final exacto no se vio): revisa todo con el usuario y envía solo con su "sí" (ver paso 7).

### 6. Reclamar y vincular grabaciones (Matching Tool)
Menú **Matching → Matching Tool** ✓. Úsala **después de que el registro se complete**.
1. Busca por **Recording Title** y **Recording ISRC** ✓ (con **Exact Match** y **Add Criteria**; también se puede buscar por artista y título sin ISRC, un tutorial) y pulsa **Search** ✓.
2. La tabla muestra **ISRC, Recording Title, Recording Artist, Writer(s), Source, Estimated Value** y el recuento **"0 Selected"** ✓; cada fila indica un estado (en la captura, **Submitted**) y se despliega con **DSP, Product Title, Product Artist, Product Label, Audio, Details → View** ✓.
3. Marca la grabación y **vincúlala a la obra que ya registraste** (el tutorial dice "claim and link"); el nombre exacto del botón final no se vio: confírmalo en pantalla. **Si los datos no cuadran con la obra del usuario, no reclames.**
4. Para ver lo hecho: **Match History** ✓ y, en Registro, **Registration History** ✓ / **Registration Drafts** ✓.

### 7. Revisión humana (obligatoria) y envío
1. Antes de enviar, `browser_screenshot` + `browser_read` del paso **Review**.
2. Resume al usuario en 5 líneas: obra, ISWC, autores con IPI y rol, publisher y shares, grabación con ISRC.
3. Pregunta: "¿Lo envío así?" y espera un sí explícito. El envío es una declaración del usuario sobre su autoría.
4. `browser_wait` hasta la confirmación; captura folios/IDs y estado.

## Después del envío
- Según un tutorial, el registro aparece en **Registration History** como pendiente o en proceso, y a veces se completa rápido. **No se dio ningún plazo en los videos:** no prometas fechas.
- Reporta: qué se registró, qué se reclamó, qué falta y el estado en **Registration History**.
- Las regalías se consultan en **Royalties → Statements / Annual Statements** ✓; no se vieron pantallas de pagos en los videos.

## Troubleshooting
- **La página cambió:** vuelve a `browser_read` y `browser_screenshot`; no uses refs viejos.
- **Sin cuenta:** pasa al paso 3 y deja que el usuario haga el alta; además, valida si le corresponde Member Hub o Songwriter Hub.
- **Obra no aparece:** puede no estar registrada, o los datos de búsqueda no coinciden; usa **Create New Work**.
- **No encuentras el IPI:** consúltalo en el catálogo de Chatmu o en Songview (ASCAP) / el repertorio de BMI; no lo adivines.
- **Shares en conflicto o no cuadran:** muestra el conflicto y pide decisión al usuario.
- **Pide datos fiscales o bancarios (W-9/W-8BEN, Banking Information):** pide al usuario que los capture él; no inventes datos.
- **Sesión expirada o código MFA vencido:** vuelve al paso 2; los códigos caducan a los 15 minutos ✓.

## Éxito
Catálogo reconciliado: cada obra/track con estado claro (registrado, reclamado,
pendiente) y sin shares inválidos.

## Pendiente de validar con una cuenta real
Esto salió solo de tutoriales. Cuando alguien con cuenta corra el flujo con Chatmu Browser, confirma o corrige:
si **Total shares** exige llegar a 100 antes de continuar; el botón final de **Review** y el texto de confirmación;
el plazo real de procesamiento; el botón exacto de vincular en el **Matching Tool**; quién puede registrar
con Songwriter Hub vs. Member Hub; si el MFA llega por mensaje o por correo; el flujo de **Bulk Registration
Tool**, **CWR**, **Claiming Tool**, **Overclaims Tool** y **Catalog Transfer Tool** (solo nombres vistos en el menú, ningún
tutorial los recorrió).
