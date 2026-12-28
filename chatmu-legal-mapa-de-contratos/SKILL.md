---
name: chatmu-legal-mapa-de-contratos
description: >
  Orienta sobre qué contrato o documento necesita cada situación de la industria
  musical (split sheet, licencia, cesión, sello, distribución, edición,
  management, productor, sesión, NDA, sample, sync) y explica los términos
  básicos en español. Úsala SIEMPRE que el usuario diga "¿qué contrato necesito
  para...?", "qué firmo si...", "explícame qué es una licencia/cesión/split",
  "qué significa esta palabra del contrato", aunque no diga "skill".
compatibility: claude.ai
category: legal
subcategory: contracts
shortDesc: >-
  Mapa de contratos musicales: qué documento va con cada situación, más glosario.
tags: [legal, contratos, glosario, mapa, derechos, mexico]
version: "1.0"
---

# Legal — Mapa de contratos y glosario

> **Esto explica y compara; no es asesoría legal.** Las reglas de abajo salen de leyes y guías públicas citadas con su enlace (consultadas el 5 dic 2026). Las leyes cambian y cada contrato tiene detalles: para firmar algo importante, que lo revise un abogado de la jurisdicción que aplique.

## Reglas de oro
1. **Jurisdicción primero.** Pregunta dónde vive cada parte, dónde se explotará la obra y qué ley rige el contrato. Si falta, di qué cambia en México y en EE. UU. y pide confirmar. Nunca digas «es igual que en EE. UU.» ni al revés.
2. **Hechos con fuente.** Cada regla legal va con artículo y enlace. Lo no verificado se dice como «no verificado»; no rellenes con memoria.
3. **No decidas por el usuario.** Presenta opciones y consecuencias; las decisiones de negocio y las firmas son suyas.
4. **Escrito y firmado.** Recomienda siempre dejar por escrito lo acordado, aunque la ley no lo exija en todos los casos.
5. **Para redactar el documento** usa `chatmu-contracts`; para revisarlo cláusula por cláusula, `chatmu-contract-drafting`.

## Cómo usar este mapa
1. Pregunta la situación en una frase (qué se hace, con quién, para qué uso, dónde).
2. Busca la fila en la tabla, explica el documento y **enlaza la skill** que profundiza.
3. Antes de recomendar, pregunta: ¿hay dinero involucrado?, ¿hay obras que ya existen o serán futuras?, ¿cuánto durará?, ¿en qué territorio?

## Situación → documento
| Situación | Documento típico | Profundiza |
|---|---|---|
| Dos o más personas crearon una canción | Split sheet / acuerdo de coautoría | `chatmu-legal-split-sheet-reglas`, `chatmu-contracts` |
| Dejar que alguien use una obra o grabación, conservando la titularidad | **Licencia** (exclusiva o no exclusiva) | `chatmu-legal-licencia-exclusiva-vs-no-exclusiva` |
| Traspasar los derechos patrimoniales a otro | **Cesión** (transmisión) | `chatmu-legal-cesion-vs-licencia` |
| Recuperar derechos que cediste | Reversión / terminación / rescisión | `chatmu-legal-reversion-y-terminacion` |
| Pagar a alguien por crear algo para ti (jingle, beat, arreglo) | Obra por encargo / work for hire | `chatmu-contracts` (México y EE. UU. se parecen poco: ver nota en la skill de cesión) |
| Contrato entre un sello y un artista | Contrato discográfico (de grabación) | `chatmu-contracts` (contrato 8) |
| Contrato con una distribuidora | Contrato de distribución | próximas skills del plan legal (bloque B) |
| Contrato con un editor | Edición / administración de publishing | bloque B |
| Un productor trabaja tu disco | Acuerdo de productor | `chatmu-contracts` |
| Alguien te representa | Management / booking | `chatmu-contracts` |
| Usar tu canción en video, serie o anuncio | Licencia de sincronización y de master | `chatmu-sync-licensing` |
| Un músico graba en tu sesión | Acuerdo/renuncia de músico de sesión | bloque B |
| Cuidar información antes de una negociación | NDA | bloque B |

## Glosario básico (explicado en llano)
- **Derechos patrimoniales:** los que permiten explotar la obra y cobrar por ella (copiar, distribuir, comunicar al público…). Se pueden ceder o licenciar.
- **Derechos morales:** reconocimiento como autor y respeto a la obra. En México son perpetuos, inalienables e irrenunciables (LFDA arts. 18-19).
- **Cesión (transmisión):** el titular transfiere derechos patrimoniales a otra persona.
- **Licencia:** el titular **autoriza un uso** sin transferir la titularidad.
- **Exclusiva / no exclusiva:** exclusiva = solo el licenciatario puede usar en lo pactado; no exclusiva = el titular puede dar la misma licencia a otros.
- **Obra vs fonograma:** la composición (letra y música) y la grabación (master) son derechos distintos con titulares que pueden ser distintos.
- **Split / reparto:** el porcentaje de la autoría (o de los ingresos) que corresponde a cada persona.
- **IPI, ISWC, ISRC:** identificadores del autor/compositor (IPI), de la obra (ISWC) y de la grabación (ISRC).
- **Anticipo (advance):** dinero adelantado que normalmente se recupera de las regalías futuras.
- **Territorio y plazo:** dónde y por cuánto tiempo vale el permiso.
- **Reversión:** que los derechos regresen al autor (por plazo, rescisión o terminación).

## Qué llevar al abogado
Resumen de la situación, partes, obras (títulos, ISWC/ISRC si existen), qué se quiere ceder o licenciar, plazo, territorio, dinero y borradores previos.

## Pendiente de validar
Revisión por un abogado de México y de EE. UU. antes de publicar; las tablas del bloque B se completan cuando existan esas skills.
