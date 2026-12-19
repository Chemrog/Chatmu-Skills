---
name: chatmu-pro-sacm
description: >
  Registra obras musicales (composición y letra) en SACM, la sociedad de
  derechos de autor de México, usando el navegador del propio artista.
  Úsala SIEMPRE que el usuario pida "registrar mi canción en SACM",
  "dar de alta mi obra", "cobrar regalías de autor en México",
  "registrar mi composición", o cuando un artista de México necesite
  que sus obras queden declaradas para performance, aunque no diga "skill".
compatibility: claude.ai
category: ops
subcategory: publishing
shortDesc: >-
  Da de alta obras y splits en SACM (México) con el navegador.
tags: [pro, performance, royalties, register-work, copyright, regalias, registro-de-obra, derechos-de-autor, sacm, mx]
version: "1.1"
---

# SACM — Registro de obras (México)

**País:** México · **Región:** LATAM

- Web: https://www.sacm.org.mx
- Portal de socios: **no verificado** (la web pública y el portal comparten la dirección de arriba; la ruta exacta del alta de obra está pendiente de validar)
- Ruta típica: Registro de obras (genérica, sin ver)
- Auth detectado: form
- Perfil de flujo: sociedad de gestión (PRO) de México; el registro lo hace el propio socio autor

## Estado del flujo (léelo antes de actuar)

**Flujo sin validar.** En la revisión de dic 2026 no se encontró ningún tutorial de
los últimos 12 meses que muestre la interfaz del portal de socios de SACM, así que el
**Flujo** de abajo es genérico y **no está confirmado por capturas**. Sigue lo que veas
en pantalla (`browser_screenshot` + `browser_read`), no esta página. Lo único confirmado
por más de una fuente (audio, sin capturas de la interfaz):
- SACM es la sociedad de autores y compositores de México; el alta de obra solo aplica a quien **ya es socio** (Mi Disquera, 2026-03-24, https://www.youtube.com/watch?v=rZE5Usu-GoI; Pilsi, 2026-11-29, https://www.youtube.com/watch?v=C-Z4hClB3_E).
- Para afiliarse, SACM pide certificado de INDAUTOR de al menos dos obras musicales, acta de nacimiento, identificación oficial y CURP, y después manda un contrato de afiliación (un tutorial, Pilsi); otro tutorial (Mi Disquera) dice que SACM puede pedir las canciones ya registradas en INDAUTOR. El registro en INDAUTOR **no** paga regalías: es otro trámite.
- Los registros autorales son personales: **el propio autor** registra su porcentaje; un manager o tercero no debe hacerlo por él (un tutorial). Con varios autores hay que acordar los porcentajes por escrito (hoja de reparto) antes de registrar.
- Una sociedad cubre la ejecución pública; los derechos mecánicos del streaming suelen cobrarse con una editorial/publishing aparte (un tutorial).
Los requisitos y cuotas los fija SACM y cambian: confirmarlos en su página.

## Qué es y qué no

SACM recauda **derechos de performance/composición** (no distribuye audio y
normalmente no registra el master). El registro aquí es para que las regalías de
autor lleguen a las personas correctas. Si el artista además quiere registrar la
obra como evidencia legal, eso es el registro nacional (ver skill de registro de
obras del país).

## Regla de oro

Sesión del propio artista, una obra a la vez, sin contraseñas, sin pagos.
Cada envío espera el **Allow** del usuario en la página.

## Pre-flight

1. `browser_status`. Si no está conectado, pídele conectarlo.
2. Confirma que el artista **ya es miembro/socio** de SACM. Si no lo es, este
   flujo no aplica: primero hay que afiliarse (trámite aparte, normalmente con
   identificación y contrato). Avísale.
3. Reúne:
   - Título de la obra y títulos alternos.
   - Autores: **nombre legal completo**, rol (compositor / letrista / ambos),
     IPI/CAE si lo tiene, y **porcentaje de share**.
   - Editorial/publisher de cada autor (o "auto-editado").
   - Duración, género, idioma, año de creación.
   - ISWC si ya existe; ISRC de la grabación si aplica.
   - Letra (opcional según sociedad).
   - Datos de la grabación: artista, sello, fecha de publicación.
4. Verifica que **los shares sumen 100%**. Si no, detente y corrígelo con el
   usuario antes de enviar.

## Flujo

### 1. Permisos y apertura
1. `browser_allow_sites` con `["https://www.sacm.org.mx"]`.
2. `browser_open` en `https://www.sacm.org.mx` y, si pide otra dirección para socios, autoriza esa también.

### 2. Sesión
1. `browser_read`.
2. Si hay login/password: **detente** y pide al usuario iniciar sesión. No
   escribas credenciales.
3. Cuando diga "listo", `browser_read` y confirma que entró al área de socios.

### 3. Llegar al alta de obra
1. Busca: "Register work", "Alta de obra", "Registro de obras", "Declarar obra",
   "Obra nueva", "Werke anmelden", "Déclarer une œuvre", "作品届", "Cadastro de obras".
2. `browser_read` (interactiveOnly) → `browser_click` en el elemento correcto.
3. Si hay varios formularios (obra musical, audiovisual, etc.), elige **obra
   musical**.

### 4. Llenar la obra
Usa `browser_read` antes de cada campo; los refs cambian.
1. Título y títulos alternos.
2. Autores uno por uno: nombre legal, rol, IPI/CAE, share.
3. Publisher/editorial por autor.
4. Duración, género, idioma, año.
5. ISWC/ISRC si se piden.
6. Letra si se pide.
7. Grabación: artista, sello, fecha.

Si el portal tiene buscador de obras, busca antes de crear para no duplicar.

### 5. Validación de shares
Antes de enviar, muestra al usuario:
```
Autor            Rol            Share
...              ...            ...
Total                           100%
```
Si el total no es 100%, no envíes.

### 6. Envío
1. `browser_click` en "Submit"/"Enviar"/"Guardar".
2. Avisa que pedirá Allow. Espera.
3. `browser_wait` hasta confirmación o número de registro.

### 7. Cierre
- Captura **número de registro/folio** y fecha.
- Explica al artista qué sigue: la sociedad valida, asigna ISWC y empieza a
  recaudar.
- Si el flujo genera un **PDF o comprobante**, indícale descargarlo y guárdalo
  como evidencia.

## Si la sociedad exige formato en papel/PDF
Algunas sociedades piden un formulario firmado. En ese caso:
1. Genera una **hoja de datos prellenada** con todos los campos del paso 4.
2. Dile al usuario qué formulario descargar (te lo indica la página) y pásale la
   hoja para que la firme.
3. Si la sociedad acepta carga digital, sube el PDF firmado si la página lo
   permite; si no, indícale el canal (email/ventanilla).



## Troubleshooting
- **No eres socio:** detente; explica el alta de membresía.
- **ISWC desconocido:** déjalo vacío; la sociedad lo asigna.
- **Shares no suman 100:** corrige antes de enviar.
- **Sesión expirada:** vuelve al paso 2.
- **Error de validación:** lee el campo exacto y corrige solo eso.

## Pendiente de validar con una cuenta real
Nada del flujo está visto en pantalla: la dirección del portal de socios, el login, el nombre real del
menú de alta de obra, los campos (autores, IPI/CAE, porcentajes, editor, ISWC), si exige PDF firmado,
si el socio puede registrar a nombre de una editorial y qué folio devuelve.

## Éxito
Obra registrada con número de folio/registro y shares correctos.
