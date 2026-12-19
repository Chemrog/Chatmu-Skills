---
name: chatmu-pro-ascap
description: >
  Registra obras musicales (composición y letra) en ASCAP, la sociedad de
  derechos de autor de Estados Unidos, usando el navegador del propio artista.
  Úsala SIEMPRE que el usuario pida "registrar mi canción en ASCAP",
  "dar de alta mi obra", "cobrar regalías de autor en Estados Unidos",
  "registrar mi composición", o cuando un artista de Estados Unidos necesite
  que sus obras queden declaradas para performance, aunque no diga "skill".
compatibility: claude.ai
category: ops
subcategory: publishing
shortDesc: >-
  Da de alta obras y splits en ASCAP (Estados Unidos) con el navegador.
tags: [pro, performance, royalties, register-work, copyright, regalias, registro-de-obra, derechos-de-autor, ascap, us]
version: "1.1"
---

# ASCAP — Registro de obras (Estados Unidos)

**País:** Estados Unidos · **Región:** NORTH_AMERICA

- Web: https://www.ascap.com
- Portal: https://www.ascap.com/member-access
- Ruta (vista en captura ✓): menú lateral **Works → Register a Work**
- Auth detectado: form
- URL final de login: https://www.ascap.com

## Qué es y qué no

ASCAP recauda **derechos de performance/composición** (no distribuye audio ni
registra el master). El registro de obra sirve para que las regalías de autor
lleguen a las personas correctas. Registrar la obra como evidencia legal es otro
trámite (oficina nacional de derechos de autor), no esto.

Dos cosas que ayudan a explicarle al usuario (un tutorial, audio): ASCAP no cobra
por afiliarse como escritor; el pago por performance sale según el calendario de
la sociedad, normalmente con un desfase de alrededor de 90 días entre el uso y el cobro.
Además, estas sociedades se hablan entre sí por acuerdos recíprocos, así que
para performance en otros países normalmente no hace falta otra sociedad (un tutorial).

## Estado del flujo (léelo antes de actuar)

La sección **Flujo** sale de **3 tutoriales de 2026 de canales distintos**. **Está de
tutorial, sin probar con una cuenta propia.** Si la pantalla real no coincide,
**manda la pantalla** (`browser_screenshot` + `browser_read`) y sigue lo que ves, no esta página.

