---
name: chatmu-dist-revelator-takedown
description: >
  Retira un release o servicios en la consola white-label de Revelator:
  takedown normal, el caso de releases aún en cola de Inspection, takedown por
  lote, archivar y cerrar un cliente. Úsala SIEMPRE que pidan "saca del aire
  este release", "retira el lanzamiento de prueba", "borra este release" o
  "termina este cliente" en Revelator, aunque no diga "skill".
compatibility: claude.ai
category: ops
subcategory: distribution
shortDesc: >-
  Takedown, archivado y cierre de cliente en Revelator.
tags: [distribution, revelator, takedown, archivar, white-label, label]
version: "1.0"
---

# Revelator — Takedown, archivar y cerrar clientes

> **Origen y alcance.** Rutas y etiquetas verificadas operando **una** instancia white-label de Revelator (2–3 dic 2026, interfaz en inglés). Es la consola de *administración* (distribuidor/label que gestiona clientes), no la cuenta de un artista suelto. Otra instancia puede tener menús, permisos o dominio distintos: abre `https://<tu-instancia>/en/home`, compara con lo que ves y, si no coincide, haz `browser_screenshot` + `browser_read` y sigue la pantalla. Lo marcado «(sin verificar)» no se probó.
> Complementa a `chatmu-dist-revelator` (distribución con la cuenta del propio artista).

**Nada de esto se ejecuta sin aprobación explícita.** Antes: ID + título + UPC del release delante, y confirmación del usuario.

## Reglas de oro
- Nunca inicies sesión ni escribas credenciales: si la página pide login, pide al usuario que entre él.
- Solo lectura salvo pedido explícito. Todo lo que publique, envíe a tiendas, borre o cobre necesita el «sí» explícito del usuario con el resumen delante.
- Las declaraciones legales (titularidad, origen de la pista, streaming artificial) las marca **solo el usuario**; el agente nunca las tilda.
- Antes de afirmar un estado, lee la pantalla y cita lo que muestra; si no aparece, di «no disponible».

## 1. Mirar el estado (solo lectura)
`/en/catalog/releases/details/{id}/distribution/activity?type=all`. Contadores: All, Never Distributed, Processing, Issues, Distributed, Taken Down. Estados por servicio: In Inspection, Failed Inspection, Distributed… **Solo lo *Distributed* se retira en tiendas.**

## 2. Takedown normal (servicios entregados)
**Takedown All** → diálogo **Takedown Release**: pestañas por tipo (All / Streaming / UGC / Download) o servicio por servicio, **Check Services**, aviso de no elegibles, **Takedown** o **Discard**. Verifica que pasan a **Taken Down**; no repitas el envío.

## 3. Release recién distribuido (aún en Inspection)
- Mientras está en la cola de inspección, **Takedown All** responde «Not Eligible For Takedown… the release are in the inspection queue. They must first be set to 'inspection failed'… or contact support». No hay botón para continuar.
- Salida: `/en/distribution/inspection` (colas: To inspect, Deal Owner Inspection, Reinspection Required, Parked, Failed Inspection). Clic derecho en la fila → View Release/Client/Artist/Label · **Inspect** · Park/Hide.
- `/en/distribution/inspector/{id}`: **Approve Release** y **More actions** (Save & Exit, **Fail & Return**, Park/Hide, Discard & Exit). **Fail & Return** pide una categoría de motivo (Artwork, Titles, Artists, Album, Composition, Rights & Terms of Use, Miscellaneous, Other) → Review → Fail & Return. Devuelve el release al cliente (**le llega un aviso por correo**: avísalo al usuario antes) y los servicios quedan en *Failed Inspection*.
- Aun así, **Takedown All** sigue diciendo «not eligible due to the release's enqueued statuses, please contact support». Si nunca se entregó, no hay nada que retirar en tiendas: limpia archivando (§5) o escribe a soporte.

## 4. Diálogo «Not Eligible For Takedown»
Es de solo lectura: un solo control (la X). Ciérralo con la X o Escape. Sin entregas previas no se puede hacer takedown, por más que el release esté en *Failed Inspection*.

## 5. Archivar (el único «borrado» disponible)
No existe «Delete Release».
1. `/en/catalog/releases/list`, localiza el release (filtro o caja Search).
2. Marca su casilla («Selected 1») → **Options** → **Archive** → diálogo «Are you sure you want to archive this release?» **Cancel / Archive**.
3. Toast «Releases have been archived» y el total baja en uno; queda `archived=true` (filtro **Archive Status**). Es **reversible** desde ese filtro; los assets, tracks y créditos siguen existiendo.

## 6. Cliente: no hay «Delete Client»
`/en/clients` → clic derecho en la fila: Open In New Tab, Enable Dolby Atmos, **Lock Client**, **Terminate Client**, Disable Video Distribution, Add Note, Go to Payee's Page.
- **Terminate Client** → «Terminate Client?»: «This action is irreversible…» (bloquea al cliente, retira todo su catálogo en vivo y rechaza lo que esté en inspección; el takedown puede tardar semanas). Botones **No / Yes, Terminate**.
- **Es irreversible** y no borra el registro. Exige una aprobación aparte, explícita («bórralo» no basta). Para limpiar un catálogo de prueba, archivar releases alcanza.

## Límites
- Takedown ≠ borrar: el release y sus assets siguen; para sacarlo de la lista, archívalo.
- Nunca distribuido / In Inspection / Failed Inspection no son elegibles para takedown.
- Registra release, servicios, motivo, fecha y aprobador.

## Trampas de automatización
- `button:has-text()` no es válido para el motor de evaluación: usa role/ref/texto, o despacha `contextmenu` en el `<tr>` y haz clic por coordenadas en el ítem (los `li` del `p-contextmenu` responden a `.click()` del DOM, no siempre al clic sintético).
- El botón **Options** puede quedar «covered by div»: resuelve con `elementFromPoint` y clic por punto, o `.click()` directo.
- En tablas virtualizadas `text()` no encuentra celdas: ubica la fila por `innerText` y usa coordenadas.

## Pendiente de validar con otra instancia
Cuánto tarda el takedown real en cada tienda; si archivar un release entregado lo retira (no lo hace: solo lo oculta de la lista).
