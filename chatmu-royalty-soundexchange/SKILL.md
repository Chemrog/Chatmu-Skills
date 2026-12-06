---
name: chatmu-royalty-soundexchange
description: >
  Registra, reclama y reconcilia regalías en SoundExchange (Neighboring rights) usando el
  navegador del artista. Úsala SIEMPRE que el usuario pida "cobrar regalías",
  "reclamar mis canciones en SoundExchange", "revisar si me deben", "registrar mi
  catálogo en SoundExchange", "SoundExchange", "neighboring rights", o cuando
  haya que cruzar el catálogo de Chatmu con lo que la entidad tiene registrado,
  aunque no diga "skill".
compatibility: claude.ai
category: ops
subcategory: royalties
shortDesc: >-
  Registra y reclama regalías en SoundExchange (Neighboring rights).
tags: [royalties, recaudacion, cobrar-regalias, neighboring, soundexchange, us]
version: "1.1"
---

# SoundExchange — Neighboring rights

- Web: https://www.soundexchange.com
- Portal: https://register.soundexchange.com (la URL exacta del alta y del catálogo **no se vio en ninguna captura**: Pendiente de validar)
- Cubre: regalías de performance digital no interactivo (Pandora, SiriusXM, iHeart, radio digital o por cable) para artistas y dueños de masters. **No** cubre Spotify ni Apple Music (interactivos): esos los cobra el distribuidor.
- Herramientas: alta de cuenta (Performer / Sound Recording Copyright Owner / Both), **Submit Recordings** (alta de grabaciones por ISRC), reclamo de porcentajes, Bulk Import, mandato internacional.
- Quién se registra: el **dueño del master** (sello o artista independiente) y el **artista intérprete** (featured artist) cobran por separado; un artista independiente suele ser **ambos** y se da de alta como "Both". SoundExchange cubre **grabaciones (ISRC)**, no composiciones (eso es de la PRO y la MLC).
- Identificadores: **ISRC** (obligatorio, lo da el distribuidor), **UPC/EAN** (obligatorio en el release, lo da el distribuidor), **ISWC** (opcional en el formulario; lo da la PRO).
- Perfil de flujo: ver Estado del flujo (sin API; formulario web con sesión del artista).

## Estado del flujo (léelo antes de actuar)

La sección **Flujo** sale de **3 tutoriales de 2026 de canales distintos**: uno de alta de grabaciones
(visto por audio y capturas), uno de alta de cuenta (audio y capturas) y uno conceptual (solo audio, sin
pantallas de la interfaz). **Es de tutorial, sin probar con una cuenta propia.** Si la pantalla real no coincide,
**manda la pantalla** (`browser_screenshot` + `browser_read`) y sigue lo que ves, no esta página.

Fuentes:
1. WesTheTech Productions, *How to register a song with SoundExchange*, 2026-04-30 — https://www.youtube.com/watch?v=QiVV0sjL4_g
2. Insider Music, *SoundExchange Explained: Pandora & SiriusXM Royalties*, 2026-07-28 — https://www.youtube.com/watch?v=cS0TPV1bwbU (conceptual; sin interfaz)
3. Alexiomar Rodríguez, *¿Cómo Registrarme en Soundexchange?*, 2026-11-06 — https://www.youtube.com/watch?v=2S4TKzq4H24 (alta de cuenta; las capturas muestran pie de página © 2021, así que la interfaz puede ser anterior al video)

**✓** = la etiqueta se vio en una captura del video. Sin ✓ = solo se dijo en el audio: confírmala en pantalla.
Las etiquetas están en **inglés**; el alta ofrece el botón **en Español** ✓ en la página de inicio. Si la
cuenta sale en español, busca por significado o cambia el idioma.

## Buscador público de ISRC (probado con Chrome, 5 dic 2026, sin cuenta)

