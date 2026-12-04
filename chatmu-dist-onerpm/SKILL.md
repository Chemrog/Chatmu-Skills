---
name: chatmu-dist-onerpm
description: >
  Distribuye un lanzamiento (single, EP o álbum) en ONErpm usando el navegador
  del propio artista con la extensión Chatmu Browser. Úsala SIEMPRE que el
  usuario pida "subir mi canción a ONErpm", "distribuir en ONErpm", "lanzar
  mi sencillo", "publicar mi EP", "subir el master", o cuando ya tenga cuenta en
  ONErpm y quiera hacer el release sin llenar formularios a mano, aunque no
  mencione la palabra "skill".
compatibility: claude.ai
category: ops
subcategory: distribution
shortDesc: >-
  Sube y publica un release en ONErpm con el navegador del artista.
tags: [distribution, release, upload, distributor, spotify, apple-music, dsp, distribuir, lanzamiento, onerpm, global]
version: "1.1"
---

# ONErpm — Distribución de un lanzamiento

**Tipo:** both · **Región:** global (fuerte en LatAm y Brasil) · **API:** none · **Riesgo ToS:** medium

- Web: https://onerpm.com
- Login: https://onerpm.com/login (el botón del sitio se llama "Conectar"/"Connect")
- Panel: https://dashboard.onerpm.com
- **Formulario de subida: https://dashboard.onerpm.com/distribution-tools/my-catalog/upload-music** (visto en la barra de direcciones de 4 videos; sin sesión pedirá login)
- Precio/plan: no prometas nada. Un tutorial de nov 2026 terminó un envío sin que le pidieran dinero y dice no saber si a cuentas nuevas les cobran; otro dice que las tiendas no tenían costo en su cuenta. Si aparece un cobro, **detente** (ver Troubleshooting).
- Notas: Fuerte en LatAm.
- Perfil de flujo: self_serve_upload
- Auth detectado: password+otp (un tutorial: tras usuario y contraseña llega un código al correo)
- URL final de login: https://onerpm.com/wp-login.php
- Verificación: URL del formulario confirmada en 4 tutoriales (ago-nov 2026); login sin probar.

## Estado del flujo (léelo antes de actuar)

La sección **Flujo** sale de **4 tutoriales de 2026 de canales distintos**, vistos por audio y por capturas.
**Es de tutorial, sin probar con una cuenta propia.** Si la pantalla real no coincide, **manda la pantalla**
(`browser_screenshot` + `browser_read`) y sigue lo que ves, no esta página.

Fuentes (fecha real = la que muestra el reloj/calendario del video o el formulario, no solo la de subida a YouTube):
1. Extrato da Música, *Como distribuir um single… ONErpm 2026* (portugués), subido 2026-09-09, **grabado 2026-07-26** (reloj del PC en la captura) — https://www.youtube.com/watch?v=o4fS0duZxVs
2. Aleksandre Ricardo, *Subir single ONErpm atualizado 2026* (portugués), subido 2026-09-14, **grabado 2026-09-07** (calendario de Windows) — https://www.youtube.com/watch?v=3HhuZGzJvQw
3. Vibe Distro, *How to upload and distribute your singles, using OneRpm* (inglés, grabado desde un celular), subido 2026-09-26; sin fecha en pantalla, la fecha de lanzamiento por defecto del formulario (10/1/2026, ≥21 días) lo sitúa en sep 2026 — https://www.youtube.com/watch?v=ilQm75P4X2s
4. Volta Records, *¿ONErpm sigue siendo gratis? Cómo subir tu canción hoy* (español), subido 2026-11-24; fecha de lanzamiento elegida 12/15/2026 con regla de 21 días, así que es de nov 2026 — https://www.youtube.com/watch?v=REchORuFIPU

**✓** = la etiqueta se vio en una captura del video. Sin ✓ = solo se dijo en el audio: confírmala en pantalla.

**Idioma de la interfaz:** el panel tiene selector de idioma arriba a la derecha (se vio `Português` y `Español`; el tutorial 1 pide
ponerlo en portugués para que los nombres del menú sean los del video). **Las pantallas mezclan idiomas** (por ejemplo, en
portugués salen en inglés "AI-Assisted Materials" y "Add producers & engineering"). Busca por significado, no por la palabra exacta.
Etiquetas abajo: portugués / inglés / español según el video donde se vieron.

