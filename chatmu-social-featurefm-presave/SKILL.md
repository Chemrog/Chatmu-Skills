---
name: chatmu-social-featurefm-presave
description: >
  Crea un link de pre-save para un lanzamiento en feature.fm (scan source,
  slug, fecha, zona horaria, tiendas) y lo deja verificado en el listado. Úsala
  SIEMPRE que pidan "crea el pre-save del nuevo single", "link de pre-venta",
  "pre-add para el lanzamiento", aunque no diga "skill".
compatibility: claude.ai
category: ops
subcategory: marketing
shortDesc: >-
  Crea un Pre-Save en feature.fm y lo verifica en el listado.
tags: [marketing, feature-fm, smartlink, fans, lanzamiento, presave]
version: "1.0"
---

# feature.fm — Crear un Pre-Save

> **Origen y alcance.** Rutas y etiquetas verificadas operando **una** cuenta real de feature.fm (2 dic 2026, consola en inglés, plan Marketer). Los planes cambian qué hay disponible: si aparece un paywall («Upgrade»), repórtalo y no sigas. El subdominio de los links es el de **tu** cuenta (`https://<tu-subdominio>.ffm.to/<slug>`). Lo marcado «(sin verificar)» no se probó.

## Resultado esperado
Un link `https://<tu-subdominio>.ffm.to/<slug>` de tipo Pre-Save, activo, con fecha y zona horaria correctas, visible en el listado.

## Reglas de oro
- Nunca inicies sesión ni escribas credenciales: si la consola pide login, pide al usuario que entre él (o `request_takeover` si tu herramienta lo ofrece).
- Solo lectura salvo pedido explícito. **Save / Activate publican algo visible para fans**: antes, resumen (artista, título, slug, fecha, tiendas) y «sí» explícito del usuario.
- No inventes URLs de tiendas, fechas ni links de artista: si falta un dato, pregunta.
- Los datos de una cuenta de label/agencia son compartidos entre artistas: opera solo sobre el artista pedido.

## Antes de empezar (pídelo si falta)
- Artista y su `artistId` (sale en `/artists`).
- **Scan Source**: URL de Spotify/Apple Music del lanzamiento, o su **UPC/ISRC**. Sin esto el link no se convierte en Smart Link el día del release (aviso en pantalla).
- **Slug** (máx. 48 caracteres) y fecha/hora de salida **con zona horaria**.
- Tipo: Global Release, Local Release o PRO.
- ¿Future Save activado? ¿Fan Notifications?
- Tiendas a incluir y, si aplica, URL posterior al pre-save por tienda.

## Pasos (verificados hasta Cancel; **Activate sin verificar**)
1. Abre `/smartlinks?artistId=<artistId>`.
2. Clic en `button.floating-button` → modal «Start Marketing Your Music».
3. Pulsa el `Create` de la tarjeta **Pre-Save Link**. El modal tiene varios `Create` sin nombre accesible: busca el elemento hoja con texto exacto `Create` cuyo ancestro (hasta 6 niveles, texto < 400 caracteres) contenga «Pre-Save Link». Se abre `manage.feature.fm/manage/<artistId>/smartlink/<id>`.
4. Paso **Configure** («Pre-Save Smart Link Setup»):
   - **Scan Source**: pega la URL o el UPC/ISRC.
   - **Link URL**: `https://<tu-subdominio>.ffm.to/` + slug (contador `n / 48`).
   - **Release Type**: Global / Local / PRO.
   - **Release Time** + **Time Zone**.
   - Checks **Enable Future Save** y **Enable Fan Notifications**, según lo pedido.
   - **Music Services**: activa tiendas con **Add Store**; cada una tiene Pre-Save/Pre-Add, `AUTOSCAN ON` y **Post Pre-Save Destination** (opcional).
5. **Pide aprobación** con el resumen. **Next** avanza por Settings · Appearance · Social · Sharing · Routing · Notifications · Advanced y **Activate** publica el link.
6. Tras Activate, vuelve a `/smartlinks?artistId=<artistId>`, confirma el registro nuevo (título, URL, estado) y abre la URL pública para ver la página.

## Errores conocidos
- El modal no es `[role=dialog]`: busca el texto en el body.
- Si el editor se abrió por error, sal con **Cancel**: el listado no cambia (verificado).
- **Un borrador no es un link activo**: no lo reportes como creado hasta verlo en el listado.
- Si sale un paywall («Upgrade») por One-Click Pre-Save, repórtalo y no continúes.

## Pendiente de validar con otra cuenta
El botón **Activate** y las pestañas Settings → Advanced (no se recorrieron hasta el final); comportamiento el día del release.
