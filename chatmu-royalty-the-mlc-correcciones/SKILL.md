---
name: chatmu-royalty-the-mlc-correcciones
description: >
  Detecta y corrige obras mal registradas en The MLC (compositor duplicado con dos
  IPI o perfiles, IPI faltante, shares incorrectos, obra duplicada, vincular un IPI
  a un writer) y decide qué se arregla en el portal y qué solo por ticket a soporte.
  Úsala SIEMPRE que el usuario o un cliente diga "arreglar obras en The MLC",
  "mi IPI no aparece", "estoy registrado dos veces en MLC", "shares mal en MLC",
  "obra duplicada en MLC", "corregir catálogo en MLC", "auditar el catálogo de un
  artista en MLC", aunque no diga "skill". Para registrar una obra nueva o usar el
  Matching Tool, usa chatmu-royalty-the-mlc.
compatibility: claude.ai
category: ops
subcategory: royalties
shortDesc: >-
  Audita y corrige obras mal registradas en The MLC (portal vs ticket a soporte).
tags: [royalties, recaudacion, the-mlc, us, correcciones, ipi, duplicados]
version: "1.0"
---

# The MLC — Correcciones de catálogo (borrador)

- Portal: https://portal.themlc.com/login · Soporte: https://portal.themlc.com/contact-us
- Búsqueda pública de obras (gratis, sin cuenta, solo lectura): https://www.themlc.com (arriba a la derecha) y dentro del portal.
- Perfil de flujo: auditoría + correcciones de registros existentes (no es una subida de release). Registrar obra nueva y Matching Tool están en `chatmu-royalty-the-mlc`.

## Estado del flujo (léelo antes de actuar)

**Borrador de tutorial/fuente oficial, sin probar con una cuenta propia.** Se apoya en **2 videos de 2026 del canal oficial de The MLC** (mismo canal: no se confirman entre sí del todo; por eso también se citan páginas oficiales) más los 2 tutoriales ya usados en `chatmu-royalty-the-mlc`. Si la pantalla real no coincide, **manda la pantalla** (`browser_screenshot` + `browser_read`).

Fuentes de video:
1. The MLC (oficial), *The MLC Toolbox: Match, Manage & Maximize* (webinar de 60 min), 2026-11-05 — https://www.youtube.com/watch?v=cC2wmkh9Bfo (Claiming Tool, Individual/Bulk Registration, Registration History, Overclaims, Catalog Transfer, Songwriter Hub: Catalog Builder, Data Correction, Export). Se vieron las diapositivas con capturas del portal; **✓** = etiqueta vista ahí.
2. The MLC (oficial), *How to Use The MLC Public Work Search*, 2026-06-26 — https://www.youtube.com/watch?v=s7c88fQlEJw (solo audio; qué se puede y no editar). Sin capturas de interfaz: nada de esto lleva ✓.
3. Zaycello, 2026-06-10 — https://www.youtube.com/watch?v=uRgXDYL7bc4 y 4. The Music Business Made Easy, 2026-04-24 — https://www.youtube.com/watch?v=1NN9ZHqFG-M (búsqueda previa, **Claim shares on this work**; ver la otra skill).

Páginas oficiales (consultadas 2026-12-04, "(fuente oficial)"):
- Editar una obra: https://help.themlc.com/en/support/how-do-i-edit-my-work
- Obras duplicadas: https://www.themlc.com/duplicate-work-registrations
- Songwriter Hub: https://help.themlc.com/en/support/what-is-the-songwriter-hub- y https://www.themlc.com/songwriter-hub
- Overclaims: https://help.themlc.com/en/support/what-is-an-overclaim-and-how-do-i-resolve-one-using-the-overclaims-tool
- IPI: https://pages.themlc.com/ipi-numbers

Etiquetas en **inglés**. **Sin ✓** = solo dicho en audio o en texto oficial: confírmalo en pantalla.

## Regla de oro

Sesión del propio usuario, sin contraseñas, sin pagos. Cada envío espera el **Allow** y un **sí explícito**.
- **Nunca captures datos fiscales ni bancarios.** Login y MFA los hace el usuario.
- **IPI, porcentajes y créditos son declaraciones del usuario**: no los inventes ni los "completes". Una corrección de shares o IPI de un tercero (otro compositor, otro publisher) **no se envía sin que el afectado o el usuario la confirme**.
- **Nunca declares como tuyo** el share de otro ni "reclames" una obra cuyos datos no cuadran.
- Lectura y diagnóstico son libres; **todo lo que cambia datos o abre un ticket se confirma antes**.

