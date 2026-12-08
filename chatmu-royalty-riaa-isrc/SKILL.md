---
name: chatmu-royalty-riaa-isrc
description: >
  Registra, reclama y reconcilia regalías en US ISRC Agency (RIAA) (Códigos ISRC) usando el
  navegador del artista. Úsala SIEMPRE que el usuario pida "cobrar regalías",
  "reclamar mis canciones en US ISRC Agency (RIAA)", "revisar si me deben", "registrar mi
  catálogo en US ISRC Agency (RIAA)", o cuando
  haya que cruzar el catálogo de Chatmu con lo que la entidad tiene registrado,
  aunque no diga "skill".
compatibility: claude.ai
category: ops
subcategory: royalties
shortDesc: >-
  Registra y reclama regalías en US ISRC Agency (RIAA) (Códigos ISRC).
tags: [royalties, recaudacion, cobrar-regalias, isrc, riaa-isrc, us]
version: "1.1"
---

# US ISRC Agency (RIAA) — Códigos ISRC

- Web: https://usisrc.org
- Portal: https://usisrc.org/sign-in
- Cubre: Asignación de prefijo ISRC para EE.UU.
- Herramientas: Solicitud de prefijo, Registro de códigos

## Estado del flujo (léelo antes de actuar)

Recorrido real con Chrome en la web pública de usisrc.org el 5 dic 2026, sin iniciar sesión, sin pagar y sin enviar nada. Lo que sigue es lo que vi en pantalla; lo de detrás del login **no está validado**.

- **Qué da esta agencia:** un **prefijo de titular** (Rights Owner Prefix), no códigos sueltados. Con el prefijo, el propio titular asigna sus ISRC. Un prefijo sirve para todos sus proyectos.
- **Quién lo pide:** el dueño de la grabación (sello, banda, artista o empresa). No hace falta ser miembro de la RIAA. Solo EE. UU.; fuera, la agencia es la de su país (isrc.ifpi.org).
- **Alta:** botón "Apply" ✓ → preguntas del asistente (¿ya tienes cuenta? ¿eres gestor?) → crear cuenta → llega un correo con enlace para comprar el prefijo → al pagar, el sistema asigna uno al azar (puede empezar con US, QM, QZ o QT).
- **Costo oficial (FAQ, 5 dic 2026):** pago único de 95 USD por prefijo, sin costo por código, hasta 100,000 ISRC por año, prefijo de por vida, sin reembolsos. Confírmalo en la página antes de citarlo.
- **Sin prefijo propio:** un **ISRC Manager** aprobado (lista en el sitio) los entrega canción por canción.
- **Cuándo cambia el ISRC:** remix o edición, cambio de duración mayor a 10 s, restauración con cambios creativos. Un remaster sin aporte creativo nuevo normalmente conserva el suyo.
- **Verificar un ISRC:** buscador público de SoundExchange (https://isrc.soundexchange.com/#!/search), enlazado desde usisrc.org.
- Referencia: ISRC Handbook de IFPI (enlazado en el sitio; no abierto en este recorrido).

El **Flujo de abajo para el portal** (después de iniciar sesión) es genérico y no está validado: si la pantalla no coincide, captura y sigue lo que ves; no inventes pasos.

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
Obra/Track | ISRC | ISWC | Autores | Shares | Estado en US ISRC Agency (RIAA)
```

### 2. Navegador
1. `browser_status`; si no está conectado, pídele conectarlo.
2. `browser_allow_sites` con `["https://usisrc.org"]`.
3. `browser_open` en `https://usisrc.org`.
4. `browser_read`. Si hay login: **detente**, pide al usuario iniciar sesión.
5. Al confirmar, `browser_read` y ubica el área de trabajo.

### 3. Buscar y comparar
1. Usa el buscador de la entidad (por ISRC, título o artista).
2. Para cada obra/track, anota: registrado sí/no, shares, titular, estado.
3. Marca: **sin reclamar**, **shares mal**, **sin match de ISRC**, **no
   registrado**.
4. Muestra el resumen al usuario antes de tocar nada.

### 4. Acción
1. Verifica si el artista o su sello ya tiene prefijo (mira los ISRC de su catálogo: las 5 primeras letras/números son el prefijo) o si su distribuidora le asigna ISRC.
2. Si no tiene y quiere uno propio: guía el alta en "Apply" hasta la pared de login/pago. **La cuenta, el pago de 95 USD y los datos fiscales los hace el usuario.**
3. Con el prefijo, asigna códigos por track (año de referencia + designación) y guárdalos en el catálogo de Chatmu; comprueba cada uno en el buscador público de SoundExchange.
4. Entrega los ISRC a distribuidora, gestión colectiva y editora junto con la grabación.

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
