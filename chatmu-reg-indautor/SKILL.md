---
name: chatmu-reg-indautor
description: >
  Prepara el registro de una obra musical (con o sin letra) ante INDAUTOR en
  México: reúne los datos y documentos, arma la hoja de datos para el formato
  RPDA-01 y guía al artista por el canal vigente (correo o ventanilla). Úsala
  SIEMPRE que el usuario pida "registrar mi canción en México", "sacar el
  registro de autor", "proteger mi obra", "llenar el formato de INDAUTOR",
  "INDAUTOR", "copyright office", o cuando necesite evidencia legal de autoría,
  aunque no diga "skill".
compatibility: claude.ai
category: ops
subcategory: registries
shortDesc: >-
  Prepara el registro de obra musical ante INDAUTOR (México): datos, RPDA-01 y envío.
tags: [copyright, registration, evidence, registro-de-obra, proteger-obra, copyright-office, indautor, mx]
version: "1.1"
---

# INDAUTOR — Registro de obra musical (México)

**País:** México · **Trámite:** «Registro de obra», homoclave INDAUTOR-01-001 · **Formato:** RPDA-01

- Ficha oficial: https://www.gob.mx/public/tramites/detalleTramite.xhtml?homoclave=INDAUTOR-01-001
- Sitio: https://www.indautor.gob.mx
- Trámites y lista de precios del Registro Público: https://www.indautor.gob.mx/servicios/registro/registro.php
- Formatos (según la ficha, en `indautor.gob.mx/servicios/documentos_registro/`): `RPDA01.pdf` (solicitud de registro de obra), `RPDA01A1.pdf` (hoja adjunta: seudónimo / coautor / titular / editor / productor), `RPDA01A2.pdf` (hoja adjunta de obras, para varias obras o un álbum), `RPDA02.pdf` (derechos conexos: fonograma, videograma, edición de libro) y `RPDA02A1.pdf` (hoja adjunta de fonograma).

## Estado del flujo (léelo antes de actuar)

**Este trámite hoy NO es un formulario web que el agente llene.** Con lo leído en fuente oficial, el registro es: llenar el formato RPDA-01 (PDF), pagar en banco, y presentarlo **por correo electrónico o en ventanilla**. Por eso esta skill prepara y acompaña; **no hay pantallas de un portal que operar** y no se marca ninguna etiqueta con ✓ (no se vio ninguna captura de un formulario real).

Fuentes oficiales leídas el 2026-12-05 (sin iniciar sesión):

