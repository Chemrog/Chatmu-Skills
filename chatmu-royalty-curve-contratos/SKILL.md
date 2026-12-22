---
name: chatmu-royalty-curve-contratos
description: >
  Da de alta o revisa payees y contratos de regalías en Curve: reparto, términos,
  moneda, periodicidad y porcentaje, sin duplicar. Úsala al firmar un artista,
  productor o catálogo nuevo. Trigger phrases: "crea el contrato en Curve", "da de
  alta al artista en Curve", "cambia el porcentaje", "add a payee in Curve",
  "new royalty contract in Curve".
compatibility: claude.ai
category: business
subcategory: royalties
shortDesc: >-
  Crea payees y contratos en Curve con su reparto y sus términos
tags: [royalties, regalias, curve, contratos, payees]
version: "1.0"
---

# Curve — Payees y contratos
**Conector:** Curve Royalty Systems (con las llaves de API de tu propia cuenta). Las reglas generales están en `chatmu-royalty-curve`.

## 1. Payee (quien cobra)
1. `curve_list_payees` con `text` = nombre; prueba el nombre artístico, el legal y sin acentos. Si existe, usa su ID.
2. Si no existe: `curve_create_payee` con `name`, `country` (código de dos letras) y `alternateName` si tiene. **No se puede borrar después.**
3. Que Curve lo marque incompleto hasta tener contrato y usuario es normal.

## 2. Qué preguntar para el contrato
Solo lo que no venga en el documento o en sus contratos actuales:
- Artista o catálogo que cubre, y empresa o sello que lo firma (`curve_list_companies`).
- Porcentaje del artista en ventas. ¿Cambia por territorio, canal o formato?
- Qué parte de los costos se le recupera. ¿Algún tipo va a otro porcentaje (por ejemplo, gira)?
- Moneda y periodicidad de liquidación.
- Si el pago se reparte entre varios payees, qué porcentaje lleva cada uno (debe sumar 100).

Si comparte el contrato firmado, saca los datos de ahí y cita la cláusula. Si algo es ambiguo, pregunta; no interpretes por tu cuenta.

## 3. Crear
Busca antes con `curve_list_contracts` (todas las páginas). Lee un contrato real parecido con `curve_get_contract` y revisa si hay términos reutilizables en `curve_list_contract_term_groups`. Forma de ejemplo para `curve_create_contract`, con valores que **debes sustituir**:

```json
{
  "name": "<Artista> | <Catálogo o proyecto>",
  "companyId": "<empresa>",
  "contractType": "Artist",
  "type": "Royalty",
  "currency": "Home Currency",
  "accountingPeriod": "Half-Yearly",
  "payees": [{ "payeeId": "<payee>", "percentage": 100 }],
  "salesTerms": [{ "catType": "All", "catalogueGroup": "All", "territory": "WW", "channel": "All",
    "configuration": "All", "priceCategory": "All", "source": "All",
    "type": "Net Receipts", "rate": 0 }],
  "costsTerms": [{ "territory": "WW", "type": "All", "rate": 0 }]
}
```
`rate` es el porcentaje del artista. "Home Currency" es la moneda base de la cuenta.

## 4. Editar y verificar
- `curve_update_contract`: enseña antes y después. Revisa `unexpectedChanges`.
- Cambiar un porcentaje puede afectar cálculos: pregunta desde qué fecha o periodo aplica.
- Relee el contrato y confirma moneda, periodicidad, payees y porcentajes.
- Un contrato con tracks ligados no se borra: primero hay que quitar esos derechos.

No es asesoría legal: los porcentajes y condiciones los define el contrato firmado.