## Quién puede corregir qué (lo más importante)

- **Member Hub** (autor-editor auto-administrado o publisher): puede **editar sus obras** y reclamar shares. Para obras que administra otro (editorial, administrador), **el cambio lo pide ese tercero** (fuente oficial: Duplicate Work Registrations; y audio de Public Work Search).
- **Songwriter Hub** (tiene editorial/administrador): no cobra ni registra; permite **pedir corrección de writer name o IPI** y organizar/exportar. Oficial.
- Desde la **búsqueda pública no se edita nada** (un tutorial oficial, sin captura): solo se ve quién reclama qué.

## Matriz: caso → portal o ticket

| Caso del cliente | Vía | Detalle y respaldo |
|---|---|---|
| **Compositor en 2 perfiles / 2 IPI** (variantes de nombre) | **Portal (Songwriter Hub)** si es el propio writer; **ticket `profile_merge`** si no hay Songwriter Hub o hay IPI distintos | Catalog Builder ✓: se busca cada variante del nombre y se agregan al catálogo (webinar). El sitio oficial dice que permite "merge multiple versions of your name under one preferred writer name" (fuente oficial, sin pantalla). Cómo se ejecuta el merge: **Pendiente de validar**. |
| **IPI faltante o con typo** en un writer | **Portal (Songwriter Hub)** → My Writer Names → **Request Update** ✓ → *Request to update name* / *Request to update IPI* ✓ (webinar, + sitio oficial). Si lo administra otro: que lo pida su publisher/administrador. Si no se puede por portal: **ticket `missing_ipi`** | El **IPI sale de la PRO** (ASCAP, BMI, GMR, SESAC), no de The MLC (fuente oficial IPI; también el webinar dice que el ISWC lo asigna la PRO). Se consulta en el repertorio público de la PRO. |
| **Writer o publisher existente con datos errados** en una obra del Member Hub | **Ticket** (`other`) | Audio oficial: "editar información de autor/publisher existente → contactar a soporte". La página de ayuda *How do I edit my work* lista "Existing writer name/details/IPI" y no se pudo ver qué columna le toca: **Pendiente de validar**. |
| **Shares incorrectos, obra que otro ya registró** (falta mi share) | **Portal: Claiming Tool** ✓ → buscar obra → **Claim** → Add Publisher(s), **Collection Share**, **Link Writer** ✓ | Solo el share de **publisher** del miembro; webinar + Zaycello (2 fuentes). Máximo reclamable = lo que falte hasta 100 (ej. "A maximum of 50% of shares may be claimed" ✓). |
| **Shares incorrectos en mi propia obra** | **Portal: Edit** de la obra (Member Hub) | Ayuda oficial: Edit → editar sección → **Next** → **Submit** → **Confirm** → **Done**; el original queda **Superseded** en Registration History. El webinar confirma el mismo patrón "Superseded" ✓ (2 fuentes). Ver advertencia de pagos abajo. |
| **Shares en conflicto / suman más de 100%** (overclaim) | **Portal: Overclaims Tool** (Amend Shares, Relinquish Shares, Upload Documents) y/o **ticket** si no se logra acuerdo | Oficial: estados amarillo/rojo "Dispute"/verde "Resolved"/azul "Merged"; las partes reciben un correo automático. Detalles **(fuente oficial)**; el webinar solo lo menciona. **Pendiente de validar** en pantalla. |
| **Obra duplicada** | **Ticket `duplicate_work`** | Oficial: escribir a soporte con explicación breve, **título(s) y MLC Song Code(s)**; sin reclamos en conflicto suelen fusionarse; con conflicto se notifica a los reclamantes y puede ir a la política de disputas. Si otro miembro administra la obra, **que su administrador lo reporte**. |
| **Obra mal registrada: cambiar ISWC / idioma ya existente** | **Ticket** | Ayuda oficial: añadir ISWC/idioma por portal (Edit), **cambiar uno ya listado → soporte**. Ojo: el audio dice que se puede editar ISWC desde Edit; **discrepancia, usa lo más seguro (ticket si ya hay valor)**. |
| **Mover obras de un miembro a otro** (cambio de publisher/administrador) | **Portal: Catalog Transfer Tool** → **Start a new transfer** ✓ | Pide: nombre del catálogo, **Effective Date**, si es completo o parcial, **Letter of Authorization** y **Letter of Relinquishment (LOR)** ✓. El usuario sube los documentos; tú no los inventas. |
| **Registrar muchas obras / añadir shares a muchas existentes** | **Portal: Bulk Registration Tool** (descargar plantilla → llenar → subir) | Webinar: columna **MLC Song Code** vacía = obra nueva, con código = añadir share a existente; campos con asterisco obligatorios. El MCP genera el Excel (`mlc_export_bulk_excel`, máx. 300 filas). Botones exactos de subida: **Pendiente de validar**. |
| **Corrección del nombre del miembro / editorial** (rechazo "publisher name does not match member name") | **Ticket** | Webinar (audio): soporte ayuda a alinear el nombre del miembro con el del publisher. |

