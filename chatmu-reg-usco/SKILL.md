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
- Formularios: en línea, la solicitud estándar de obra de artes escénicas (la composición) y la de **Sound Recording** (la grabación), más las de grupo GRAM y GRUW. **Form PA y Form SR son versiones en papel** (ver «Estado del flujo»).
- Costo: varía por tipo de solicitud y cambia con el tiempo; consulta la tabla oficial en copyright.gov y **no prometas una cifra**.
- En línea: sí
- Descarga / formulario: https://www.copyright.gov/registration/

**Formatos y links:**
- [eCO Registration (en línea)](https://www.copyright.gov/registration/) (online)
- [Sound Recordings / Form SR (guía)](https://www.copyright.gov/register/sound.html) (guide)
- Auth detectado: form
- URL final de login: https://www.copyright.gov/registration/

## Estado del flujo (léelo antes de actuar)
Recorrido de las **páginas públicas** de copyright.gov con Chrome el 5 dic 2026, sin iniciar sesión, sin descargar ni enviar nada. **No se vio el interior de eCO** (requiere cuenta): los pasos del formulario siguen siendo de plantilla y se confirman con la pantalla real.
Visto en las páginas oficiales:
- **Aviso:** «Beginning January 5, 2027, any draft registration applications created on or before December 1, 2026, will be permanently discarded by the eCO system» y la oficina **dejará de aceptar depósitos electrónicos en formato .pub**. Avisa al usuario si tiene borradores viejos.
- **Aviso de tarifas:** «Copyright Office fees will change on January 5, 2027». Por eso esta skill no cita montos: enlaza https://www.copyright.gov/about/fees.html.
- **Composición y grabación son solicitudes distintas** (Performing Arts: https://www.copyright.gov/registration/performing-arts/): una para la obra (música y letra) y otra para el *Sound Recording*. Pregunta cuál quiere registrar el usuario, o ambas.
- **Álbum:** existe registro de grupo **GRAM** (https://www.copyright.gov/gram/): una aplicación para *obras musicales de un mismo álbum* (no sirve para grabaciones) y otra para *grabaciones de un álbum* (de 2 a 20, más fotos, arte o notas publicados con el álbum). **GRUW** agrupa obras inéditas. Ofrécelos si hay varias obras.
- **Papel:** Form PA, Form SR y Form CON existen como formularios en papel.
- La oficina publica videotutoriales (Standard Application ~10 min, Single Application ~10 min, GRUW ~12 min) y vistas previas en PDF de las solicitudes estándar: no se abrieron aquí; úsalos para confirmar campos.
- Login: «Log in to the Electronic Copyright Office (eCO) Registration System» en https://www.copyright.gov/registration/: lo hace el usuario.
Fuente: copyright.gov, páginas /registration/, /registration/performing-arts/, /gram/ y /about/fees.html (5 dic 2026). Notas en `notas/usco-recorrido-chrome.md`.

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
3. Si el portal tiene buscador de trámites, usa los nombres oficiales de arriba.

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
Formulario usado: solicitud estándar de obra / de grabación, o GRAM/GRUW
Folio:
Fecha:
Estado:
```



## Pendiente de validar con una cuenta real
- Pantallas y campos reales de eCO (Standard Application de obra y de grabación, GRAM, GRUW).
- Qué depósito exige cada caso y su formato aceptado (tras el 5 ene 2027, no .pub).
- Tarifas vigentes tras el cambio del 5 ene 2027.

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