URL: https://isrc.soundexchange.com/ ("global sound recording database"). No pide login. Pestañas ✓ **Search**, **Advanced**, **Look up by code**. Search tiene tres campos ✓ **Artist Name**, **Title**, **Release Name** y botón **SEARCH**; Enter también busca. Hay un aviso de cookies (cerrarlo con la X).
- Resultado: "N recording results", tabla con **Artist, Title, Version, Year, Duration, ISRC**, paginación, "Show releases", "Recordings per page" y "Add all to export".
- Prueba: "Daft Punk" + "Get Lucky" devolvió 508 resultados: originales, remixes, tributos, karaoke y covers, **cada uno con su propio ISRC**. Conclusión: un título no basta; compara artista, versión, año **y duración** antes de dar un ISRC por bueno.
- Uso para Chatmu: (1) confirmar que el ISRC del catálogo existe y apunta a la grabación correcta; (2) detectar duplicados o ISRC asignados a otra versión; (3) comprobar el ISRC antes de enviarlo a una distribuidora o a The MLC.
- No probado: pestaña Advanced, Look up by code, exportación.

## Regla de oro

Trabajas **en la sesión del propio artista**, con su permiso, **una grabación a la vez**. Nunca tipos
contraseñas, datos bancarios, identificaciones ni datos fiscales. Cada clic que envíe o guarde **espera el Allow
del usuario**. No hagas altas ni reclamos masivos sin confirmación: primero muestra el diagnóstico y luego actúa.

Además, en SoundExchange:
- **Datos personales, ID oficial, W-9/W-8BEN y datos de banco los captura el usuario**, no tú.
- **Las declaraciones y firmas** (certificar 18 años, firmar la membresía, firmar el mandato internacional) son del
  usuario: léele el texto y avanza solo con su "sí" explícito.
- **Rights Begin y Rights End** (ver paso 5): no pongas fechas inventadas; pregunta al usuario.
- **No cambies un dato ya enviado sin avisar**: un tutorial dice que tras revisar el contacto "no hay vuelta atrás" (un tutorial).

## Pre-flight (antes de abrir el navegador)

1. `browser_status`. Si no está conectado: dile "Conecta Chatmu Browser en Chrome (icono → Connect this browser)" y espera.
2. Del catálogo de Chatmu y del usuario reúne, **por cada grabación**:
   - Artista (**escrito exactamente igual** que en la PRO y el distribuidor, según un tutorial), título y **versión** (en blanco si es la original; "Live", "Remix", "Radio Edit"… si no).
   - **ISRC** y **UPC/EAN**: los da el distribuidor al registrar el release; **sin ellos no se puede dar de alta** (un tutorial dice que solo se pueden tener tras distribuir).
   - Duración exacta (`hh:mm:ss`), género principal, **fecha de grabación** (la del inicio de las voces, según un tutorial), fecha de primer lanzamiento, país de masterización (donde se terminó), país de grabación.
   - Sello / label (texto) y número de catálogo (opcional), publisher y (P)Line (opcionales).
   - ISWC y compositor(es) (opcionales; los da la PRO, ver Troubleshooting).
   - Quién es el dueño del master y qué porcentaje reclama; si hay productor o featured artist con porcentaje propio.
   - Territorios de primer lanzamiento y de cobro (Estados Unidos ya viene incluido ✓).
3. Si el usuario **no tiene cuenta**, el alta va primero (paso A del Flujo); el catálogo después (paso B).
4. Diagnóstico con Chatmu antes del navegador: pregunta qué quiere (**dar de alta cuenta**, **registrar grabaciones**,
   **reclamar/ajustar porcentajes** o **revisar regalías**) y arma una tabla de trabajo:
```
Track | ISRC | UPC/EAN | Artista | Dueño del master | % reclamado | Estado en SoundExchange
```

### Perfil: autoservicio

El artista o el dueño del master se registra a sí mismo. **Login:** correo y contraseña; el usuario entra, el agente espera.
Registrar a **otra persona** ("Someone Else") exige un **SoundExchange Authorization form** firmado ✓ (el enlace se vio en la pantalla de alta):
no lo hagas por el usuario.

## Flujo

### 1. Permisos y apertura
1. `browser_allow_sites` con `["https://www.soundexchange.com", "https://register.soundexchange.com"]`.
2. `browser_open` en `https://register.soundexchange.com`.

### 2. Detectar sesión (sin tocar contraseñas)
1. `browser_read`. Si hay campo de contraseña o pantalla de login: **DETENTE**.
   Dile: "Inicia sesión tú en SoundExchange; cuando estés dentro, dime 'listo' y sigo." No escribas credenciales.