## Regla de oro

Trabajas **en la sesión del propio artista**, con su permiso, **un release a la vez**.
Nunca tipos contraseñas, códigos del correo ni datos de tarjeta. Nunca haces acciones masivas.
Cada clic que envíe, guarde, publique o pague **espera el Allow del usuario** en
la página (salvo que haya activado "Let the agent decide"). Si el usuario no está
presente para dar Allow, detente y pídeselo.

Además, en ONErpm:
- **Nunca actives un extra de pago ni de marketing** (Amplifier, pitching a playlists, arte promocional…) sin que el usuario lo pida con nombre. No vimos qué cuestan ni si son de pago.
- **Las declaraciones del artista** (derechos sobre audio y portada, uso de IA, contenido explícito) no las decides tú: léeselas y confirma con el usuario.
- **La pregunta de IA se responde con la verdad** (ver paso 5). Si dudas, pregunta.
- **Después de "Distribuir álbum" no se puede editar** (la página lo avisa ✓ en la vista previa): por eso la revisión humana es obligatoria.

## Pre-flight (antes de abrir el navegador)

1. `browser_status`. Si no está conectado: dile "Conecta Chatmu Browser en Chrome
   (icono → Connect this browser)" y espera. No sigas sin navegador.
2. Reúne del usuario o del catálogo de Chatmu:
   - Artista principal (nombre exacto). Si ya tiene perfil en Spotify, Deezer o Apple Music, hay que **vincularlo** en el paso 2 para no duplicar el perfil.
   - Tipo: single, EP o álbum. En **single**, el título del release y el de la pista deben ser **idénticos** (3 tutoriales coinciden: 1, 4 y la pantalla del 3).
   - Género principal y secundario (listas desplegables con muchas opciones), idioma del título y de las pistas.
   - Fecha de lanzamiento: la página pide **al menos 21 días en el futuro** ✓ (portugués e inglés, 3 videos). La skill anterior decía 14; **es 21**.
   - Sello (texto; un tutorial pone el nombre del artista si es independiente ✓ "Se você é um artista independente, pode usar o seu nome artístico como label"), año y titular de © y ℗.
   - UPC (opcional: si no hay, ONErpm lo genera ✓) e ISRC (opcional ✓; si no hay, lo asigna; **si la canción ya salió antes, usa su ISRC existente**).
   - Créditos: productor, compositores **con nombre completo real** (no artístico), músicos con su instrumento. Un tutorial cree que usar nombre artístico en compositor puede provocar rechazo (un tutorial).
   - Letra (opcional), explicit sí/no, instrumental sí/no, **y si hay IA en música, voz o letra**.
   - Audio **WAV** (un tutorial dice que acepta solo WAV o FLAC, y el otro pide WAV; usa WAV). Sin acentos ni caracteres raros en el nombre del archivo (un tutorial: un nombre con símbolos dio error al subir).
   - Portada cuadrada **3000×3000 px, JPG o PNG** (dos tutoriales, por audio); un tutorial agrega tope de **35 MB** y que medidas como 2099×3005 se rechazan. Un tercero dice que la portada con mucho texto encima se rechaza (un tutorial).
3. Verifica que audio y portada tengan **URL pública HTTPS en el almacenamiento de Chatmu**
   (`data.chatmu.io`, `*.chatmu.io` o R2) para `browser_upload`.

> **`browser_upload` ya no tiene tope de 10 MB.** Con Chatmu Browser 0.1.6 o más reciente, la
> extensión descarga el archivo y lo pasa a la página por partes, así que un WAV master grande
> sube bien **si está en el almacenamiento de Chatmu** (`data.chatmu.io`, `*.chatmu.io` o R2). Si el
> archivo está solo en el disco del usuario, primero hay que subirlo a Chatmu (Chatmu Desktop lo hace
> solo; en la web, el usuario lo adjunta al chat y usas esa URL). Si la extensión es anterior, pide
> al usuario que arrastre el WAV al campo y sigues con el resto.

