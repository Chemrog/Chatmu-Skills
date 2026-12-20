---
name: chatmu-reg-registro-cl
description: >
  Registra una obra musical como evidencia legal ante Registro de Propiedad Intelectual en
  Chile, usando el navegador del artista, y le entrega los datos y
  comprobantes que necesita. Úsala SIEMPRE que el usuario pida "registrar mi
  canción en Chile", "sacar el registro de autor", "proteger mi obra",
  "llenar el formato de Registro de Propiedad Intelectual", "INDAUTOR", "copyright office", o cuando
  necesite evidencia legal de autoría, aunque no diga "skill".
compatibility: claude.ai
category: ops
subcategory: registries
shortDesc: >-
  Registra obras ante Registro de Propiedad Intelectual (Chile) y entrega comprobantes.
tags: [copyright, registration, evidence, registro-de-obra, proteger-obra, copyright-office, registro-cl, cl]
version: "1.1"
---

# Registro de Propiedad Intelectual — Registro de obra (Chile)

**País:** Chile

- Web: https://www.propiedadintelectual.gob.cl
- Portal: https://www.registropi.cl
- Formularios: Solicitud de registro de obra musical
- Costo: consultar
- En línea: sí
- Descarga / formulario: https://www.patrimoniocultural.gob.cl/servicios/inscribe-obras-intelectuales-en-linea

**Formatos y links:**
- [Inscribe obras intelectuales en línea](https://www.patrimoniocultural.gob.cl/servicios/inscribe-obras-intelectuales-en-linea) (online)
- [Inscribe obras (guía)](https://www.propiedadintelectual.gob.cl/servicios/1-inscribe-obras) (guide)
- Auth detectado: unknown

## Antes de empezar: qué significa registrar

En la mayoría de países el derecho de autor **nace con la obra** (Convenio de
Berne); el registro **no es obligatorio**. Sirve como **prueba** de autoría y
fecha. En EE.UU. sí conviene registrar antes de demandar (daños estatutarios).
Díselo al artista en una frase, sin dar cátedra.

## Estado del flujo (léelo antes de actuar)

Revisado en la web oficial pública el 4 dic 2026, sin iniciar sesión: Plataforma CRIN con cuenta (Clave Única, RUT o pasaporte), abierta a cualquier persona: titulares, título, género, tipo y archivo de la obra; pago por Tesorería. Los fonogramas van por otra vía. **La URL anterior (registropi.cl) no resuelve.**

No hay tutorial de YouTube de los últimos 12 meses que muestre este flujo. **El Flujo de abajo es genérico y no está validado:** si la pantalla real no coincide, `browser_screenshot` + `browser_read` y sigue lo que ves; no inventes pasos. Los datos de IPI, porcentajes y autoría los confirma el usuario.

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
3. Si el portal pide **e.firma / firma electrónica**, confirma que el usuario la
   tiene y que puede usarla.

## Flujo

### 1. Permisos y apertura
1. `browser_allow_sites` con `["https://www.registropi.cl", "https://www.registropi.cl"]`.
2. `browser_open` en `https://www.registropi.cl`.

### 2. Identificar el trámite correcto
1. `browser_read`.
2. Busca el trámite de **registro de obra musical** (no marca, no ISBN, no
   editorial). Si hay varios, pregunta al usuario cuál corresponde.
3. Si el portal tiene buscador de trámites, usa el nombre exacto de los
   formularios: Solicitud de registro de obra musical.

### 3. Sesión / identificación
1. Si hay login: **detente**, pide al usuario iniciar sesión (y e.firma si aplica).
2. `browser_read` al confirmar.

### 4. Llenar el formulario
Usa `browser_read` antes de cada campo.
1. Datos del solicitante/titular.
2. Datos del autor(es).
3. Datos de la obra: título, tipo, género, año, idioma.
4. Adjuntar: letra, partitura, audio, portada (según se pida).
5. Datos de publicación (si aplica).

Depende del Ministerio de las Culturas.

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
REGISTRO DE OBRA — Registro de Propiedad Intelectual (Chile)
Título:
Tipo de obra:
Autor(es) / nombre legal / nacionalidad:
Titular / solicitante:
Año de creación:
Año de publicación:
Letra: (sí/no, adjunta)
Audio: (sí/no, adjunta)
Formulario usado: Solicitud de registro de obra musical
Folio:
Fecha:
Estado:
```



## Troubleshooting
- **El portal no carga / bloquea:** prueba `browser_wait`, recarga con
  `browser_open` en la misma URL, y si sigue, usa el canal alternativo.
- **Pide e.firma y no hay:** explícale cómo obtenerla; no inventes.
- **Pide pago:** detente y pasa la referencia.
- **No hay trámite en línea:** genera la hoja de datos y explícale el trámite
  presencial o por correo.

## Éxito
Folio/acuse capturado y hoja de datos entregada. Si el registro no es obligatorio,
recuérdale que igual es útil como prueba.