2. Al confirmar, `browser_read` y ubica el menú superior (My Catalog).

### A. Alta de cuenta (solo si el usuario aún no tiene)
Página de inicio ✓: **"Register Today to Get the Royalties You've Earned"** con **`Click Here To Start`** ✓, **`Update an Existing Account`** ✓,
**`Session Musician or Heir/Estate`** ✓ y **`en Español`** ✓. El alta es un asistente de **5 pasos** ✓ (barra lateral):

| Paso | Subpantallas (vistas) |
|---|---|
| Step 1 General Information ✓ | Registration Type, Contact Info, Review |
| Step 2 Registration ✓ | Birthdate/Gender, Government ID, Solo/Band Name, Rights Owner Info |
| Step 3 Payment Information ✓ | Payment Name, Tax Info, Payment Method |
| Step 4 Review & Submit ✓ | revisión final |
| Step 5 Membership ✓ | Membership, International Royalties |

1. **"Who are you registering?"** ✓ — `Yourself` ✓ (en tu propio nombre) o `Someone Else` ✓ (necesita formulario de autorización).
2. **"What are you registering as?"** ✓ — `Performer` ✓ / `Sound Recording Copyright Owner` ✓ / `Both` ✓.
   Un artista independiente que posee su master suele elegir **Both**; un artista firmado con sello suele ser solo Performer; un sello es solo Copyright Owner (un tutorial).
   **Pregunta al usuario cuál es su caso**; no lo supongas.
3. Casilla **"I hereby certify that I am at least 18 years of age"** ✓: es una declaración del usuario. Léesela y márcala solo con su "sí". Luego `Save & Continue` ✓.
4. **Contact Info**, pantalla de revisión (un tutorial advierte que al confirmar no hay vuelta atrás) y datos personales (fecha de nacimiento, género).
5. **Government ID** ✓: pide una identificación con foto (un tutorial: pasaporte, cédula o licencia). **La sube el usuario.**
6. **Solo/Band Name** ✓: nombre como solista y, si grabas en banda, el de la banda.
7. **Sound Recording Copyright Owner information** ✓ (si eligió Owner o Both): `A Company` ✓ / `An Individual` ✓ + nombre; **"Does this Sound Recording Copyright Owner own any record labels?"** ✓ con `Label Name`, `%` ("What percentage of royalties do you claim?" ✓), "Does this apply to all recordings released by this label?" `Yes`/`No` ✓ y `Add` ✓. Si no tiene sello ni lanzamientos, se deja en blanco y `Save & Continue` (un tutorial).
8. **Payment Information** ✓: Payment Name, Tax Info (un tutorial: W-9; el usuario la llena) y Payment Method (un tutorial: depósito directo con datos de banco). **Todo esto lo captura el usuario.** Si usa un correo distinto en pagos que en la cuenta, la página le pregunta el motivo (un tutorial).
9. **Review & Submit** ✓: el usuario verifica todo; `Submit` es el envío (un tutorial dice `submit`; etiqueta exacta pendiente). Un tutorial recomienda guardar capturas de lo enviado.
10. **Membership** ✓ — paso opcional: un tutorial dice que ofrece ser miembro de SoundExchange (con beneficios que se pueden leer antes de firmar). No lo firmes sin que el usuario lo pida.
11. **International Royalties** ✓: "Should SoundExchange collect international royalties?" ✓ con casillas `Performer` ✓ y `Rights Owner` ✓ y opciones `All Territories Worldwide` ✓ / `USA only` ✓ / `All With Exceptions` ✓; los botones **`Performer International Mandate`** ✓ y **`Rights Owner International Mandate`** ✓ llevan **firma electrónica** ✓. **Es un mandato legal del usuario**: explícale qué cubre cada opción y que firme él. Después `Save & Continue` ✓.