### Perfil: autoservicio

El artista sube su propio release. Sigue el flujo tal cual; si la pantalla cambia, prioriza las etiquetas visibles.

**Login:** correo y contraseña y luego un **código por correo** (un tutorial). El usuario entra y escribe el código; el agente nunca.

## Flujo

El proceso es un **asistente de 5 pasos** con una barra arriba que marca cada paso con una palomita verde ✓ cuando está completo:
`INFORMAÇÕES DO ÁLBUM` / `UPLOAD DE FAIXA` / `CAPA` / `PREFERÊNCIAS DE DISTRIBUIÇÃO` / `PRÉVIA/DISTRIBUIR`
(en inglés `ALBUM INFO` / `TRACK UPLOAD` / `ALBUM ART` / `DISTRIBUTION PREFERENCES` / `PREVIEW/DISTRIBUTE`; en español
`INFORMACIÓN DEL ÁLBUM` / `SUBIR LA PISTA` / `CARÁTULA` / `PREFERENCIAS DE DISTRIBUCIÓN` / `VISTA/DISTRIBUIR` ✓).
Un **triángulo rojo** en un paso significa que falta algo y no puedes seguir ✓. Usa `browser_screenshot` en cada paso.

### 1. Permisos y apertura
1. `browser_allow_sites` con `["https://onerpm.com", "https://dashboard.onerpm.com"]`. Pide al usuario que apruebe en Chrome.
2. `browser_open` en `https://dashboard.onerpm.com/distribution-tools/my-catalog/upload-music`.

### 2. Detectar sesión (sin tocar contraseñas)
1. `browser_read`. Si aparece login, un campo de contraseña o el código de verificación: **DETENTE**.
   Dile: "Inicia sesión tú en ONErpm (te mandan un código al correo); cuando estés dentro, dime 'listo' y sigo."
2. Al confirmar, vuelve a abrir la URL del formulario. Otra ruta (menú lateral): `Ferramentas de Distribuição` → `Meu Catálogo` → `Gerenciar música` → botón naranja **`UPLOAD MÚSICA`** ✓
   (en el tutorial 2 el menú también tiene `Subir música` ✓; en español, "Nuevo lanzamiento" según el audio del tutorial 4).

### 3. Paso 1: Información del álbum
Pantalla "Metadados"/"Metadata" ✓ con el aviso "Todos os campos não indicados como opcionais são obrigatórios" ✓.
- **Título do álbum, single ou EP / Title of an Album, Single or EP** ✓ (en un single, el nombre exacto de la canción).
- **Vários artistas / Various Artists** ✓ casilla: solo si el álbum tiene **5 o más artistas principales distintos** ✓. No la marques por tener un feat.
- **Nome do artista, duo ou banda/grupo** ✓ (en español **Artista principal o nombre de la banda** ✓): lista desplegable con buscador; si no sale, enlace **`Incluir Novo`** ✓.
  Al crear uno abre el cuadro **"Adicionar Nome De Artista"** ✓ con **Nome do artista**, **Tipo de artista** (`Solo` / `Dupla` / `Banda/Conjunto` ✓) y botón **`BUSCAR`** ✓.
  Muestra perfiles encontrados en **Spotify, Deezer y Apple Music** ✓ ("Selecione seu perfil"). **Elige el perfil del artista si ya existe**; si ninguno es suyo, la opción **"Não é meu perfil"**
  (según el cuadro, así se genera un nuevo perfil ✓). Botones: `CONFIRME AS SELEÇÕES`, `RECOMEÇAR`, `CANCELAR` ✓. Hacerlo mal duplica el perfil en las tiendas (dos tutoriales).
