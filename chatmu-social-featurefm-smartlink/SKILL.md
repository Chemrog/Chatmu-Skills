---
name: chatmu-social-featurefm-smartlink
description: >
  Crea el Smart Link de una canción o álbum ya publicado en feature.fm, desde
  el scan de la URL/UPC hasta el link final con las tiendas correctas. Úsala
  SIEMPRE que el lanzamiento ya esté en tiendas y pidan "haz el smart link de
  esta canción", "un link para todas las plataformas", aunque no diga "skill".
compatibility: claude.ai
category: ops
subcategory: marketing
shortDesc: >-
  Smart Link de un lanzamiento ya publicado en feature.fm.
tags: [marketing, feature-fm, smartlink, fans, lanzamiento]
version: "1.0"
---

# feature.fm — Music Smart Link de un lanzamiento

> **Origen y alcance.** Rutas y etiquetas verificadas operando **una** cuenta real de feature.fm (2 dic 2026, consola en inglés, plan Marketer). Los planes cambian qué hay disponible: si aparece un paywall («Upgrade»), repórtalo y no sigas. El subdominio de los links es el de **tu** cuenta (`https://<tu-subdominio>.ffm.to/<slug>`). Lo marcado «(sin verificar)» no se probó.

## Resultado esperado
Un link `<tu-subdominio>.ffm.to/<slug>` que lleva a cada fan a su plataforma, con las tiendas correctas, verificado en el listado.

## Reglas de oro
- Nunca inicies sesión ni escribas credenciales: si la consola pide login, pide al usuario que entre él (o `request_takeover` si tu herramienta lo ofrece).
- Solo lectura salvo pedido explícito. **Save / Activate publican algo visible para fans**: antes, resumen (artista, título, slug, fecha, tiendas) y «sí» explícito del usuario.
- No inventes URLs de tiendas, fechas ni links de artista: si falta un dato, pregunta.
- Los datos de una cuenta de label/agencia son compartidos entre artistas: opera solo sobre el artista pedido.

## Antes de empezar
- Artista y `artistId`.
- URL de Spotify/Apple Music del lanzamiento, o **UPC/ISRC** (el scan lo usa para encontrar el release en todas las tiendas).
- **Slug** deseado, y si portada/título vienen del DSP o se ponen a mano.

## Pasos (el paso 1 está verificado; el resto sigue la ayuda oficial)
1. `/smartlinks?artistId=<artistId>` → `button.floating-button` → tarjeta **Music Smart Link** → su `Create` (hoja con texto exacto `Create` cuyo ancestro contenga «Music Smart Link»).
2. Paso 1 **«Release Link Creation — Let's Find Your Music»**: pega la URL o el UPC/ISRC. Alternativa: **«Skip and set up manually»**.
3. Servicios: activa tiendas con **Search Store / Add Store**; quita con la **X**. Si el match falla, la URL queda vacía y `AUTOSCAN ON` sigue buscando.
4. **Link settings**: Link URL (slug corto y descriptivo), Page Layout (Basic o Advanced), Image, Title, Description, Preview Source, Stores Order.
5. Opcional: iconos y tarjetas sociales; Advanced settings (píxeles de Facebook/Google, afiliados Amazon/Apple, Google Analytics, ToS/privacidad propias).
6. **Save publica el link**: pide aprobación con el resumen.
7. Verifica en `/smartlinks?artistId=<artistId>` (estado **Released**) y con **Get Link**; abre la URL para ver la página.

## Errores conocidos
- El editor carga vacío un momento: espera el texto «Release Link Creation» o «Let's Find Your Music».
- `Create` sin nombre accesible: usa el patrón de ancestro, no `text('Create')` a secas.
- Si el título/portada no vienen del scan, no los inventes: pídelos.
- Si te equivocaste de música, no edites a ciegas: la ayuda oficial tiene un artículo de «wrong music» y el flujo de borrado; pide aprobación.
- **Cancel/Back** durante el mapeo no crea nada (verificado).

## Pendiente de validar con otra cuenta
Pasos 3–7 (solo se verificó hasta el scan); Page Layout Advanced; píxeles y afiliados.