### B. Registrar grabaciones (**Submit Recordings**)
1. Con sesión iniciada: menú superior **My Catalog** → **Submit Recordings** → botón **Add Recordings** (un tutorial; los nombres se dijeron en audio, no se vieron en captura). La pantalla trae un aviso ✓ sobre **Bulk Import** (descargar su plantilla) y un enlace a "How to Submit Recordings As A Rights Owner" ✓.
2. El formulario se compone de **tres secciones** por grabación ("Recording Entry 1" ✓), cada una con una marca **VALID / INVALID** ✓ (verde/rojo) y chips arriba: **Recording ISRC**, **Recording Claim**, **Releases (n)** ✓. Hasta que las tres estén verdes no se puede enviar.
3. Botones de apoyo ✓: `Next Invalid Recording`, `Go To Summary`, `Mark as Template`, `Add Another Recording`, `Go to top and Review`.

**Sección 1 — "ISRC Recording Information"** ✓ (los campos con \* son obligatorios):
| Etiqueta ✓ | Qué poner |
|---|---|
| `Artist*` | Nombre del artista, idéntico al de la PRO y el distribuidor |
| `Song Title*` | Título (un tutorial mete "(feat. …)" dentro del título) |
| `ISRC*` | El del distribuidor |
| `Version` | En blanco si es la original; Live / Remix / Radio Edit si no (un tutorial) |
| `Duration` | **Horas, minutos, segundos** `hh:mm:ss`: 2 min 55 s = `00:02:55` ✓ (no son milisegundos) |
| `Genre` | Género principal |
| `Recording Date` | Fecha en que se empezó a grabar (un tutorial: la de las voces, no la del beat); formato `mm/dd/aaaa` ✓ |
| `Date of First Release` | Fecha real de lanzamiento |
| `Country of Mastering` | País donde terminó la masterización, no donde empezó |
| `Country of Recording` | País de grabación |
| `Publisher(s)` / `(P)Line` | Opcionales; varios publishers separados por coma ✓ |
| `ISWC` / `Composer(s)` | Opcionales; el ISWC lo da la PRO |
| `Countries of First Release` | "Select to add"; un tutorial puso Worldwide |
| `Copyright Owner Country of Nationality` | Nacionalidad del dueño del copyright |

**Sección 2 — "Recording Claim Information"** ✓:
| Etiqueta ✓ | Qué poner |
|---|---|
| `Basis of Claim*` | Lista desplegable: un tutorial elige "copyright owner" si lo es (**valores exactos pendientes de ver**) |
| `Percentage Claimed*` | Viene en `100` ✓: es el porcentaje del **copyright**, no el reparto entre colaboradores |
| `Rights Begin*` | Fecha **o** casilla `Inception` ✓. Un tutorial recomienda `Inception` (dueño desde la creación) para no meter una fecha equivocada |
| `Rights End*` | Fecha **o** casilla `Perpetuity` ✓. Para un independiente, `Perpetuity`; con fecha final se deja de reclamar. Solo pon fecha si el usuario lo indica (p. ej. contrato con sello) |
| `Territories of Collection Rights (US already included)` | "Select to add"; un tutorial añade Worldwide |

**Sección 3 — "Releases"** ✓ (al menos **un release por ISRC** ✓; botón `Add Release` ✓):
| Etiqueta ✓ | Qué poner |
|---|---|
| `Artist*` | Otra vez el artista |
| `Album Title*` | Título del álbum; **un single también lo exige** (un tutorial: nombre de la canción o "canción - Single") |
| `UPC/EAN*` | El del distribuidor |
| `Release Label*` | Sello o LLC |
| `Catalog #` | Opcional |
| `Release Date` | Fecha de lanzamiento |
| `Version` | Otra vez la versión |
| `Country of Release` | Un tutorial elige `Worldwide` (si no aparece, la opción de EE. UU.) |
Botón `Add Another Release` ✓ para más releases (otros álbumes o compilaciones).

### C. Revisión humana (obligatoria) y envío
1. `Go to top and Review` ✓ lleva al **"Summary of Recordings to be Submitted (n recordings)"** ✓: tabla con Entry, Track Title, ISRC y marcas verdes **Recording ISRC / Recording Claim / Releases (n)** ✓; filtro `Show: Invalid / All` ✓; botones `Hide` y `Remove` por fila y `Add Recording`, `Remove All`, `Bulk Import`, `Submit Recordings` ✓.
2. **Confirma con el usuario**, en 5 líneas: artista, título, ISRC, UPC, porcentaje reclamado, Rights Begin/End y territorios.
3. **`Submit Recordings` es el envío.** Avisa antes: "Voy a enviar las grabaciones; te pedirá Allow en la página." Si dice que no, no reintentes.
4. Tras enviar, un tutorial dice que vuelve a la página inicial con un mensaje de que se recibió el envío (texto exacto pendiente).