- **Artistas, duos ou bandas adicionais** ✓: para más artistas o un feat, con un selector de **función** (los tutoriales usaron `Performer` y "participación"). Aviso de la página ✓: solo artistas, no productores ni sellos como artista en ninguna función. Un tutorial prefirió "participación/performer" antes que crear una "dupla" para no abrir un perfil nuevo.
- **Gênero principal / Primary genre** ✓ y **Gênero secundário** ✓ (listas; el secundario tiene buscador ✓).
- **Língua / Idioma (del título del álbum y de las pistas)** ✓ (se vio `Portuguese`, `Spanish or Castilian`).
- **Label & copyright / Sello y copyright** ✓: **Label / Sello** ✓ (texto), **Copyright date of recording** ✓ (en la captura, año + titular, p. ej. "2024 NOMBRE"; también ℗). **Un tutorial** dice que el año se puede poner distinto al actual si la canción ya salió antes.
- **Bar Code (UPC) / "I have my own UPC"** ✓: casilla; sin marcar, la página dice "If you don't have a Bar Code (UPC) we will generate one for you" ✓. Un UPC inválido da error al avanzar (un tutorial).
- Botón para avanzar: **`UPLOAD DE FAIXA`** (en la parte baja derecha ✓ en las capturas de los pasos siguientes).

