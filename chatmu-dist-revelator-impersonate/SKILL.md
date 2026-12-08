---
name: chatmu-dist-revelator-impersonate
description: >
  Entra como un cliente/payee en la consola white-label de Revelator con
  Impersonate y sale correctamente. Úsala SIEMPRE que haya que corregir
  créditos o metadata que no se pueden cambiar desde la cuenta de administración,
  o ver el portal de un cliente concreto ("entra como el cliente X"), aunque no
  diga "skill".
compatibility: claude.ai
category: ops
subcategory: distribution
shortDesc: >-
  Impersonate (entrar como un cliente) en Revelator y salir bien.
tags: [distribution, revelator, impersonate, payee, white-label, admin]
version: "1.0"
---

# Revelator — Impersonate

> **Origen y alcance.** Rutas y etiquetas verificadas operando **una** instancia white-label de Revelator (2–3 dic 2026, interfaz en inglés). Es la consola de *administración* (distribuidor/label que gestiona clientes), no la cuenta de un artista suelto. Otra instancia puede tener menús, permisos o dominio distintos: abre `https://<tu-instancia>/en/home`, compara con lo que ves y, si no coincide, haz `browser_screenshot` + `browser_read` y sigue la pantalla. Lo marcado «(sin verificar)» no se probó.
> Complementa a `chatmu-dist-revelator` (distribución con la cuenta del propio artista).

Impersonate está en **Royalties → Payees**, no en Clients. El *payee* es la identidad de cobro del cliente; cada cliente de distribución tiene uno.

## Reglas de oro
- Nunca inicies sesión ni escribas credenciales: si la página pide login, pide al usuario que entre él.
- Solo lectura salvo pedido explícito. Todo lo que publique, envíe a tiendas, borre o cobre necesita el «sí» explícito del usuario con el resumen delante.
- Las declaraciones legales (titularidad, origen de la pista, streaming artificial) las marca **solo el usuario**; el agente nunca las tilda.
- Antes de afirmar un estado, lee la pantalla y cita lo que muestra; si no aparece, di «no disponible».
- **Todo lo que hagas suplantando queda a nombre del cliente**: no distribuyas, no envíes mensajes ni pagues sin aprobación.

## Requisitos
- Permiso de impersonación en tu cuenta (el menú contextual debe mostrar *Impersonate*; si no aparece, falta el permiso: pídelo a Revelator, no busques otra vía).
- Payee con usuario vinculado (invitado/activo) y **no** bloqueado.

## Entrar
1. `/en/royalties/payees/list`.
2. Localiza el payee: primer cuadro «Search» por nombre o email; pestañas All / Distribution / Portal. **Compara email y Payee ID**: puede haber nombres duplicados.
3. **Clic derecho** en la fila (despacha `contextmenu` sobre el `<tr>`) → menú: Open In New Tab · **Impersonate** · Add transaction · Request payment info · Block payouts · Lock account. Elige **Impersonate**.
4. Confirma que entraste: la barra muestra «Impersonating» y el menú cambia al portal del cliente (Home, Profile, Catalog, Transactions, Analytics, Resources). En Catalog verás el mismo editor, limitado a los datos del cliente.
5. Haz solo el cambio pedido y **verifica** que quedó guardado.
6. **Sal siempre**: avatar → ítem **Stop Impersonating** (actívalo con `.click()` del DOM sobre `re-m-nav-item`). Vuelves a la lista de payees con el menú de admin; comprueba que ya no aparece «Impersonating».

## Precauciones
- No uses Impersonate para «ver» si basta con la ficha del cliente (Clients → ficha → pestañas).
- Si una sesión nueva abre directo el portal de cliente **sin** la barra «Impersonating», no es suplantación: es el selector de cuentas (`/en/user/accounts`).

## Registro
Anota payee, Payee ID, motivo, qué cambiaste y hora de entrada y salida.

## Pendiente de validar con otra instancia
Que el menú de payees y el nombre del permiso coincidan en otras instancias.