### D. Reclamar y repartir porcentajes (después del alta)
Un tutorial dice que, **aunque la hayas registrado tú, la grabación hay que reclamarla** una vez que aparezca, y que ahí se indican los
**porcentajes de cada participante** (productor, featured artist) (un tutorial; no se vio la pantalla): **Pendiente de validar**.
El reparto legal que mencionan dos tutoriales: **50 % dueño del master, 45 % artista destacado (pagado directamente, sin pasar por el sello), 5 % músicos
y vocalistas no destacados (a través de un fondo; se mencionó SAG-AFTRA)**. Reportes y pagos: Pendiente de validar.

## Cobros opcionales
SoundExchange no mostró cargos en el alta ni en el alta de grabaciones en los tutoriales vistos. Sí hay un paso **opcional** de
**Membership** ✓ y un **mandato internacional** ✓ que son acuerdos legales: el agente **nunca** los marca ni firma solo; el usuario sí, con su "sí" explícito.
Los tutoriales también ofrecen auditorías de pago de terceros: **ignóralas**.

## Después del envío
- Registro de cuenta: el tutorial no dice plazos de aprobación; **Pendiente de validar**.
- Cobro: SoundExchange paga a **artistas y dueños del master** por separado; en otro tutorial se dice que el dinero sin dueño pasa por un periodo de espera (se citó de 1 a 3 años) y luego se liquida (un tutorial, sin confirmar). Reclamar a tiempo reduce el riesgo; **no prometas plazos**.
- Orden recomendado por dos tutoriales: distribuir (ISRC/UPC) → PRO (ISWC, opcional en el formulario) → SoundExchange.
- Reconciliación con Chatmu: si el usuario pide "revisar si me deben", compara la tabla de trabajo del pre-flight con **My Catalog**: marca **no registrado**, **sin ISRC/UPC**, **porcentaje mal** o **sin reclamar**; muestra el resumen antes de tocar nada.

## Troubleshooting
- **La página cambió:** `browser_read` y `browser_screenshot` otra vez; no uses refs viejos. Las capturas del tutorial de alta muestran pie © 2021.
- **No encuentras un botón:** `browser_screenshot`, `browser_scroll` y `browser_read`.
- **Sección en INVALID:** falta un campo obligatorio (\*) o es incorrecto; usa `Next Invalid Recording` ✓. Los opcionales no la invalidan.
- **Sin ISRC/UPC:** el distribuidor los da al registrar el release; no los inventes.
- **ISWC:** lo da la PRO. Un tutorial dice que va antes de SoundExchange, pero el campo **no es obligatorio** en el formulario visto: si no existe, déjalo vacío.
- **Sin cuenta:** el alta va primero (paso A); requiere identificación, datos fiscales y banco del usuario.
- **Sesión expirada:** vuelve al paso 2.
- **Etiquetas en otro idioma:** usa el botón `en Español` o busca por significado.
- **Shares en conflicto:** muestra el conflicto y pide decisión al usuario.
- **Pago/tax:** si pide W-9/W-8BEN o banco, pide al usuario que lo capture él; no inventes datos fiscales.

## Éxito
Cuenta registrada (Performer / Owner / Both) y cada grabación del catálogo con las tres marcas verdes
(**Recording ISRC / Recording Claim / Releases**), enviada y con estado claro (registrada, reclamada, pendiente).

## Pendiente de validar con una cuenta real
Esto salió solo de tutoriales. Cuando alguien con cuenta corra el flujo con Chatmu Browser, confirma o corrige:
la URL de entrada del alta y de My Catalog, los nombres exactos de **My Catalog → Submit Recordings → Add Recordings**,
las opciones del desplegable **Basis of Claim**, el mensaje de recibo al enviar, la pantalla de reclamo y el reparto entre participantes,
el plazo de aprobación y de primer pago, si hace falta ISWC en la práctica, y el Bulk Import (plantilla).