**Plazos** (audio de un solo tutorial, no los prometas): ediciones/registros entre 1 y 3 semanas; claims 1–3 semanas (webinar).

## Pre-flight

1. `browser_status`. Si no está conectado: "Conecta Chatmu Browser en Chrome (icono → Connect this browser)".
2. Con el MCP de Chatmu/The MLC, **sin abrir el portal**:
   - `mlc_audit_catalog` con la lista de ISRC → clasifica `registered_clean`, `registered_no_ipi` (en riesgo), `not_registered`, `error`.
   - `mlc_resolve_ownership` por ISRC (o título + apellido) → árbol de writers/publishers con shares y MLC Song Code.
   - `mlc_get_writer_catalog` (título y apellido obligatorios; el IPI afina) para encontrar al **mismo compositor con varios perfiles**.
3. Arma la **tabla de hallazgos** y enséñasela al usuario antes de tocar nada:
```
Obra | ISRC | MLC Song Code | Problema (profile_merge/missing_ipi/wrong_shares/duplicate_work) | Evidencia | Vía (portal/ticket) | Quién debe confirmar
```
4. Para cada hallazgo, compara el dato contra la **fuente del usuario** (split firmado, catálogo Chatmu, IPI de la PRO). Si no hay fuente: **detente y pregunta**.

## Flujo

### 0. Cuándo detenerte y preguntar (aplica en todo el flujo)
- Falta el IPI, el split firmado o el documento (LOR/Letter of Authorization).
- El writer que aparece **podría ser otra persona** (mismo nombre, otro IPI): no asumas que es el cliente.
- El cambio afecta el share de **otro** titular, o hay regalías ya pagadas.
- La obra la administra un tercero (publisher/administrador): el cambio lo pide él; ofrece redactar el mensaje, no lo envíes tú.
- Datos fiscales/bancarios, MFA, o un botón de envío/confirmación.

### 1. Login (sin tocar contraseñas)
`browser_allow_sites` con `["https://www.themlc.com", "https://portal.themlc.com/login", "https://portal.themlc.com/contact-us"]`; `browser_open` en el login. Si hay formulario o MFA: **DETENTE** y pide al usuario que inicie sesión él ("dime 'listo' y sigo"). Luego **View Member** ✓ para el Member Hub; en el Songwriter Hub se cambia de hub con el selector de arriba a la izquierda (webinar, audio).

### 2. Vía portal
**A. Reclamar el share que falta (Claiming Tool).** Menú **Works Registration → Claiming Tool** ✓. Búsqueda por **Work Title** y **Writer Name** ✓ (+ **Add Criteria**), **Search**. En el resultado, revisa "**Your Claimed Share**" y "**Total Claimed Shares**" ✓ y los writers/publishers/artistas; solo si es la obra correcta pulsa **Claim** (también hay **View**). Tabla ✓ **Publisher Name, Publisher IPI, Publisher Number, Collection Share, Add Administrator, Represented Writers**: pon solo el share del **publisher del usuario**; **no pulses Add (administrador)** salvo que sepas que tu cuenta es jerárquica (riesgo de falso rechazo, audio del webinar). Se recomienda ligar al writer con **Link Writer** ✓. Muestra el resumen y espera el sí antes de enviar.

**B. Editar una obra propia.** Catálogo → abrir la obra → botón azul **Edit** (arriba a la derecha) → en la ventana, **Edit** → botón blanco **Edit** de la sección → **Next** → **Submit** → **Confirm** → **Done** (fuente oficial, sin captura). Antes de **Submit**: `browser_screenshot` + `browser_read`, resumen de cambios y sí explícito.

