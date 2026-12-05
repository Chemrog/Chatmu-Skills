---
name: chatmu-pro-gema
description: >
  Registra obras musicales (composición y letra) en GEMA, la sociedad de
  derechos de autor de Alemania, usando el navegador del propio artista.
  Úsala SIEMPRE que el usuario pida "registrar mi canción en GEMA",
  "dar de alta mi obra", "cobrar regalías de autor en Alemania",
  "registrar mi composición", o cuando un artista de Alemania necesite
  que sus obras queden declaradas para performance, aunque no diga "skill".
compatibility: claude.ai
category: ops
subcategory: publishing
shortDesc: >-
  Da de alta obras y splits en GEMA (Alemania) con el navegador.
tags: [pro, performance, royalties, register-work, copyright, regalias, registro-de-obra, derechos-de-autor, gema, de]
version: "1.1"
---

# GEMA — Registro de obras (Alemania)

**País:** Alemania · **Región:** EUROPE

- Web: https://www.gema.de
- Portal: https://online.gema.de/portal
- Ruta típica: Werke anmelden
- Auth detectado: form
- URL final de login: https://www.gema.de

## Estado del flujo (léelo antes de actuar)

**Sin validar con tutorial.** En dic 2026 no se encontró ningún tutorial de los últimos 12 meses que muestre
el alta de una obra en el Onlineportal de GEMA (solo hay material sobre membresía y reparto). Por eso el
**Flujo** de abajo es **genérico y sin probar**: no hay etiquetas confirmadas con captura (ningún **✓**). Si la
pantalla real no coincide, **manda la pantalla** (`browser_screenshot` + `browser_read`) y sigue lo que ves.
La interfaz está en **alemán**; si la cuenta sale en otro idioma, cambia el idioma del portal o busca por significado.

Lo único respaldado por una fuente (un tutorial, no confirmado por otra):
- GEMA, *Mach's ordentlich! So wirst du ordentliches Mitglied bei der GEMA*, 2026-11-19 — https://www.youtube.com/watch?v=FWW0u35vmBY
  Quien entra a GEMA empieza como **außerordentliches Mitglied** (miembro extraordinario); el paso a **ordentliches
  Mitglied** (ordinario) pide años de membresía y un mínimo de ingresos, y se solicita en el Onlineportal bajo el estado de membresía.

## Qué es y qué no

GEMA recauda **derechos de performance/composición** (no distribuye audio y
normalmente no registra el master). El registro aquí es para que las regalías de
autor lleguen a las personas correctas. Si el artista además quiere registrar la
obra como evidencia legal, eso es el registro nacional (ver skill de registro de
obras del país).

## Recorrido con Chrome de la web pública (5 dic 2026, sin login)

Página: https://www.gema.de/en/music-creators/become-a-member ("Become a GEMA member now"). Sin aviso que prohíba el uso por IA (el sitio solo habla de IA y música como noticia). Accesos: "Online services for members", "Your journey as a member".
- **Tarifas oficiales en la página (más IVA, confírmalas antes de citar):** creadores: cuota de admisión única de 90 € y 50 € al año; **Newcomers** (quien cumple 30 en el año de la solicitud o es menor) paga solo los 50 € anuales, sin admisión; editoras: admisión de 180 € netos y 100 € al año, primer nombre de edición gratis y 100 € netos por cada registro adicional.
- **Fecha límite:** la solicitud debe llegar a GEMA **antes del 31 de octubre** para empezar la membresía ese año; desde el 1 de noviembre empieza el 1 de enero siguiente.
- Botones ✓ "Check and become a member" (creadores y newcomers) y "Become a member now" (editoras); hay calculadoras de regalías.
- No abrí el formulario (datos personales y pago: los hace el usuario). Pendiente de validar: documentos del formulario.

## Regla de oro

Sesión del propio artista, una obra a la vez, sin contraseñas, sin pagos.
Cada envío espera el **Allow** del usuario en la página.

## Pre-flight

1. `browser_status`. Si no está conectado, pídele conectarlo.
2. Confirma que el artista **ya es miembro/socio** de GEMA. Si no lo es, este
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
1. `browser_allow_sites` con `["https://www.gema.de", "https://online.gema.de/portal"]`.
2. `browser_open` en `https://online.gema.de/portal` (o en `https://www.gema.de` si no hay portal directo).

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
Todo el flujo de alta de obra: nombre real del menú (p. ej. "Werke anmelden"), campos de autor y rol, dónde se
captura el IPI, el porcentaje de cada autor, el editor (Verlag), si el ISWC se pide o lo asigna GEMA, quién puede
registrar (miembro directo o su editorial) y cómo se ve la confirmación. Confirma también que un autor sin
membresía propia no puede dar de alta la obra por sí solo.

## Éxito
Obra registrada con número de folio/registro y shares correctos.
