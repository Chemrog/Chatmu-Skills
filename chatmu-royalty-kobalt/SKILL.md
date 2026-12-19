---
name: chatmu-royalty-kobalt
description: >
  Registra, reclama y reconcilia regalías en Kobalt (Administración de publishing) usando el
  navegador del artista. Úsala SIEMPRE que el usuario pida "cobrar regalías",
  "reclamar mis canciones en Kobalt", "revisar si me deben", "registrar mi
  catálogo en Kobalt", o cuando
  haya que cruzar el catálogo de Chatmu con lo que la entidad tiene registrado,
  aunque no diga "skill".
compatibility: claude.ai
category: ops
subcategory: royalties
shortDesc: >-
  Registra y reclama regalías en Kobalt (Administración de publishing).
tags: [royalties, recaudacion, cobrar-regalias, publishing_admin, kobalt, global]
version: "1.1"
---

# Kobalt — Administración de publishing

- Web: https://www.kobaltmusic.com
- Cubre: Publishing admin + neighboring.
- Herramientas: portal de clientes y reportes de regalías (nombres exactos de menús: pendiente de validar)
- Acceso: Kobalt trabaja **por contrato/invitación** (administración de publishing con acuerdo firmado con el escritor o editor). No hay un formulario público de alta ni de subida de catálogo: si el usuario no tiene ya cuenta o acuerdo, el agente no inicia el alta; le explica que debe contactar a Kobalt.

## Estado del flujo (léelo antes de actuar)

Esta skill **no se reescribió desde tutoriales** (jun 2026 a dic 2026): la búsqueda en YouTube (4 dic 2026) no encontró ningún tutorial del portal de Kobalt de los últimos 12 meses; solo charlas generales sobre publishing (p. ej. The Manager's Playbook, 2026-05-26, https://www.youtube.com/watch?v=jD4k3h5AxF0, que no muestra pantallas de Kobalt). Los pasos de abajo son genéricos y **sin validar**: si la pantalla real no coincide, manda la pantalla (`browser_screenshot` + `browser_read`) y sigue lo que ves. No hay ✓ de etiquetas porque no se vio ninguna captura.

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
Obra/Track | ISRC | ISWC | Autores | Shares | Estado en Kobalt
```

### 2. Navegador
1. `browser_status`; si no está conectado, pídele conectarlo.
2. `browser_allow_sites` con `["https://www.kobaltmusic.com"]`.
3. `browser_open` en `https://www.kobaltmusic.com`.
4. `browser_read`. Si hay login: **detente**, pide al usuario iniciar sesión.
5. Al confirmar, `browser_read` y ubica el área de trabajo.

### 3. Buscar y comparar
1. Usa el buscador de la entidad (por ISRC, título o artista).
2. Para cada obra/track, anota: registrado sí/no, shares, titular, estado.
3. Marca: **sin reclamar**, **shares mal**, **sin match de ISRC**, **no
   registrado**.
4. Muestra el resumen al usuario antes de tocar nada.

### 4. Acción
Kobalt es por contrato: el agente **no da de alta** escritores ni firma acuerdos, y no asumas que existe una subida de catálogo desde el portal.
1. Si el portal ofrece corregir o agregar datos de una obra (título, autores, shares, ISWC/ISRC), prepáralos con el diagnóstico de Chatmu y revisa conflictos de shares antes de enviar. Si no lo ofrece, redacta la corrección para que el usuario la mande a su contacto en Kobalt.
2. Contratos, anexos y aceptación de términos: solo el usuario, con su "sí" explícito.

### 5. Confirmar y cerrar
1. Antes de cada envío, di qué vas a hacer y espera Allow.
2. `browser_wait` hasta confirmación.
3. Captura folios/IDs y estado.
4. Reporta: qué se registró, qué se reclamó, qué falta, y el impacto estimado.



## Troubleshooting
- **Sin cuenta:** Kobalt es por contrato/invitación; explica que debe contactar a Kobalt, no intentes registrarlo.
- **Obra no aparece:** puede no estar registrada o no estar dentro de su acuerdo; pide al usuario confirmarlo con Kobalt.
- **Shares en conflicto:** muestra el conflicto y pide decisión al usuario.
- **Pago/tax:** si pide datos fiscales (W-9/W-8BEN), pide al usuario que los
  capture él; no inventes datos fiscales.

## Éxito
Catálogo reconciliado: cada obra/track con estado claro (registrado, reclamado,
pendiente) y sin shares inválidos.

## Pendiente de validar con una cuenta real
- Nombres reales de menús y botones del portal, y qué permite editar el cliente por sí mismo.
- Si existe subida o corrección de obras desde el portal, o todo pasa por el equipo de Kobalt.
- Plazos de reclamo: un tutorial general habla de ~2 años antes del "black box" (un tutorial; varía por territorio).
