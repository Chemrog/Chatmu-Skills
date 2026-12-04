---
name: chatmu-royalty-ppl
description: >
  Registra, reclama y reconcilia regalías en PPL (Neighboring rights) usando el
  navegador del artista. Úsala SIEMPRE que el usuario pida "cobrar regalías",
  "reclamar mis canciones en PPL", "revisar si me deben", "registrar mi
  catálogo en PPL", o cuando
  haya que cruzar el catálogo de Chatmu con lo que la entidad tiene registrado,
  aunque no diga "skill".
compatibility: claude.ai
category: ops
subcategory: royalties
shortDesc: >-
  Registra y reclama regalías en PPL (Neighboring rights).
tags: [royalties, recaudacion, cobrar-regalias, neighboring, ppl, gb]
version: "1.1"
---

# PPL — Neighboring rights

- Web: https://www.ppluk.com
- Portal de miembros: **myPPL** (se entra desde https://www.ppluk.com; la URL exacta del login no se vio en ningún video: Pendiente de validar)
- Cubre: Neighboring rights en UK (grabaciones).
- Herramientas: Registro de grabaciones, Reclamos, Royalty statements

## Estado del flujo (léelo antes de actuar)

Estado: **solo-correcciones**. Solo hay **1 tutorial útil de los últimos 12 meses** (<2), así que el flujo de abajo
**no se reescribió** y sigue siendo genérico, **de plantilla, sin probar**. Si la pantalla real no coincide, manda
`browser_screenshot` + `browser_read` y sigue lo que ves.

Única fuente vista (audio, sin capturas revisadas): PPL (canal oficial), *How to Submit a Performer Claim in myPPL*,
2026-05-11 — https://www.youtube.com/watch?v=mtOwjzljoh8. Lo que dice (un tutorial, sin ✓):
- PPL solo paga a un intérprete si actuó en la grabación **y** figura en el *performer line-up* de ella.
- Se buscan grabaciones en la *repertoire database* (botón "make a new claim" o pestaña Music); si no aparece, cambiar el filtro de "is" a "begins with".
- Cada grabación se añade a un *claims basket*; por grabación se elige categoría (featured artist contratado / no featured / otro featured), rol y país de grabación de la parte del intérprete.
- **Tras enviar no se pueden cambiar categoría y rol.** Meter en la cesta **no** envía: hay que aceptar los términos y enviar los reclamos completos. No reenviar un reclamo mientras espera revisión; PPL puede pedir evidencia por correo; reclamos falsos se recuperan.

Quién se registra: el video cubre solo el **reclamo de intérprete** (el artista, con su ID o nombre de contribuyente). El alta como
**titular de la grabación** (sello o dueño del master) y el uso de **ISRC** se ven distintos y **no están validados**: pregunta al usuario
en qué calidad actúa. Plazos: los pagos salen en el siguiente ajuste programado (fecha en ppluk.com, sin cifra validada).

## Regla de oro

Sesión del propio artista, sin contraseñas, sin pagos. Cada envío espera el
**Allow**. No hagas reclamos masivos sin confirmación: primero muestra el
diagnóstico y luego actúa.

## Flujo general

### 1. Diagnóstico con Chatmu (antes del navegador)
1. Con el MCP de Chatmu, obtén el catálogo del artista: títulos, ISRC, ISWC,
   splits, fechas, sello.
2. Pregunta al usuario qué quiere: **registrar**, **reclamar**, **revisar
   regalías** o **corregir shares**.
3. Arma una tabla de trabajo:
```
Obra/Track | ISRC | ISWC | Autores | Shares | Estado en PPL
```

### 2. Navegador
1. `browser_status`; si no está conectado, pídele conectarlo.
2. `browser_allow_sites` con `["https://www.ppluk.com"]`.
3. `browser_open` en `https://www.ppluk.com`.
4. `browser_read`. Si hay login: **detente**, pide al usuario iniciar sesión.
5. Al confirmar, `browser_read` y ubica el área de trabajo.

### 3. Buscar y comparar
1. Usa el buscador de la entidad (por ISRC, título o artista).
2. Para cada obra/track, anota: registrado sí/no, shares, titular, estado.
3. Marca: **sin reclamar**, **shares mal**, **sin match de ISRC**, **no
   registrado**.
4. Muestra el resumen al usuario antes de tocar nada.

### 4. Acción
1. Busca cada grabación por ISRC o artista.
2. Reclama las que aparezcan sin dueño.
3. Registra las que falten con el formulario de la entidad.
4. Configura splits entre artista/productor/dueño del master.
5. Cualquier dato fiscal o bancario lo captura solo el usuario; no inventes ni rellenes datos fiscales.

### 5. Confirmar y cerrar
1. Antes de cada envío, di qué vas a hacer y espera Allow.
2. `browser_wait` hasta confirmación.
3. Captura folios/IDs y estado.
4. Reporta: qué se registró, qué se reclamó, qué falta, y el impacto estimado.



## Troubleshooting
- **Sin cuenta:** explica el alta (y si requiere ser socio/artista registrado).
- **Obra no aparece:** puede no estar registrada; usa el flujo de registro.
- **Shares en conflicto:** muestra el conflicto y pide decisión al usuario.
- **Pago/tax:** si pide datos fiscales o bancarios, pide al usuario que los
  capture él; no inventes datos fiscales.

## Éxito
Catálogo reconciliado: cada obra/track con estado claro (registrado, reclamado,
pendiente) y sin shares inválidos.

## Pendiente de validar con una cuenta real
Todo el flujo salió de plantilla más un solo video: alta en PPL como intérprete y como titular de grabaciones (quién puede registrar),
URL de login de myPPL, formulario de registro de grabaciones y uso de ISRC, plazos de revisión, evidencia exigida y
pantallas de royalty statements.