Fuentes:
1. The Music Business Made Easy, *1 How to Register Your Works with ASCAP*, 2026-04-24 — https://www.youtube.com/watch?v=oB7LR7z-eKw
   (única fuente del formulario de alta de obra, visto en capturas; otro video de 2026-11-17, Colossal Music Group, https://www.youtube.com/watch?v=TxfCVkF6woY, repite el mismo guion palabra por palabra, así que **no cuenta como fuente independiente**).
2. Cam1lo Colombia, *Cómo un artista independiente debe registrarse en ASCAP (paso a paso en 2026)*, 2026-10-05 — https://www.youtube.com/watch?v=E1W4IutuPCw
   (afiliación y tipos de miembro, en español, con capturas).
3. Music Money Makeover Show, *Your Top ASCAP vs BMI questions from 2026…*, 2026-11-14 — https://www.youtube.com/watch?v=plbcW3daIFg
   (preguntas y reglas; solo audio, sin capturas de pantalla de formularios).

**✓** = la etiqueta se vio en una captura del video. Sin ✓ = solo se dijo en el audio: confírmala en pantalla.
Lo que solo apoya un tutorial va marcado "(un tutorial)".
Las etiquetas del formulario están en **inglés**. La parte de afiliación se mostró en español
(en esa página se puede elegir inglés o español); si la cuenta sale en otro idioma, cambia el idioma de la página o busca por significado.

## Buscador público de ASCAP (probado con Chrome, 5 dic 2026, sin cuenta)

URL: https://www.ascap.com/repertory ("ASCAP Repertory Search" / ACE Repertory). Antes de ver resultados hay **tres puertas**, todas aceptadas por el usuario en chat ese día (si piden aceptar otra vez, confirma con el usuario): (1) ventana "Policy Updates" → **Agree and Proceed**; (2) al buscar, "To view your search results, please review the ASCAP Repertory Search Terms and Conditions" → **I Agree**; (3) un mini tour "Using ASCAP Repertory Search" → **Skip**. (La URL llegó a redirigir a maintenance.ascap.com en un intento previo.)
- Búsqueda ✓: selector (Title, …) + caja, segunda fila "Performer", botón **SEARCH**. El resultado vive en la URL `#/ace/search/title/<título>?searchFilter=SVW&page=1`.
- Tres pestañas de alcance ✓: **Songview** (ASCAP, BMI, GMR y SESAC), **ACE** (repertorio ASCAP), **ASCAP 100** (obras 100% licenciadas por ASCAP). Opción "Include alternate titles".
- Prueba "Get Lucky": "1 - 100 of 160 Results". Cada fila: título, **Writers**, **Performers** (a veces "No Performers Found"), marca Songview si las sociedades coinciden, y botones SHARE, PRINT, EXPAND. Hay muchas obras con el mismo título: distingue por escritores.
- Songview con check = ASCAP, BMI y/o GMR y SESAC coinciden en escritores, editoras y shares con la información disponible.
- Pendiente de validar: el detalle expandido (shares e IPI) y "Download ASCAP Repertory".

## Regla de oro

Trabajas **en la sesión del propio artista**, con su permiso, **una obra a la vez**.
Nunca tipeas contraseñas ni datos de tarjeta. Nunca haces acciones masivas.
Cada clic que envíe, guarde, publique o pague **espera el Allow del usuario** en
la página (salvo que haya activado "Let the agent decide"). Si el usuario no está
presente para dar Allow, detente y pídeselo.

Además, en ASCAP:
- **Las casillas de autorización y el texto de confirmación de "Submit" son declaraciones del usuario.**
  Léeselas y márcalas solo con su "sí" explícito (ver paso 4).
- **Las preguntas de muestras (samples) y de elementos de dominio público se responden con la verdad.** Si dudas, pregunta.
- **Nunca inicies la afiliación por el usuario** (cuenta, identidad, formulario fiscal, tarjeta): es trámite suyo (ver Pre-flight).

## Pre-flight (antes de abrir el navegador)

1. `browser_status`. Si no está conectado: dile "Conecta Chatmu Browser en Chrome
   (icono → Connect this browser)" y espera.
2. Confirma que el artista **ya es miembro de ASCAP** y con qué papel (esto decide **quién puede registrar**):
   - **Compositor/Autor (writer)** o **Autor y Editor** (miembro escritor): registra sus propias obras. (Los tipos de miembro "Autor y Editor", "Compositor/Autor" y "Editor" se vieron en la página de afiliación ✓.)
   - **Editor (publisher)**: una editorial registra obras con sus escritores. Si el usuario tiene un **administrador de publishing**, el tutorial dice que el administrador es quien registra por él.
   - Un tercero (equipo, manager) solo registra si el escritor o la editorial le dio autorización: el formulario tiene casillas para eso (paso 4).
   - Un escritor solo puede pertenecer a **una** sociedad de derechos de autor de EE. UU. a la vez ✓ (aviso en la página de afiliación). Si ya está en BMI, no puede registrar en ASCAP.
   - **Si no es miembro, este flujo no aplica.** La afiliación es trámite del usuario, no tuyo. De los tutoriales: la página de afiliación pide datos personales, verificación de identidad desde el teléfono ✓, un formulario fiscal (W-8BEN si no reside en EE. UU.; W-9 si reside; ambos solo se mencionan en audio), usuario y contraseña, y una tarjeta que ASCAP usa solo para confirmar identidad (un tutorial; no la escribas tú). Nunca lo hagas por él.
3. Reúne del usuario:
   - **Título de la obra** y **títulos alternos** (por ejemplo "featuring …").
   - **Autores/escritores**: nombre legal tal como figura en ASCAP, **IPI** (el buscador acepta IPI o nombre ✓), rol y porcentaje.
   - **Editor (publisher)** de cada escritor: nombre o IPI, territorio y porcentaje; o confirmación de que ese escritor no tiene editor.
   - **Regla de porcentajes de ASCAP (✓ en pantalla + audio de otro tutorial):** la página dice que la parte de **escritores debe sumar 50%** y la de **editoriales también 50%**, es decir, **100% entre ambas**. Si el split del usuario está en base 100, a los escritores les toca la mitad. Ejemplo: un solo escritor y su editorial → 50 y 50. (BMI usa otra escala; no la mezcles.)
   - **ISWC** si ya existe. No hay campo de ISWC visto en el formulario: no lo inventes ni lo pidas al usuario como obligatorio; el tutorial no dice quién lo asigna.
   - Datos de la grabación si existe: artista, título de la grabación, **ISRC**, fecha de lanzamiento.
   - Duración (formato horas:minutos:segundos).
   - Si la obra lleva **samples** o **elementos de dominio público**, y si fue creada con ayuda de IA (ver advertencias).
4. Verifica que **la parte de escritores sume 50% y la de editoriales 50%**. Si no, detente y corrígelo con el usuario.

## Flujo

El formulario se llama **Online Work Registration** ✓ y es una sola página larga con secciones que se despliegan.

### 1. Permisos y apertura
1. `browser_allow_sites` con `["https://www.ascap.com", "https://www.ascap.com/member-access"]`.
2. `browser_open` en `https://www.ascap.com/member-access`.

### 2. Sesión (sin tocar contraseñas)
1. `browser_read`. Si ves login o contraseña: **DETENTE**.
   Dile: "Inicia sesión tú en ASCAP; cuando estés dentro, dime 'listo' y sigo." No escribas credenciales.
2. Cuando diga "listo", `browser_read` y confirma que ves el menú lateral de socios (Dashboard, Messages, Earnings, Works, Profile, Benefits ✓).

### 3. Llegar al alta de obra
1. En el menú lateral, abre **Works** y haz clic en **Register a Work** ✓. En el mismo menú ✓: `Cue Sheets`, `Saved/Drafted Works`, `Agreements`.
2. `browser_screenshot` al entrar: ahí se ven los botones y banners que el HTML no etiqueta.

### 4. Llenar la obra
Usa `browser_read` antes de cada campo; los refs cambian.

**Work Title ✓**
- **Work Title\*** ✓ (obligatorio) y botón **Alternative Title** ✓ para cada título alterno.

**Writers & Publishers ✓**
Arriba se ven los contadores **Writer Share** y **Publisher Share**, cada uno "must total 50%" ✓. Izquierda escritor, derecha editor:
- **Search by Writer IPI or Name\*** ✓: busca el nombre o IPI y **haz clic en el resultado** para poblar el campo (si no, no queda seleccionado).
- Casilla "Check this box if this writer has authorized you to submit this registration information for them." ✓ — **declaración del usuario**: no la marques tú; léela y márcala solo con su "sí". Mismo criterio para la casilla equivalente del editor ✓.
- **Role\*** ✓ (select): el tutorial elige `Composer/Author` ✓ cuando la misma persona hace música y letra. Las demás opciones del select: pendiente de ver.
- **Share %\*** ✓ del escritor (por ejemplo 50.00 si es el único escritor).
- Para más escritores: botón **+Add Writer** ✓.
- Lado editor: **Search by Publisher IPI or Name\*** ✓, **Territory\*** ✓ (por defecto `WORLD` ✓) y **Share %\*** ✓.
- Casilla **"This writer has no Publisher on this work"** ✓: úsala si ese escritor no tiene editor.
- Enlaces **Add Admin/Subpublisher** ✓ y **Add Publisher** ✓. Con administrador, el tutorial dice que él registra por la editorial y que, si no hay administrador, no hay que llenar ese campo (un tutorial).
- Si el escritor es miembro de BMI y quiere usar su IPI de escritor como el de la editorial: no se puede, son identificadores distintos (un tutorial).

**Preguntas desplegables (todas ✓, cada una dice "If not, skip.")**
- **Has this work been recorded?** → **Recording Artist\*** ✓, **Sound Recording Title** ✓, **ISRC** ✓, **Release Date MM/DD/YYYY** ✓, y **Additional Recording** ✓ para más grabaciones. El nombre del artista que graba es donde aparece su seudónimo en la base pública (un tutorial): ya no se crea una cuenta aparte de alias.
- **Has this work been performed?** → el tutorial escribe el artista que la interpreta (un tutorial; campo exacto sin ver).
- **Is this work intended for a commercial, film, or other Product?** → saltar si no fue escrita para eso; marcarla no impide licenciarla después (un tutorial).
- **Is this a concert work?** → saltar si no.
- **Does this work include a sample?** → ver advertencia.
- **Does this work use public domain elements?** → responder con la verdad.
- **Do you know the performance time of this work?** → campo **HH:MM:SS** ✓.

Si hay duda con un campo, no lo adivines: pregunta al usuario.

**Advertencias de ASCAP (un tutorial, audio):**
- Una obra con **samples** dispara avisos a los dueños del sample; declarar un sample sin licencia puede congelar o cerrar la cuenta. Si el usuario no tiene el sample **autorizado**, **no registres la obra** y explícale el riesgo. No ocultes un sample marcando "No".
- Música **100% generada por IA** puede congelar regalías y obligar a devolverlas; con participación humana real no hay problema. Registra solo lo que el usuario confirma que es suyo.

**Guardar y duplicar:** el formulario permite guardar un borrador para completarlo después (un tutorial); el menú tiene **Saved/Drafted Works** ✓. Antes de crear, busca si la obra ya existe para no duplicarla (las pantallas de detalle muestran **Duplicate this Work >** ✓).

### 5. Validación de porcentajes
Antes de enviar, muestra al usuario:
```
Parte        Nombre          Rol              Share
Escritor     ...             Composer/Author  ...
Editor       ...             Publisher        ...
Escritores: 50% · Editores: 50% · Total: 100%
```
Si **Writer Share** o **Publisher Share** no marcan 50% cada uno, no envíes.

### 6. Revisión humana (obligatoria) y envío
1. Al final de la página hay un texto que empieza **'By Clicking "Submit", I confirm that the work registration information above is accurate…'** ✓ (continúa abajo; léelo completo). Es una **declaración legal del usuario**.
2. Resume al usuario en 5 líneas: título, escritores y shares, editor, grabación (si hay), advertencias de samples/IA.
3. Pregunta: "¿Lo envío así?" y espera un sí explícito.
4. **`Submit` es el envío.** Avisa: "Voy a enviar la obra; te va a pedir Allow en la página." Si dice que no, no reintentes.
5. `browser_wait` hasta ver la confirmación de que la obra se registró (un tutorial).

### 7. Cierre
- Entra a **Works** y abre la obra: la ficha muestra **Work Title**, **Work ID** y **Status** (en el video, `Accepted`) ✓, con secciones `Share List`, `Details`, `Performers & Other Info`, `Instrumentation` y `Cue Sheets` ✓. Reporta **Work ID**, estado y fecha.
- Para corregir un error: **Works** → clic en el título → botón **Edit** (arriba a la derecha ✓) → corregir → **Submit** (un tutorial).
- Dile al usuario que la sociedad ingiere la obra y paga cuando haya usos de performance (radio, internet, tiendas, DSPs) según su calendario (un tutorial).
- No hay un paso de "después" que debas ejecutar solo: no pidas ni cambies datos de pago, formularios fiscales ni perfil.

## Cobros opcionales

| Opción | Qué es |
|---|---|
| Afiliación como Editor (publisher) | Tiene cuota de afiliación según la página de ASCAP ✓; ser escritor no se cobra en los tutoriales. No la inicies nunca: es trámite y pago del usuario. |
| Donación a ASCAP | La afiliación pregunta si quieres donar (un tutorial). Responde siempre "No" salvo que el usuario lo pida con monto. |

Registrar una obra **no tiene cobros** en los tutoriales. Si aparece algún pago, **detente** y pregunta al usuario. Los precios cambian: no cites cifras.

## Troubleshooting
- **No es miembro / ya es de otra sociedad (BMI, etc.):** detente y explícalo; no se puede estar en dos a la vez.
- **El buscador de escritor no lo encuentra:** prueba con IPI y con el nombre exacto de ASCAP; si sigue sin salir, pregunta al usuario por su perfil.
- **Shares no suman 50 + 50:** corrige antes de enviar.
- **Un banner tapa el formulario:** ciérralo primero; la extensión rechaza clics sobre elementos tapados.
- **La página cambió:** `browser_read` + `browser_screenshot`; no uses refs viejos.
- **Sesión expirada:** vuelve al paso 2.
- **Error de validación:** lee el mensaje exacto y corrige solo ese campo.
- **Pago/checkout:** si aparece, detente; nunca escribas tarjetas.

## Éxito
La obra aparece en **Works** con **Work ID** y estado, y los shares de escritor y editor son los acordados.

## Pendiente de validar con una cuenta real
Esto salió casi todo de **un** tutorial (el formulario) más capturas parciales. Cuando alguien con cuenta lo corra con Chatmu Browser, confirma o corrige:
las opciones del select **Role**, si existe un campo de ISWC, el campo de "performed", el texto completo de la casilla de confirmación de Submit,
qué pantalla sale tras enviar (el tutorial no la muestra), los estados posibles de la obra (solo se vio `Accepted`), el botón de guardar borrador,
quién puede registrar en nombre de otro (autorización) y cómo se ve el flujo de un editor o administrador.
