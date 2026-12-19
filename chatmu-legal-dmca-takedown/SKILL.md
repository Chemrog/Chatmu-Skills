---
name: chatmu-legal-dmca-takedown
description: >
  Explica y prepara un aviso DMCA (notice-and-takedown) para pedir que quiten una
  canción o grabación usada sin permiso en una plataforma de EE. UU., o una
  contra-notificación si te bajaron algo por error: qué debe llevar, a quién
  enviarlo (agente designado), plazos y riesgos. Úsala SIEMPRE que el usuario
  diga "quiero que quiten mi canción de...", "me subieron mi música sin permiso",
  "DMCA", "takedown", "me bajaron mi video por copyright", "contra-notificación",
  aunque no diga "skill".
compatibility: claude.ai
category: legal
subcategory: contracts
shortDesc: >-
  Prepara un aviso o contra-aviso DMCA con los requisitos oficiales; el usuario firma y envía.
tags: [legal, dmca, takedown, copyright, notice-and-takedown, plataformas, us]
version: "1.0"
---

# Legal — DMCA: aviso de retiro y contra-notificación

> **Esto explica y prepara; no es asesoría legal.** Los requisitos salen de las páginas oficiales de la U.S. Copyright Office, leídas con Chrome el 5 dic 2026. **El aviso se firma «bajo pena de perjurio»**: lo firma y envía **el propio titular o su representante autorizado, nunca el agente**. Si el caso es serio, que lo vea un abogado.

## Reglas de oro
1. **El agente nunca firma, declara ni envía** un aviso o contra-aviso. Redacta el borrador y se lo muestra al usuario.
2. Confirma que el usuario es **titular de un derecho exclusivo** de la obra (o su agente autorizado) y de **cuál obra**: composición y grabación pueden tener titulares distintos.
3. Esto aplica a **plataformas sujetas a la ley de EE. UU.** Para otro país, cambian las reglas: no las inventes (ver `chatmu-legal-mapa-de-contratos`).
4. Antes de pedir un retiro, verifica que no haya **licencia** (p. ej. el contrato de distribución o una licencia de sync): retirar algo licenciado causa problemas.

## Qué dice la fuente oficial
Páginas: https://www.copyright.gov/512/ (Section 512), https://www.copyright.gov/dmca-directory/ (directorio de agentes), https://www.copyright.gov/title17/92chap5.html#512 (17 U.S.C. §512).
- El sistema **notice-and-takedown** permite al titular enviar un aviso a la plataforma (proveedor de servicios en línea) para que quite o bloquee el material infractor.
- Un aviso efectivo debe contener «substantially»: (i) firma física o electrónica del titular o agente autorizado; (ii) identificación de la **obra protegida** (o lista representativa si son varias en un sitio); (iii) identificación del **material infractor** y datos suficientes para ubicarlo (enlace); (iv) **datos de contacto** del titular o agente; (v) declaración de **buena fe** de que el uso no está autorizado por el titular, su agente ni la ley; (vi) declaración de que la información es exacta y, **bajo pena de perjurio**, de que quien envía está autorizado a actuar por el titular.
- Al recibir un aviso conforme, la plataforma debe **actuar con rapidez** para quitar o bloquear el acceso y **avisar al usuario** que lo subió.
- Si ese usuario cree que fue un error o una identificación equivocada, puede enviar una **contra-notificación**. Debe contener «substantially»: (i) firma; (ii) identificación del material retirado y dónde estaba; (iii) declaración **bajo pena de perjurio** de buena fe de que fue retirado por error o identificación equivocada; (iv) nombre, domicilio y teléfono, y la declaración de que acepta la **jurisdicción del tribunal federal** de su distrito (o, si vive fuera de EE. UU., de cualquier distrito donde se halle la plataforma) y de que aceptará notificaciones de quien envió el aviso.
- Tras una contra-notificación conforme, la plataforma debe **restaurar el material en no menos de 10 ni más de 14 días hábiles**, **salvo** que el remitente del aviso le informe que presentó una **demanda** contra el usuario.
- La oficina publica un **modelo de aviso** (https://www.copyright.gov/512/sample-notice.pdf) y un **modelo de contra-aviso** (https://www.copyright.gov/512/sample-counter-notice.pdf). No se abrieron aquí: úsalos como guía de campos, no copies texto.
- **A quién se envía:** al **agente designado** de la plataforma. La oficina mantiene un **directorio público** buscable: https://www.copyright.gov/dmca-directory/ (preguntas frecuentes: https://www.copyright.gov/dmca-directory/faq.html). Las plataformas deben publicar los datos del agente en su sitio y dárselos a la oficina.
- Para disputas más pequeñas existe el **Copyright Claims Board**: https://www.ccb.gov/ (no se leyó a fondo; la oficina lo menciona junto a la sección 512).

## Flujo para el usuario que quiere quitar algo
1. **Recolecta pruebas:** capturas, enlaces exactos (URL), fecha, y la obra original (título, ISRC/ISWC si hay, registro si existe).
2. **Identifica a la plataforma y su agente designado:** primero busca su **formulario propio de copyright** en su centro de ayuda (muchas plataformas lo tienen; **no verificado aquí**), si no, el agente en el directorio oficial.
3. **Redacta el borrador** con las seis partes de arriba, en texto propio. Muéstralo.
4. **El usuario lo firma y envía** (correo o formulario de la plataforma). Anota fecha y copia.
5. **Seguimiento:** la plataforma avisa al usuario infractor; puede haber contra-aviso. Si llega, el titular decide si **presenta demanda** (con abogado) o deja que se restaure el contenido (10–14 días hábiles).

## Flujo si te bajaron algo y crees que es un error
1. Revisa el motivo que dio la plataforma. ¿Tienes licencia, es obra propia, es uso permitido?
2. Evalúa con un abogado si es un caso de **fair use** u otra excepción: **no lo decidas tú ni el agente**. (La oficina tiene un Fair Use Index: https://www.copyright.gov/fair-use/.)
3. Si procede, la contra-notificación la **firma el propio usuario**, **aceptando jurisdicción de tribunal federal de EE. UU.** y **bajo pena de perjurio**. Explícale ese compromiso claramente antes de que firme.
4. Plazo de restauración: 10–14 días hábiles tras una contra-notificación conforme, salvo demanda.

## Señales de alerta
- Pedir retiro de algo que **sí está licenciado** (distribuidora, sync, colaboración sin split firmado: ver `chatmu-legal-split-sheet-reglas`).
- Avisos masivos generados sin revisar: la declaración es **bajo pena de perjurio**.
- Usar el aviso como arma contra una crítica o parodia sin analizar fair use.
- Datos de contacto personales: el aviso se entrega al infractor; valora usar un correo de contacto dedicado.

## Pendiente de validar
- Formularios y flujos propios de cada plataforma (YouTube, Meta, TikTok, SoundCloud…): no se verificaron.
- Consecuencias de avisos falsos (§512(f)) y detalles de fair use: no leídos aquí; requieren abogado.
- Modelos PDF oficiales y el Copyright Claims Board: no leídos a fondo.
- Equivalentes fuera de EE. UU. (México y otros).