**C. Corrección de writer en el Songwriter Hub.** **Song Catalog → Catalog Builder** ✓: **Writer Name** (o IPI) + **Search**; se agregan todas las variantes del nombre que el usuario reconozca (interruptor **Add to Catalog** → **In Catalog**); antes de agregar, confirma el IPI o abre el enlace con el número de títulos. Luego **My Writer Names** ✓ → icono **Request Update** ✓ → **Request to update name** / **Request to update IPI** ✓ → seguir los avisos. El usuario confirma el valor correcto (IPI de la PRO) antes del envío. El hub **no** cobra regalías ni registra obras.

**D. Overclaims y Catalog Transfer.** Overclaims Tool y Catalog Transfer Tool están en el menú ✓ (Catalog Transfer en **Catalog**). Úsalos solo con instrucción explícita; en Catalog Transfer el usuario aporta Effective Date, tipo de transferencia y documentos; tú no subes cartas que no te dio.

**E. Catálogo masivo.** Exporta el catálogo con **Catalog → Export** ✓ (elige el formato; hay que pulsar **Download** y llega un correo con el enlace; webinar). Para registrar muchas obras: `mlc_export_bulk_excel` → el usuario sube el archivo en Bulk Registration Tool.

### 3. Vía ticket (soporte)
1. `mlc_generate_correction_ticket` con `issueType` (`profile_merge`, `missing_ipi`, `wrong_shares`, `duplicate_work`, `other`), `title`, `mlcSongCodes`, `writerIds`, `isrc`, `artist` y una descripción con **evidencia** (qué muestra la base vs. qué debería ser, y de dónde sale el IPI).
2. Enséñale el texto al usuario. **No lo envíes sin su sí.**
3. Con "sí": abre https://portal.themlc.com/contact-us (formulario con sesión del usuario) y pega el texto; **el envío del formulario lo confirma el usuario**. Anota la fecha y el folio si aparece.
4. Soporte también atiende por teléfono (lunes a viernes, hora Central, según el webinar), chat y correo.

### 4. Verificar
- Cambios por portal: **Registration History** ✓ (Submitted → Accepted/Rejected/Superseded ✓; el motivo de un rechazo aparece en pantalla y a veces pide contactar soporte). Lo aceptado se refleja en el **Catalog**.
- Tickets: no hay seguimiento en el portal que se haya visto; revisa el correo del usuario. Reporta el estado sin prometer fechas.

## Advertencias
- Editar shares de una obra con regalías ya pagadas puede generar ajustes: dilo antes de enviar.
- Una edición con un dato peor puede sustituir uno bueno (**Superseded**): conserva copia del estado anterior (captura o `mlc_get_work`).
- El Songwriter Hub **no** sirve si el usuario es su propio publisher: ahí corrige desde el Member Hub o con soporte.

## Troubleshooting
- **No encuentro la obra:** prueba la búsqueda pública (título + nombre de writer o IPI); si no sale, probablemente no está registrada (usa la otra skill).
- **Writer sin IPI en The MLC pero con IPI en la PRO:** ticket `missing_ipi` o Request Update, citando el IPI del repertorio de la PRO.
- **Rechazado:** lee el motivo en Registration History; nunca reenvíes sin cambiar la causa.
- **La página cambió:** `browser_read` + `browser_screenshot`; no uses refs viejos.

## Éxito
Cada hallazgo de la tabla con vía y estado: corregido por portal (Accepted), ticket enviado con evidencia, o escalado al administrador/usuario, y sin cambios no confirmados.

## Pendiente de validar con una cuenta real
Solo salió de un webinar oficial, un video oficial sin pantalla y páginas de ayuda; confirma o corrige:
- Cómo se **fusionan** perfiles de writer duplicados en el Songwriter Hub (la web dice que se puede; no se vio el paso) y si basta con Catalog Builder + Request Update.
- Si **Request to update IPI** crea la corrección sin ticket aparte, y su plazo.
- Qué filas de la página *How do I edit my work* (writer/publisher existente, shares, conflictos, ISWC/idioma) son autoservicio y cuáles requieren a soporte (el texto no conservó la tabla).
- Si un Member Hub puede **cambiar shares de publisher en una obra propia** sin soporte, y qué pasa con regalías ya pagadas.
- Pantallas reales de **Overclaims Tool** (Amend Shares, Relinquish Shares, Upload Documents), **Bulk Registration** (subida) y **Catalog Transfer**; el formulario de **contact-us** (campos, adjuntos) y si da folio.
- Qué ve un usuario de Songwriter Hub frente a uno de Member Hub (el selector de hub).
- Cómo repetir una revisión masiva: el MCP audita por ISRC; no hay búsqueda de "todos los writers duplicados" sin título.
