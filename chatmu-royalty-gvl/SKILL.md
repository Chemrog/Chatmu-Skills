---
name: chatmu-royalty-gvl
description: >
  Registra, reclama y reconcilia regalías en GVL (Neighboring rights) usando el
  navegador del artista. Úsala SIEMPRE que el usuario pida "cobrar regalías",
  "reclamar mis canciones en GVL", "revisar si me deben", "registrar mi
  catálogo en GVL", o cuando
  haya que cruzar el catálogo de Chatmu con lo que la entidad tiene registrado,
  aunque no diga "skill".
compatibility: claude.ai
category: ops
subcategory: royalties
shortDesc: >-
  Registra y reclama regalías en GVL (Neighboring rights).
tags: [royalties, recaudacion, cobrar-regalias, neighboring, gvl, de]
version: "1.1"
---

# GVL — Neighboring rights

- Web: https://www.gvl.de
- Portal: https://artsys.gvl.de/login
- Cubre: Neighboring rights en Alemania.
- Herramientas: Registro de artistas/productores, Reclamos

## Estado del flujo (léelo antes de actuar)

Revisado en la web oficial pública el 4 dic 2026, sin iniciar sesión: Artistas (artsys.gvl.de) y productores/sellos (label.gvl.de) dan de alta con contrato de gestión en línea y declaran su repertorio en esos portales.

No hay tutorial de YouTube de los últimos 12 meses que muestre este flujo. **El Flujo de abajo es genérico y no está validado:** si la pantalla real no coincide, `browser_screenshot` + `browser_read` y sigue lo que ves; no inventes pasos. Los datos de IPI, porcentajes y autoría los confirma el usuario.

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
Obra/Track | ISRC | ISWC | Autores | Shares | Estado en GVL
```

### 2. Navegador
1. `browser_status`; si no está conectado, pídele conectarlo.
2. `browser_allow_sites` con `["https://www.gvl.de", "https://www.gvl.de"]`.
3. `browser_open` en `https://www.gvl.de`.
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
