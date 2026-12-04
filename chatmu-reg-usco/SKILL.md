---
name: chatmu-reg-usco
description: >
  Registra una obra musical como evidencia legal ante U.S. Copyright Office (eCO) en
  Estados Unidos, usando el navegador del artista, y le entrega los datos y
  comprobantes que necesita. Úsala SIEMPRE que el usuario pida "registrar mi
  canción en Estados Unidos", "sacar el registro de autor", "proteger mi obra",
  "llenar el formato de U.S. Copyright Office (eCO)", "copyright office", o cuando
  necesite evidencia legal de autoría, aunque no diga "skill".
compatibility: claude.ai
category: ops
subcategory: registries
shortDesc: >-
  Registra obras ante U.S. Copyright Office (eCO) (Estados Unidos) y entrega comprobantes.
tags: [copyright, registration, evidence, registro-de-obra, proteger-obra, copyright-office, usco, us]
version: "1.1"
---

# U.S. Copyright Office (eCO) — Registro de obra (Estados Unidos)

**País:** Estados Unidos

- Web: https://www.copyright.gov
- Portal: https://www.copyright.gov/registration/
- Formularios: eCO registration, Form SR (sound recording), Form PA (performing arts)
- Costo: varía por tipo de solicitud y cambia con el tiempo; consulta la tabla oficial en copyright.gov y **no prometas una cifra**.
- En línea: sí
- Descarga / formulario: https://www.copyright.gov/registration/

**Formatos y links:**
- [eCO Registration (en línea)](https://www.copyright.gov/registration/) (online)
- [Sound Recordings / Form SR (guía)](https://www.copyright.gov/register/sound.html) (guide)
- Auth detectado: form
- URL final de login: https://www.copyright.gov/registration/

## Antes de empezar: qué significa registrar

En la mayoría de países el derecho de autor **nace con la obra** (Convenio de
Berne); el registro **no es obligatorio**. Sirve como **prueba** de autoría y
fecha. En EE.UU. sí conviene registrar antes de demandar (daños estatutarios).
Díselo al artista en una frase, sin dar cátedra.

## Regla de oro

Sesión del propio artista, una obra a la vez, sin contraseñas. Si hay que pagar
una tasa, **detente** y deja que el usuario pague. Nunca metas datos de tarjeta.

## Pre-flight

1. `browser_status`; si no hay navegador, pídele conectarlo.
2. Reúne:
   - Título de la obra.
   - Autor(es): nombre legal, nacionalidad, domicilio, correo.
   - Datos del solicitante (titular de derechos) y su identificación.
   - Tipo de obra: musical con letra / sin letra / grabación.
   - Año de creación y de publicación.
   - Letra y/o partitura si se piden.
   - Audio (si el trámite lo pide).
   - Comprobante de pago (si aplica).
3. Si el portal pide verificación de identidad o cuenta, el usuario la hace él mismo.

## Flujo

### 1. Permisos y apertura
1. `browser_allow_sites` con `["https://www.copyright.gov", "https://www.copyright.gov/registration/"]`.
2. `browser_open` en `https://www.copyright.gov/registration/`.

### 2. Identificar el trámite correcto
1. `browser_read`.
2. Busca el trámite de **registro de obra musical** (no marca, no ISBN, no
   editorial). Si hay varios, pregunta al usuario cuál corresponde.
3. Si el portal tiene buscador de trámites, usa el nombre exacto de los
   formularios: eCO registration, Form SR (sound recording), Form PA (performing arts).

### 3. Sesión / identificación
1. Si hay login: **detente**, pide al usuario iniciar sesión (nunca escribas su contraseña).
2. `browser_read` al confirmar.

### 4. Llenar el formulario
Usa `browser_read` antes de cada campo.
1. Datos del solicitante/titular.
2. Datos del autor(es).
3. Datos de la obra: título, tipo, género, año, idioma.
4. Adjuntar: letra, partitura, audio, portada (según se pida).
5. Datos de publicación (si aplica).

Registro recomendado antes de demandar.

### 5. Pago (si aplica)
- Si hay que generar una referencia de pago: genera la referencia y **pásasela
  al usuario** con instrucciones claras.
- **No pagues tú**. Espera a que el usuario pague y te confirme.
- Si el portal acepta comprobante, súbelo cuando el usuario lo tenga.

### 6. Envío y folio
1. `browser_click` en enviar/registrar.
2. Avisa que pedirá Allow.
3. `browser_wait` hasta ver folio, acuse o "recibido".
4. Captura: **folio, fecha, estado, PDF/acuse**.

### 7. Entrega al artista (importante)
Entrega en el chat:
1. **Hoja de datos prellenada** con todo lo que se capturó (para que pueda
   revisar, corregir o reusar en otro trámite).
2. **Folio/acuse** y estado.
3. **Qué sigue**: plazo de resolución, cómo descargar el certificado, y si debe
   firmar o recoger algo.
4. Si el portal generó un PDF, dile exactamente dónde descargarlo y que lo
   guarde.

## Plantilla de hoja de datos

```
REGISTRO DE OBRA — U.S. Copyright Office (eCO) (Estados Unidos)
Título:
Tipo de obra:
Autor(es) / nombre legal / nacionalidad:
Titular / solicitante:
Año de creación:
Año de publicación:
Letra: (sí/no, adjunta)
Audio: (sí/no, adjunta)
Formulario usado: eCO registration, Form SR (sound recording), Form PA (performing arts)
Folio:
Fecha:
Estado:
```



## Troubleshooting
- **El portal no carga / bloquea:** prueba `browser_wait`, recarga con
  `browser_open` en la misma URL, y si sigue, usa el canal alternativo.
- **Pide verificación de identidad:** la hace el usuario; no inventes pasos.
- **Pide pago:** detente y pasa la referencia.
- **No hay trámite en línea:** genera la hoja de datos y explícale el trámite
  presencial o por correo.

## Éxito
Folio/acuse capturado y hoja de datos entregada. Si el registro no es obligatorio,
recuérdale que igual es útil como prueba.