| Fuente | Qué dice |
|---|---|
| Ficha gob.mx INDAUTOR-01-001 (enlace arriba) | Requisitos, 15 días hábiles, costo fijo, pasos presenciales. No indica fecha de actualización ni vigencia. |
| Lista de precios 2026 del Registro Público (enlace arriba; la página solo dice «2026», sin fecha de publicación) | Registro de obra literaria o artística, fonogramas, videogramas o libro: $367.00 MXN (art. 184, fr. I, II y III, Ley Federal de Derechos). Registro de contratos de derechos de autor: $1,927.00 MXN (art. 184, fr. V). |
| Acuerdo INDARELIN, DOF 2026-03-06 (https://dof.gob.mx/nota_detalle.php?codigo=5781649&fecha=06/03/2026) | INDARELIN (sistema en línea) suspendido desde el 2026-02-18 hasta que se emita un acuerdo de habilitación; mientras tanto los trámites se gestionan **por correo electrónico**, sin quitar la presentación física. Entró en vigor el 2026-03-09. |
| Acuerdo DOF 2024-07-10 (https://dof.gob.mx/nota_detalle.php?codigo=5732908&fecha=10%2F07%2F2024) | Reglas del registro **de contratos** en línea vía INDARELIN (firma electrónica avanzada, requerimientos con 5 días hábiles). Hoy superado en la práctica por el aviso de 2026. |

Tutoriales de YouTube vistos (2026) como contexto, **sin pantallas del trámite** (son explicativos animados; no muestran el formato ni el correo reales), por eso no sirven para validar campos: https://www.youtube.com/watch?v=pqhlN_0Aahs (El Gestor de Autor, 2026-10-27), https://www.youtube.com/watch?v=F87bf_qtF3o (SisteMarca, 2026-11-24), https://www.youtube.com/watch?v=oMCN_aTaObg (MK Información para Artistas, 2026-06-17). Lo que solo dicen ellos va marcado «(un tutorial)».

**Recorrido con Chrome de la web pública (5 dic 2026, sin login, sin descargas, sin enviar nada).** En https://www.indautor.gob.mx/servicios/registro/registro.php se vieron en pantalla ✓ estas etiquetas y textos: tarjeta **«Registro de obra»** → tarjeta **«Musical, con o sin letra»** («Haz clic para ver los pasos del trámite») → bloques **«1. Requisitos imprescindibles»**, **«2. Requisitos condicionales (dependen del caso)»**, «Plazo», **«2 Llena el formato de solicitud»**, «Costo: $367.00 M.N.», **«3 Guía de llenado para el registro de una obra»** y **«Preguntas Frecuentes»**; botón flotante **«$ COSTOS»** que abre la **«Lista de Precios 2026»**. La página oficial dice: «algunos pasos pueden realizarse en línea a través de nuestro portal. Sin embargo, la entrega de documentos debe ser presencial» y no precisa cuáles son esos pasos. Como la ficha, describe entrega en **Puebla #143, Col. Roma Norte, Alcaldía Cuauhtémoc (CDMX), de 9:30 a 14:00 h**; desde otros estados, las delegaciones federales de la SEP en la capital del estado, o **enviar los documentos por correo postal con una guía prepagada** para la devolución; dudas: `foraneo.registro@cultura.gob.mx`. **Esa página no menciona el correo electrónico del aviso DOF de 2026**: confirma el canal vigente antes de actuar (ver abajo). Formatos enlazados en la página (no se descargaron): `https://www.indautor.gob.mx/documentos/REGISTRO/formatos/RPDA01.pdf`, `RPDA01A1.pdf`, `RPDA01A2.pdf` y hoja de ayuda de pago `.../documentos/REGISTRO/hoja_de_ayuda/hapINDAUTOR-01-001.pdf`. Notas completas: `notas/indautor-recorrido-chrome.md`.

**Vigencia del canal:** no se encontró un acuerdo posterior que reabra INDARELIN (búsqueda 2026-12-05, no concluyente). Antes de actuar, confirma en el sitio de INDAUTOR si sigue suspendido.

## Regla de oro

Una obra a la vez, con los datos y la firma del propio artista. **El agente nunca firma, nunca declara por el usuario, nunca paga y nunca envía el correo sin un «sí» explícito.** La solicitud lleva firma autógrafa del solicitante; el aviso oficial dice que al enviar por correo se declara bajo protesta de decir verdad que los documentos son copia íntegra de los originales: esa declaración la hace el usuario, no el agente. El pago lo hace el usuario en banco; nunca metas datos de tarjeta ni cuenta.

## Antes de empezar: qué significa registrar

El derecho de autor existe desde que la obra se fija en un soporte; el registro **no es obligatorio**, es prueba de autoría y fecha y da seguridad jurídica (la ficha lo describe como «seguridad jurídica como autor y/o titular de los derechos patrimoniales y de derechos conexos»). Díselo en una frase. Aclara también que **registrar la obra (canción) no registra la grabación**: la grabación es un fonograma y va con otro formato (RPDA-02) y otro pago (un tutorial).

## Pre-flight

1. Reúne (de la ficha oficial y de la página «Musical, con o sin letra», que coinciden): el formato **RPDA-01 por duplicado**, con firma autógrafa (lugar, fecha y nombre del solicitante o representante legal), y la hoja **RPDA-01-A1** si hay más de un autor/coautor/titular y **RPDA-01-A2** si la obra es derivada (hay que indicar tipo y datos de la obra original). Además: 
   - Datos de la **obra**: título (idéntico en todos los documentos), tipo (musical con o sin letra), si es inédita o publicada, y cualquier dato que pida el formato. (Los campos exactos del RPDA-01 no se verificaron en el PDF; ver Pendiente.)
   - Datos del **autor o autores** y del **titular de los derechos patrimoniales** (puede ser el mismo autor).
   - **Dos ejemplares idénticos de la obra**, con el nombre del autor y el título.
   - **Documento que acredite la titularidad de los derechos patrimoniales** sobre la obra (si el titular no es el autor, p. ej. un contrato de cesión).
   - **Comprobante de pago** del trámite (banco autorizado).
   - Si el solicitante es persona moral: documento notarial que acredite su existencia y el de la personalidad del representante legal. Si lo presenta un tercero con carta poder: identificación oficial del mandante, mandatario y testigos.
   - Si hay seudónimo: sobre cerrado con los datos de identificación del autor.
   - Traducción al español de cualquier documento en otro idioma.
2. Hojas adjuntas: la de seudónimo / coautor / titular / editor / productor y la de obras, cuando apliquen (varias obras o álbum, un coautor, un editor).
3. Si hay varios autores: confirma los porcentajes de participación entre ellos antes de llenar nada (tienen que ser coherentes con cualquier contrato).
4. Pregunta si ya registró antes esta obra; no dupliques.

## Flujo

El agente **no opera un portal**. Lo útil que sí puede hacer:

### 1. Confirmar canal vigente
1. `browser_status`; si hay navegador, `browser_allow_sites` con `["https://www.indautor.gob.mx", "https://www.gob.mx"]` y `browser_open` en la ficha oficial. `browser_read` para ver si algo cambió respecto a esta skill (canal, costo, tiempos).
2. Sin iniciar sesión en nada. Si el sitio muestra un aviso de que INDARELIN ya fue habilitado, **detente y dile al usuario**: el flujo cambió y esta skill debe actualizarse.

### 2. Preparar la hoja de datos (en el chat)
Con los datos del pre-flight, entrega la plantilla de abajo llena, para que el usuario la copie al RPDA-01 (formato PDF oficial, descargable de la ficha). Recomendaciones de captura marcadas «(un tutorial)»: llenar a máquina o en mayúsculas sin tachaduras, nombres tal como en la identificación oficial, título idéntico en todos los documentos, correo que el usuario revise a diario porque los requerimientos llegan por ahí.

### 3. Pago (lo hace el usuario)
La ficha: pago de derechos en una institución bancaria autorizada, al presentar la solicitud; costo $367 MXN según la lista de precios 2026 (enlace arriba). Hay hojas de ayuda de pago en el sitio de INDAUTOR (así lo menciona el acuerdo DOF 2026-03-06). **No pagues tú**; pídele el comprobante en PDF.

### 4. Presentar (lo hace el usuario; tú preparas)
Dos canales descritos en fuente oficial:
- **Correo electrónico** (aviso DOF 2026-03-06): registro de obras a `registro.obras@cultura.gob.mx` con el formato RPDA-01 **firmado de forma autógrafa**, comprobante de pago, personalidad del representante (si aplica) y anexos, **todo en PDF**; los archivos de la obra en **PDF, MP3, MP4, PNG o JPG**. No valen archivos alojados en la nube, con contraseña ni con acceso temporal. Si pesan mucho, se pueden mandar varios correos identificados A, B, C… Se recibe un acuse automático y la Dirección asigna folio.
- **Presencial** (ficha oficial): llevar solicitud y anexos a las instalaciones de INDAUTOR y volver a recibir la respuesta. Tutorial El Gestor de Autor (un tutorial): ventanilla en CDMX, sin cita, y una «ventanilla exprés» con entrega el mismo día con tope práctico de tres obras; no verificado en fuente oficial.

Prepara el borrador del correo (destinatario, asunto, lista de adjuntos en orden) y **muéstraselo al usuario**. Enviarlo es enviar un mensaje a su nombre: solo con su «sí» explícito, y lo normal es que lo mande él desde su correo.

### 5. Requerimientos
Si falta algo, INDAUTOR emite un **requerimiento** al correo de origen: el solicitante tiene **cinco días hábiles** para subsanarlo o el trámite se **desecha** (aviso DOF 2026-03-06, Cuarto.4). Las respuestas van a `desahogos.obras@cultura.gob.mx` según el aviso; las notificaciones llegan de `notificaciones.registro.indautor@cultura.gob.mx`. Avísale al usuario que revise ese correo y su spam.

### 6. Tiempos y comprobante
- **Tiempo de respuesta:** 15 días hábiles (ficha oficial).
- **Comprobante:** la ficha solo dice «recibir la respuesta» y no nombra el documento. El aviso de 2026 habla de acuse automático y folio. Que se entregue un certificado de registro lo dicen los tutoriales (un tutorial); confírmalo con una cuenta real.
- Dile al usuario que guarde acuse, folio y certificado.

### 7. Entrega al artista
En el chat: hoja de datos llena, lista de documentos a imprimir/firmar, comprobante a pagar, borrador de correo, y qué sigue (plazo de 15 días hábiles, vigilar el correo por requerimientos).

## Plantilla de hoja de datos

```
REGISTRO DE OBRA — INDAUTOR (México) — formato RPDA-01
Título de la obra:
Tipo: obra musical (con letra / sin letra)
Autor(es): nombre completo como en identificación / participación %
Titular de los derechos patrimoniales: (¿es el mismo autor? sí/no)
Obra inédita o ya divulgada (fecha de primera publicación):
Documentos que se anexan: 2 ejemplares / comprobante de pago / contrato de cesión (si aplica)
Correo para recibir notificaciones:
Pago realizado (banco, fecha): (lo confirma el usuario)
Canal: correo / ventanilla
Folio de acuse:
Fecha de envío:
Estado:
```

## Registrar contratos (RPDA-03)

Cesión, licencia o edición se inscriben aparte en el Registro Público con el formato **RPDA-03** (hoja adjunta **RPDA-03-A** si hay más de un cedente o cesionario). Visto con Chrome el 5 dic 2026 en https://www.indautor.gob.mx/servicios/registro/registro.php (tarjeta **«Registro de contratos»** → **«Registro de contrato»**) ✓:
- **Imprescindibles:** RPDA-03 por duplicado; datos de cedente y cesionario; datos del representante legal; **vigencia y fecha de firma** del contrato (y número de ejemplares si es contrato de edición); datos de la obra contratada; marcar con una «X» el tipo de contrato; comprobante de pago; **contrato en dos ejemplares con firmas autógrafas** (o uno si se acompaña el comprobante de pago por expedición de copia certificada); lugar, fecha, nombre y firma del solicitante o representante.
- **Condicionales:** persona moral → documento de existencia y de personalidad del representante; documentos en otro idioma → traducción; carta poder → identificación de mandante, mandatario y testigos.
- **Plazo:** quince días hábiles (art. 58 del Reglamento de la LFDA, según la página).
- **Costo (Lista de Precios 2026):** registro de contrato **$1,927.00 M.N.**; **«Registro de contrato tipo» $963.00**; registro de pactos o convenios de sociedades de gestión colectiva **$2,556.00**. Pago en banco; hay «Hoja de ayuda contrato».
- **Enlaces (no descargados):** `https://www.indautor.gob.mx/documentos/REGISTRO/formatos/RPDA03.pdf`, `RPDA03A.pdf`; guía de llenado `.../documentos/REGISTRO/guias_de_llenado/HojaAyudaRPDA-03.pdf`.
- **Canal:** la página describe entrega presencial o por mensajería, igual que el registro de obra. El aviso DOF 2026-03-06 abre el correo `registro.contratos@cultura.gob.mx` mientras INDARELIN siga suspendido. Confirma cuál rige.
El agente prepara la hoja de datos del contrato; **las firmas, el pago y las declaraciones son del usuario.** Para entender qué contrato inscribir y por qué, ver `chatmu-legal-cesion-vs-licencia` (LFDA art. 32: la inscripción da efectos frente a terceros).

## Troubleshooting
- **El portal no carga:** reintenta con `browser_open` en la misma URL; si sigue, trabaja con la hoja de datos y el canal por correo.
- **Dudas sobre el canal:** llama a INDAUTOR (la ficha indica línea de atención 079) o consulta la ficha; no inventes.
- **Pide e.firma:** el acuerdo de 2024 la pedía para el registro en línea de contratos; hoy, por correo, el aviso pide formato con firma autógrafa. Si INDARELIN se reabre, vuelve a verificarlo.
- **Archivo pesado:** el aviso oficial permite varios correos A, B, C. Un tutorial menciona un tope de 25 MB y recomprimir el audio; no verificado en fuente oficial.
- **Recibe un requerimiento:** cinco días hábiles, responde todo en una sola respuesta a desahogos (un tutorial: contestar a medias es un error común).
- **Quiere proteger el nombre artístico:** eso es otro trámite (reserva de derechos), no esta skill.

## Éxito
Hoja de datos entregada y usuario con la solicitud firmada, el pago hecho y el envío realizado por él (o con su «sí»). Al recibir acuse o certificado, anotar folio y fecha.

## Pendiente de validar con una cuenta real
- Los campos y casillas exactos del RPDA-01 (el PDF no se leyó; lo de «¿el titular es el mismo autor?» sale de un solo tutorial animado).
- Si INDARELIN ya se reabrió después del 2026-03-06.
- Qué documento exacto se entrega (acuse, folio, certificado) y por qué medio.
- Tope de tamaño del correo, y cuántos ejemplares se exigen en la modalidad por correo (la ficha dice dos).
- Obtención de la hoja de ayuda de pago y de la «cadena de pago» (un tutorial dice que se pide por teléfono; otro, que la hoja de ayuda se descarga).
- Si la ventanilla exprés existe y su tope (un tutorial).
- Campos exactos de RPDA-03 (el PDF no se abrió) y a qué «pasos en línea» se refiere la página oficial.
- Discrepancia de canal: la página oficial describe entrega presencial o por mensajería; el aviso DOF 2026-03-06 abre el correo. Qué rige hoy se confirma con INDAUTOR.
