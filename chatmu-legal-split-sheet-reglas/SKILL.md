---
name: chatmu-legal-split-sheet-reglas
description: >
  Explica cómo repartir y documentar la coautoría de una canción: reglas por
  defecto de las sociedades de gestión cuando no hay acuerdo, campos que debe
  llevar un split sheet, errores comunes y cómo inscribirlo (México). Úsala
  SIEMPRE que pregunten "cómo hago un split sheet", "qué porcentaje le toca a
  cada uno", "no firmamos nada y ahora hay pleito", "letrista vs compositor vs
  productor", aunque no diga "skill". Para generar el documento usa
  chatmu-contracts.
compatibility: claude.ai
category: legal
subcategory: contracts
shortDesc: >-
  Reglas y checklist para repartir y documentar la coautoría (split sheet).
tags: [legal, split-sheet, coautoria, autoria, regalias, mexico]
version: "1.0"
---

# Legal — Reglas de split sheet y coautoría

> **Esto explica y compara; no es asesoría legal.** Las reglas de abajo salen de leyes y guías públicas citadas con su enlace (consultadas el 5 dic 2026). Las leyes cambian y cada contrato tiene detalles: para firmar algo importante, que lo revise un abogado de la jurisdicción que aplique.

## Reglas de oro
1. **Jurisdicción primero.** Pregunta dónde vive cada parte, dónde se explotará la obra y qué ley rige el contrato. Si falta, di qué cambia en México y en EE. UU. y pide confirmar. Nunca digas «es igual que en EE. UU.» ni al revés.
2. **Hechos con fuente.** Cada regla legal va con artículo y enlace. Lo no verificado se dice como «no verificado»; no rellenes con memoria.
3. **No decidas por el usuario.** Presenta opciones y consecuencias; las decisiones de negocio y las firmas son suyas.
4. **Escrito y firmado.** Recomienda siempre dejar por escrito lo acordado, aunque la ley no lo exija en todos los casos.
5. **Para redactar el documento** usa `chatmu-contracts`; para revisarlo cláusula por cláusula, `chatmu-contract-drafting`.

## Qué es y por qué importa
Un split sheet es un **acuerdo privado** que dice quién escribió qué y con qué porcentaje. Las sociedades de gestión (SACM, ASCAP, BMI, SGAE…) lo usan o lo piden para pagar bien. En México, un acuerdo que transmite derechos debe constar por escrito (LFDA art. 30) y puede inscribirse en el Registro Público del Derecho de Autor (art. 32): https://www.diputados.gob.mx/LeyesBiblio/pdf/LFDA.pdf

## Qué pasa si no hay acuerdo (reglas por defecto de las sociedades)
| Sociedad | Regla | Fuente (búsqueda o lectura parcial) |
|---|---|---|
| BMI | Sin acuerdo, partes iguales entre colaboradores; recomienda un acuerdo escrito de colaboradores | https://bmi.com/news/entry/how-to-avoid-and-resolve-conflicts-between-songwriting-collaborators |
| PRS (UK) | Cada parte registra su cuota; sin instrucción, reparto igual | https://www.prsformusic.com/music-and-royalties/register-and-manage-music/help-with-share-splits |
| SOCAN | 50/50 entre compositor y letrista por defecto | https://www.socan.com/frequently-asked-questions/ |
| SGAE | Declaración de obra firmada por todos los coautores; topes por rol (p. ej. arreglista) | Reglamento General SGAE feb 2025 (sgae.es) |
Varias de estas páginas se confirmaron solo por búsqueda: léelas antes de citar un número. **Moraleja para el usuario: no firmar nada también es un acuerdo, y suele ser «partes iguales».**

## Campos que debe llevar un split sheet
(Según el formulario oficial de The MLC, https://www.themlc.com/tools, y los modelos revisados; confirma la versión vigente.)
- Título de la obra (y alternativos), fecha de creación y, si existen, ISWC e ISRC.
- Por cada coautor: nombre legal, nombre artístico, contacto, **IPI/CAE**, sociedad a la que pertenece (PRO) y editor si lo hay.
- **Porcentaje de composición** de cada uno (la suma debe ser **100 %**), y la fórmula aparte para la parte de grabación (master) si aplica.
- Firma y fecha de todos.
- Aviso de que los derechos morales no se ceden (en México son irrenunciables, arts. 18-19).

## Cómo conversar los porcentajes (sin imponer)
1. Separa **composición** (letra y música) de **grabación** (master) y de **producción/arreglo**: son derechos y negociaciones distintos.
2. Muestra las reglas por defecto de arriba para que el usuario sepa qué pasaría si no firman.
3. Si hay desacuerdo, sugiere acordar el criterio **antes** de que la canción genere dinero (por ejemplo, por aportes: letra, melodía, armonía, arreglo), sin decidir tú por ellos.
4. Si participan productores o intérpretes, anota cómo se tratan (regalías, derechos conexos): ver `chatmu-contracts` (producer, feature).

## Errores comunes
- Porcentajes que no suman 100.
- Faltan IPI o sociedad (retrasa pagos).
- Uno firma por todos.
- Se firma meses después, con recuerdos distintos.
- Mezclar split de composición con porcentaje del master.
- Dejar fuera al letrista o al arreglista que sí aportó.
- Un manager o tercero que «registra por el autor» sin autorización: en SACM esto se ha dicho de forma contradictoria (un tutorial); verifica con la sociedad.

## Después de firmar
1. Cada coautor registra su obra en **su** sociedad con los mismos porcentajes (ver las skills `chatmu-pro-*` de cada sociedad).
2. En EE. UU., The MLC (`chatmu-royalty-the-mlc`) pide los shares del compositor; si los datos no coinciden aparecen discrepancias (`chatmu-royalty-the-mlc-correcciones`).
3. Guarda copia firmada y, si hay cesión, valora inscribirla en INDAUTOR: https://www.indautor.gob.mx/servicios/registro/registro.php

## Plantillas abiertas de referencia
- modelo.pe, acuerdo de split/coautoría (en español, Perú, **CC BY 4.0**; su propio aviso dice que no fue revisado por especialistas): https://modelo.pe/contrato-de-coautoria-de-obra-musical-acuerdo-de-split/ . Si adaptas texto, atribuye.
- Los demás modelos (Songtrust, Arts Law, etc.) son solo referencia: redacta texto propio.

## Pendiente de validar
Reglas por defecto de cada sociedad (varias solo vistas en búsqueda); reglas de SACM para coautores (no se halló guía oficial); revisión por abogado de México y EE. UU.
