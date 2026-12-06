---
name: chatmu-royalty-iswc-cisac
description: >
  Registra, reclama y reconcilia regalías en ISWC (CISAC) (Código ISWC) usando el
  navegador del artista. Úsala SIEMPRE que el usuario pida "cobrar regalías",
  "reclamar mis canciones en ISWC (CISAC)", "revisar si me deben", "registrar mi
  catálogo en ISWC (CISAC)", o cuando
  haya que cruzar el catálogo de Chatmu con lo que la entidad tiene registrado,
  aunque no diga "skill".
compatibility: claude.ai
category: ops
subcategory: royalties
shortDesc: >-
  Registra y reclama regalías en ISWC (CISAC) (Código ISWC).
tags: [royalties, recaudacion, cobrar-regalias, iswc, iswc-cisac, global]
version: "1.0"
---

# ISWC (CISAC) — Código ISWC

- Web: https://www.iswc.org
- Portal: https://www.iswc.org
- Cubre: Código internacional de obra musical.
- Herramientas: las que muestre el portal

## ISWC-Net público (probado con Chrome, 5 dic 2026, sin cuenta)

URL: https://iswcnet.cisac.org/ ("ISWC Network"; menú **Buscar** y **Guía del Usuario**). Para entrar hay que aceptar los **Términos de uso** de CISAC con el botón "Estoy de acuerdo" y marcar un **reCAPTCHA "No soy un robot"**: el captcha **lo marca el usuario**, el agente no lo resuelve. Pide al usuario que lo haga y espera.
- **Buscar ✓** tiene cuatro pestañas: **por ISWC** (formato T-000.000.000-0), **por Código de Obra de la Agencia**, **por Título** y **por Autor**.
- **Prueba:** ISWC T9101212275 → 1 resultado ✓: ISWC T-910.121.227-5, Título Original GET LUCKY, Rango 1, Nombre(s) del autor (PHARRELL WILLIAMS, NILE RODGERS, THOMAS BANGALTER, GUY-MANUEL HOMEM-CHRISTO) y su **Número IPI** (00243778641, 00039567841, 00261873747, 00197320458). Enlace "Ver Más" para el detalle. Los IPI coinciden con los de BMI/Songview.
- Tabla de resultados: ISWC, Título Original, Rango, Nombre(s) del autor, Número IPI; opción de mostrar 20 a 100 por página.
- Uso para Chatmu: confirmar el ISWC de una obra y que autores e IPI coincidan con lo registrado en las sociedades y en The MLC.
Lo que dicen los términos (texto de la página):
- El ISWC identifica una **obra musical** (no una grabación: eso es el ISRC).
- Estar en ISWC-Net **no** significa dominio público ni libre de derechos; no estar tampoco.
- A veces hay más de un ISWC para la misma obra: se muestra el **Preferred ISWC** y los otros son **Archived ISWC**, buscables y visibles en el detalle. Usa siempre el preferido.
- Licencia limitada y no exclusiva: sirve para consultar metadatos de un ISWC o identificar el ISWC de una obra.
- Pendiente de validar: pestañas por Título y por Autor, y la pantalla "Ver Más".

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
Obra/Track | ISRC | ISWC | Autores | Shares | Estado en ISWC (CISAC)
```

### 2. Navegador
1. `browser_status`; si no está conectado, pídele conectarlo.
2. `browser_allow_sites` con `["https://www.iswc.org", "https://www.iswc.org"]`.
3. `browser_open` en `https://www.iswc.org`.
4. `browser_read`. Si hay login: **detente**, pide al usuario iniciar sesión.
5. Al confirmar, `browser_read` y ubica el área de trabajo.

### 3. Buscar y comparar
1. Usa el buscador de la entidad (por ISRC, título o artista).
2. Para cada obra/track, anota: registrado sí/no, shares, titular, estado.
3. Marca: **sin reclamar**, **shares mal**, **sin match de ISRC**, **no
   registrado**.
4. Muestra el resumen al usuario antes de tocar nada.

### 4. Acción
1. El ISWC se asigna al registrar la obra en la PRO.
2. Verifica que la obra tenga ISWC y guárdalo en Chatmu.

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
