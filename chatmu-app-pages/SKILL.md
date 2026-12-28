---
name: chatmu-app-pages
description: >
  Crea páginas a la medida en el menú izquierdo de Chatmu con datos siempre al
  día: tableros, resúmenes, calendarios, pipelines, rankings. Úsala SIEMPRE que
  el usuario pida "una página en el panel izquierdo", "un tablero", "un
  dashboard", "quiero ver mis datos así", "que se actualice solo", "a board for
  my app", aunque no diga "skill".
category: ops
subcategory: apps
shortDesc: Páginas propias en tu menú con datos en vivo
tags: [app, apps, dashboard, tablero, panel, pagina, datos, live]
version: "0.1"
---

# Chatmu App Pages

Una página es una pantalla más de una app del menú izquierdo. Chatmu le entrega los datos de las tablas de esa app y la vuelve a dibujar cuando cambian (cada 30 segundos y con «Actualizar»).

## Pasos

1. Revisa con `app_list` y `table_list` qué hay. Si faltan tablas o la app, créalas primero (skill `chatmu-app-creator`).
2. Pregunta solo lo que no sepas: ¿qué quieres ver de un vistazo? Enseña el boceto en texto y espera el sí.
3. Mira las columnas reales con `table_query` (unas pocas filas). No inventes nombres.
4. Guarda con `app_save`, **mandando todas las pantallas**: las que ya existían (a las páginas existentes ponles `page: true` para conservarlas) y la nueva con `title`, `table` (su tabla principal) y `page_html`. Una página solo recibe las tablas que alguna pantalla de la app muestra: incluye una pantalla de lista por cada tabla que necesite.
5. Comprueba con `app_list` y dile que la abra en el menú de la izquierda.

## El HTML

Los datos llegan en `window.CHATMU` antes de tu código:

```js
const { tables } = window.CHATMU;            // { nombre_tabla: { columns, rows, total } }
const rows = tables.ghost_pedidos?.rows ?? []; // cada fila: { id, columna: valor }; la primera es la MÁS RECIENTE
```

- Un solo archivo: CSS y JavaScript dentro. No hay internet: ni librerías, ni fuentes, ni imágenes externas.
- **Dibuja siempre desde `window.CHATMU`.** Nunca escribas los datos dentro del HTML.
- Escribe los valores con `textContent`, nunca con `innerHTML`: pueden venir de clientes.
- Funciona con la tabla vacía («Todavía no hay nada») y con columnas en blanco.
- Fondo plano, sin degradados ni animaciones; tipografía del sistema; claro y oscuro con `prefers-color-scheme`; se ve bien en 360 px.

## Límites (dilos si tocan la idea)

- Solo lectura: para editar están las pantallas de lista. No hay formularios que guarden.
- Hasta 200 filas por tabla (las más recientes); si `total` es mayor, dilo en la página.
- Al volver a dibujarse se pierde lo que la persona haya filtrado o desplazado.
- Máximo 100 000 caracteres por página y 10 pantallas por app.
