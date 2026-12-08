---
name: chatmu-dist-revelator-mapa
description: >
  Mapa de la consola white-label de Revelator: en qué sección vive cada cosa, la
  ruta de cada pantalla y dónde buscar clientes, artistas, labels, releases,
  payees y contratos antes de operar. Úsala SIEMPRE antes de cualquier tarea en
  una instancia white-label de Revelator ("dónde cambio la fecha de un release",
  "ubica el cliente X", "dónde veo el estado por tienda"), aunque no diga "skill".
compatibility: claude.ai
category: ops
subcategory: distribution
shortDesc: >-
  Mapa de rutas y secciones de la consola white-label de Revelator.
tags: [distribution, revelator, mapa, white-label, label, admin]
version: "1.0"
---

# Revelator — Mapa de la consola

> **Origen y alcance.** Rutas y etiquetas verificadas operando **una** instancia white-label de Revelator (2–3 dic 2026, interfaz en inglés). Es la consola de *administración* (distribuidor/label que gestiona clientes), no la cuenta de un artista suelto. Otra instancia puede tener menús, permisos o dominio distintos: abre `https://<tu-instancia>/en/home`, compara con lo que ves y, si no coincide, haz `browser_screenshot` + `browser_read` y sigue la pantalla. Lo marcado «(sin verificar)» no se probó.
> Complementa a `chatmu-dist-revelator` (distribución con la cuenta del propio artista).

## Cómo navegar
1. Ve directo a la ruta (más estable que los clics). La app es una SPA Angular: no hay `<a>`, y si una ruta no existe redirige a `/en/home` (ruta mal o falta de permiso).
2. Si hace falta clic: menú izquierdo `navigation-primary div.list div.item` y pie `div.footer div.item` (Resources, Support Forms, Marketplace); submenú `navigation-secondary div.item`.
3. En los listados, clic normal abre la ficha; **clic derecho** abre las acciones de la fila (hay que despachar el evento `contextmenu` sobre el `<tr>`).
4. Menú de usuario: avatar arriba a la derecha.
5. Si tras entrar abre el portal de *cliente* (menú Home/Profile/Catalog/Transactions) en vez del admin, ve a `/en/user/accounts` y entra a la cuenta de administración.

## Secciones y rutas
| Sección | Ruta |
|---|---|
| Home | `/en/home` |
| Clients | `/en/clients/catalog/list` → ficha `/en/clients/catalog/details/{clientId}/overview` (Assets, Products, Portals, Members, Dolby Atmos); "See Info" da Client ID y **Payee ID** |
| Releases | `/en/catalog/releases/list` · ficha `/en/catalog/releases/details/{releaseId}/overview` · edición `/en/catalog/releases/manage/edit/{releaseId}` |
| Audio (tracks) | `/en/catalog/audio/list` · ficha `/en/catalog/audio/details/{trackId}/overview` |
| Personas y labels | `/en/catalog/{artists,performers,writers,publishers,labels}/list` |
| Rights | `/en/rights/contracts/list` (contratos por Track o Release) |
| Distribution | `/en/distribution/inspection` y `/en/distribution/activity` |
| Finance | `/en/finance/reports/list` |
| Royalties | `/en/royalties/royalty-runs/list` · Payees `/en/royalties/payees/list` · ficha `/en/royalties/payees/details/{payeeId}/overview` |
| Trust & Safety | `/en/trust-and-safety/artificial-streaming/dashboard` |
| Analytics | `/en/analytics/consumption/dashboard` (+ engagement, playlists, revenue, top-movers, geo) |
| Insight Hub | `/en/insight-hub/insights/list` (cuota mensual, Beta) |
| Support Forms / Marketplace | `/en/resources/support` · `/en/marketplace` |

## Dónde está cada dato
- Cliente ↔ payee: ficha del cliente → "See Info".
- Estado de entrega por tienda: release → Distribution → Activity (Service, Enqueued On, Delivered On, Note, Status).
- Fecha y servicios en vivo: release → Distribution → Schedule (solo lectura).
- Territorios: release → Distribution → Territories (solo el último intento de distribución).
- Créditos, ISRC y UPC: release → Metadata y Tracks; track → Credits.
- Motivos de rechazo por tienda: **Distribute All** (validación «Store-Specific»).
- Dinero: Finance (reportes) y Royalties (statements, review & pay).
- Streaming artificial: Trust & Safety.
- Formularios de plataformas externas (YouTube, Meta, Vevo, Apple…): Resources → Support Forms.

## Reglas de oro
- Nunca inicies sesión ni escribas credenciales: si la página pide login, pide al usuario que entre él.
- Solo lectura salvo pedido explícito. Todo lo que publique, envíe a tiendas, borre o cobre necesita el «sí» explícito del usuario con el resumen delante.
- Las declaraciones legales (titularidad, origen de la pista, streaming artificial) las marca **solo el usuario**; el agente nunca las tilda.
- Antes de afirmar un estado, lee la pantalla y cita lo que muestra; si no aparece, di «no disponible».
- Esta skill es solo de orientación: no cambia nada.
- Si una ruta redirige a Home, dilo: no la des por buena.