### 4. Paso 2: Upload de faixa
Pantalla "Upload De Faixa" con botón naranja **`ADICIONAR FAIXA`** ✓ (en un tutorial ese botón aparece también arriba a la derecha como triángulo de subida).
Por cada pista:
- **Archivo de audio:** `browser_upload` del WAV. Espera a que aparezca la duración (p. ej. "05:07") ✓; si no aparece, la pista no subió: bórrala con la **X** y vuelve a subirla (un tutorial; en el suyo falló una vez).
- **Title (200 characters max.)** ✓ y casilla **"Mark as alternative version of the original release"** ✓ (déjala sin marcar salvo versión alternativa, como una versión en vivo).
- **Album Level Artists** ✓ (los artistas del paso anterior aparecen).
- **Add producers & engineering** ✓: nombre (lista o `Incluir Novo`) + **Selecione a Função** (p. ej. productor, ingeniero de mezcla/mastering, según los tutoriales). Un tutorial dice que sin productor la pista no pasa.
- **Inserir compositores** ✓: **nombre completo real** de cada compositor/letrista; si son miembros de un dúo o banda deben ir **individualmente** ✓ (texto de la página).
- **Incluir Músicos** ✓: nombre + **Select an Instrument** ✓ (lista larga en inglés con buscador, p. ej. "Electric Guitar", "Background Vocals" ✓).
- **AI-Assisted Materials** ✓: ver paso 5.
- **Informações da letra:** casilla **`Faixa Instrumental`** ✓ (con "?" de ayuda), **Idioma da faixa** ✓, **Letra (opcional)** ✓ (un verso por línea, estrofas separadas por dos espacios ✓). Un tutorial prefiere no pegar la letra para evitar problemas.
- **Contenido explícito** ✓ (select "…conteúdo impróprio para menores", "Selecione uma opção"): responde con la verdad.
- **ISRC (opcional)** ✓: vacío si no hay; el existente si ya salió.
- Botón de guardar la pista (ícono de guardado/**Salvar**): hasta guardar, la pista no queda lista.
Cuando termines, la pista aparece con número, **Artista**, **Nome do arquivo** y duración, con íconos de reproducir, editar, resubir y borrar ✓.

### 5. La pregunta de IA (sé honesto)
Sección **"AI-Assisted Materials"** ✓. Texto de la página ✓: "Choose the option that most accurately reflects the creative process used to produce this track. Incorrect declarations may result in review delays or future restrictions depending on DSP policies." Hay un enlace **"Learn more about AI usage classification"** ✓.
Es un desplegable ("Selecione uma opção"). Opción vista ✓: **`Human Created, No AI`**. **Las demás opciones no se vieron**: ábrelo, lee la lista y elige la que describe de verdad cómo se hizo. **Nunca elijas "sin IA" para ahorrar pasos.** Si el usuario no sabe, pregúntale.
Un tutorial afirma que ONErpm acepta música con IA si hay alta participación humana y que lo 100 % máquina puede distribuirse sin monetizar (opinión de un tutorial, sin verificar).

### 6. Paso 3: Capa (portada)
Paso **`CAPA`** / `ALBUM ART` / `CARÁTULA` ✓. Un tutorial usa un botón para buscar el archivo; la página valida la imagen y avisa si no cumple (3000×3000, JPG/PNG).
`browser_upload` de la portada. **No se vio la pantalla del paso** en detalle: confirma el botón con captura. Si falla, la página no deja avanzar (la marca con triángulo rojo).

### 7. Paso 4: Preferências de distribuição
- **Selecione o território / Select Territory / Escoja el territorio** ✓: por defecto **`Mundo`/`World`/`Todo el mundo`** ✓ (con "+" para detallar).
- Texto de la página ✓: fecha **al menos 21 días** en el futuro; hora de lanzamiento disponible desde las 0h de cada territorio; **Apple no permite hora marcada** (0h por país) ✓.
- **Data de lançamento / Release Date** ✓ (formato mes/día/año en la captura, p. ej. 8/14/2026). Casilla ✓ **"Clique aqui caso esta faixa ou álbum já tenha sido lançado anteriormente"** / "My release date is different than original release date": úsala si ya salió antes.
- **Horário do lançamento (opcional)** y **Fuso horário (opcional)** ✓.
- **Pré-venda / Pre-order** ✓ y **"Sem preview durante a pré-venda"/No previews during pre-order** ✓: en las capturas aparecen marcadas por defecto; **pregunta al usuario** si quiere pre-venta.
- **Select Pricing / Pricing instructions** ✓ (valor visto: `Custom`): déjalo como viene salvo petición.
- **Clipes curtos de áudio para TikTok e ringtone** ✓: puedes mover una barra para elegir el trecho de **30 segundos** (a TikTok se manda **1 minuto**, según el texto ✓). Por defecto lo elige el sistema (dos tutoriales lo dejaron así). Si el usuario quiere el fragmento fuerte, ayúdalo a moverlo.
- **Faixas para download gratuito (somente em nosso site)** ✓: opcional, hasta 3 pistas. Déjalo vacío salvo petición.
- **Distribuições (tiendas)** ✓: "Todas as lojas são selecionadas por padrão" ✓; se puede desmarcar tienda por tienda. Pregunta al usuario si quiere quitar alguna (un tutorial dejó todas; otro quitó las de la parte baja de la lista).

### 8. Paso 5: Prévia/Distribuir y envío
1. **"Preview Do Álbum"** ✓: portada, título "- Single", artistas, pistas (con botón de reproducir para oír la pista), © y ℗ ✓, sello, géneros y fecha. Texto ✓: "Você não poderá fazer alterações depois que seu álbum for distribuído". Escucha la pista (la completa) antes de enviar.
2. **Revisión humana (obligatoria):** `browser_screenshot` + `browser_read`. Verifica que las cuatro palomitas anteriores estén en verde. Resume al usuario en 5 líneas: título, artistas, pistas, fecha, tiendas, y declaración de IA elegida.
3. Pregunta "¿Lo envío así?" y espera un sí explícito.
4. **Botón `DISTRIBUIR ÁLBUM` / `DISTRIBUTE ALBUM`** ✓ = el envío. Avisa antes: "Voy a enviar el release; te va a pedir Allow en la página." Si dice que no, no reintentes.
5. Sale el cuadro **"Sucesso!"** ✓ con tiempos de entrega por tienda: Apple Music/iTunes, YouTube Music, Instagram, Deezer y TikTok hasta 2 días hábiles; Spotify 5 días hábiles; Amazon y Tidal 6 días hábiles; otras tiendas hasta 4 semanas ✓. Cierra el cuadro con la X.

### 9. Cierre
- La página del álbum queda con la insignia **`INCOMPLETO`** y el aviso "Seu álbum está incompleto…" ✓: es normal, falta la aprobación de ONErpm. En el catálogo (`Gerenciar música`) aparece **`PENDENTE`** ✓ y, al revisarlo ONErpm, **`APROVADO`** y luego **`DISTRIBUÍDO`** ✓.
- Reporta: título, artista, fecha de lanzamiento y "enviado a ONErpm (pendiente de aprobación)". Si ves un ID en la URL (`…/manage-music/<número>`), cítalo.
- Qué sigue: ONErpm revisa; si ve un problema lo rechaza o lo deja abierto para corregir (los motivos llegan por correo o como mensaje en la página). Si lo deja cancelado, hay que abrir un **ticket de soporte** pidiendo reabrir la edición (un tutorial). Recomienda enviar con **al menos 2 semanas** de margen (un tutorial; la página exige 21 días).
- Recuérdale revisar el correo.

## Opciones de la página del álbum (no activar sin petición expresa)

Tras enviar, la página del álbum muestra ✓: **Criar Divisão De Royalties** (splits), **Editar Álbum**, **Arquivar Álbum**, **Activate Amplifier**, **Obter Smart Link**, **Pitching para Playlists**, **Arte Promocional**.
No vimos qué hace cada una por dentro ni si tiene costo: no las uses sin que el usuario lo pida.

| Opción | Estado |
|---|---|
| Activate Amplifier | Marketing; costo no visto. No activar. |
| Pitching para Playlists | No visto por dentro. No activar. |
| Arte Promocional | No visto por dentro. |
| Divisão de Royalties | Splits entre colaboradores: pantalla no vista; los porcentajes deberían sumar 100 (Pendiente de validar). |

## Troubleshooting
- **La página cambió:** vuelve a `browser_read` y `browser_screenshot`; no uses refs viejos.
- **Triángulo rojo en un paso:** falta algo (p. ej. la portada); completa ese paso. Un tutorial recomienda mirar la barra de pasos antes de seguir: todos con palomita verde.
- **La pista no sube / no sale la duración:** bórrala con la X y vuelve a subirla; renombra el archivo sin acentos ni símbolos (un tutorial).
- **El WAV no sube:** confirma que la URL esté en el almacenamiento de Chatmu (`data.chatmu.io`, `*.chatmu.io` o R2) y que Chatmu Browser sea 0.1.6 o más reciente; si es anterior o el archivo solo está en el disco del usuario, que lo arrastre él al campo y tú continúas.
- **Portada rechazada:** revisa que sea cuadrada 3000×3000, JPG o PNG, y sin exceso de texto (un tutorial).
- **UPC inválido:** déjalo vacío; ONErpm lo genera.
- **Perfil duplicado de artista:** pasa por el cuadro "Adicionar Nome De Artista" y elige el perfil correcto o "Não é meu perfil".
- **Etiquetas en otro idioma:** cambia el selector de idioma de arriba a la derecha o busca por significado.
- **Rechazo de ONErpm:** lee el mensaje exacto; corrige solo ese campo (típico: nombres de compositor, créditos, portada). Si quedó cancelado, ticket de soporte.
- **Sesión expirada:** vuelve al paso 2.
- **Pago/checkout:** si hay que pagar, **detente** y deja que el usuario pague. Nunca ingreses tarjetas.

## Éxito
El álbum aparece en `Gerenciar música` con estado `PENDENTE` y, tras la revisión, `APROVADO`/`DISTRIBUÍDO`.
Si ONErpm manda correo de confirmación, recuérdale revisarlo.

## Pendiente de validar con una cuenta real
Esto salió solo de tutoriales. Cuando alguien con cuenta corra el flujo con Chatmu Browser, confirma o corrige:
- Las **demás opciones** del desplegable "AI-Assisted Materials" (solo se vio "Human Created, No AI") y qué exige cada una.
- La pantalla del paso **Capa** (botón exacto, validaciones y mensajes de error), no se vio.
- Casillas y botones del paso de pistas que se vieron solo parcialmente: **explicit**, botón de guardar y selector de funciones de productor.
- Qué pasa con el **cobro**: si ONErpm cobra a cuentas nuevas o por qué rutas (un tutorial dice que no le pidió nada).
- Si aceptan **FLAC** además de WAV (un tutorial sí, otro solo WAV) y el tope de 35 MB de portada (un tutorial).
- Splits (Divisão de Royalties), Smart Link, Amplifier y pitching: pantallas y costos.
- Que el valor por defecto de **Pre-order** salga marcado en una cuenta propia.
- La regla "single: título del álbum = título de la pista" en cuenta propia, y si el nombre de compositor debe ser legal completo.
