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
- Portal: https://register.soundexchange.com
- Cubre: Regalías de performance digital no interactivo (Pandora, SiriusXM, iHeart) para artistas y dueños de masters.
- Herramientas: Registro de artista/dueño, SoundExchange Direct, Reclamo de grabaciones, Splits
- Quién se registra: el dueño del master / sello (Rights Owner) y el artista intérprete cobran por separado; SoundExchange cubre **grabaciones** (ISRC), no composiciones (eso es de la PRO y la MLC).

## Estado del flujo (léelo antes de actuar)

El flujo de abajo es **genérico y NO está validado con tutoriales ni con una cuenta real** (intento de dic 2026: YouTube bloqueó la descarga). Mira la pantalla real (`browser_screenshot` + `browser_read`) y sigue lo que ves, no esta página. Plazos y porcentajes: **Pendiente de validar**.

## Regla de oro

Sesión del propio artista, sin contraseñas, sin pagos. Cada envío espera el
**Allow**. No hagas reclamos masivos sin confirmación: primero muestra el
diagnóstico y luego actúa.

## Flujo general

### 1. Diagnóstico con Chatmu (antes del navegador)
1. Con el MCP de Chatmu, obtén el catálogo del artista: títulos, ISRC,
   splits, fechas, sello.
2. Pregunta al usuario qué quiere: **registrar**, **reclamar**, **revisar
   regalías** o **corregir shares**.
3. Arma una tabla de trabajo:
```
Track | ISRC | Artista | Dueño del master | Shares | Estado en SoundExchange
```

### 2. Navegador
1. `browser_status`; si no está conectado, pídele conectarlo.
2. `browser_allow_sites` con `["https://www.soundexchange.com", "https://register.soundexchange.com"]`.
3. `browser_open` en `https://register.soundexchange.com`.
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
5. Completa datos fiscales (W-9/W-8BEN) solo con el usuario.

### 5. Confirmar y cerrar
1. Antes de cada envío, di qué vas a hacer y espera Allow.
2. `browser_wait` hasta confirmación.
3. Captura folios/IDs y estado.
4. Reporta: qué se registró, qué se reclamó, qué falta, y el impacto estimado.



## Troubleshooting
- **Sin cuenta:** explica el alta (y si requiere ser socio/artista registrado).
- **Obra no aparece:** puede no estar registrada; usa el flujo de registro.
- **Shares en conflicto:** muestra el conflicto y pide decisión al usuario.
- **Pago/tax:** si pide datos fiscales (W-9/W-8BEN), pide al usuario que los
  capture él; no inventes datos fiscales.

## Éxito
Catálogo reconciliado: cada obra/track con estado claro (registrado, reclamado,
pendiente) y sin shares inválidos.
