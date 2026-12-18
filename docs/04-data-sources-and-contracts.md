# 04 — Fuentes de datos y contratos

> **Política de autenticidad:** La capa operacional RUR es **sintética (demostración)**; la capa abierta territorial es **oficial/agregador**. Ver [13-policy-synthetic-data-and-authenticity.md](13-policy-synthetic-data-and-authenticity.md).

## 0. Clasificación de autenticidad

| Clase | Fuentes en este proyecto | Uso permitido en divulgación |
|-------|--------------------------|------------------------------|
| `synthetic` | POS, inventario, OC, maestros RUR | Demo de pipelines y BI; **no** afirmar cifras reales de mercado |
| `official_open` / `aggregator_open` | Uraba.org, datos.gov.co (DANE, ICFES, DNP) | Contexto territorial con **atribución** |

Metadata recomendada en cada carga: `data_authenticity_class`, `is_demonstration_only`, `source_system`, `extracted_at_utc`.

## 1. Mapa de fuentes

| Fuente | Sistema lógico | Formato | Frecuencia | Owner negocio | Owner técnico |
|--------|----------------|---------|------------|---------------|---------------|
| Ventas POS | `rur_synthetic_generator` | CSV | Diario (simulado) | Comercial (ficticio) | Proyecto |
| Inventario | `rur_synthetic_generator` | CSV | Diario (simulado) | Logística (ficticio) | Proyecto |
| Órdenes compra | `rur_synthetic_generator` | CSV | Evento (simulado) | Compras (ficticio) | Proyecto |

**Declaración:** estos archivos son **datos sintéticos** con el mismo esquema que un POS/export real, incluyendo errores controlados para probar DQ. **No** provienen de una empresa real. Generación reproducible documentada en política §6.

---

## 2. Contrato: `pos_sales` (Bronze)

**Ruta lógica:** `abfss://.../bronze/pos_sales/dt=YYYY-MM-DD/*.csv`

| Columna | Tipo | Obligatorio | Descripción |
|---------|------|-------------|-------------|
| transaction_id | string | Sí | ID ticket |
| line_id | int | Sí | Línea dentro del ticket |
| store_code | string | Sí | Código tienda origen |
| sku | string | Sí | SKU POS (puede diferir de canónico) |
| sale_ts | string | Sí | ISO 8601 con offset |
| quantity | decimal | Sí | &gt; 0 |
| unit_price | decimal | Sí | COP |
| discount_amount | decimal | No | ≥ 0 |
| status | string | Sí | `completed` \| `void` |

**Volumen estimado:** ~3 000 líneas/día (8 tiendas).

**SLA:** archivo presente antes de 23:30 COT.

---

## 3. Contrato: `inventory_snapshot` (Bronze)

| Columna | Tipo | Obligatorio | Descripción |
|---------|------|-------------|-------------|
| snapshot_date | date | Sí | Fecha conteo |
| store_code | string | Sí | |
| sku | string | Sí | |
| qty_on_hand | decimal | Sí | ≥ 0 en origen ideal |
| location_type | string | Sí | `floor` \| `backroom` |

**Volumen:** ~8 tiendas × 2 000 SKU activos → 16k filas/día.

---

## 4. Contrato: `purchase_orders` (Bronze)

| Columna | Tipo | Obligatorio | Descripción |
|---------|------|-------------|-------------|
| po_id | string | Sí | |
| po_line_id | int | Sí | |
| supplier_id | string | Sí | |
| sku | string | Sí | |
| store_code | string | Sí | Destino |
| order_qty | decimal | Sí | |
| expected_delivery_date | date | Sí | |
| status | string | Sí | `open` \| `received` \| `cancelled` |

---

## 5. Contrato: `product_master` (referencia)

Archivo maestro de productos (carga semanal o estática en v1).

| Columna | Tipo | Descripción |
|---------|------|-------------|
| sku_canonical | string | PK lógica |
| sku_pos | string | Mapeo opcional |
| product_name | string | |
| category_l1 | string | |
| category_l2 | string | |
| uom | string | UN, KG, etc. |
| is_active | boolean | |

---

## 6. Contrato: `store_master` (referencia)

| Columna | Tipo | Descripción |
|---------|------|-------------|
| store_code | string | PK |
| store_name | string | |
| municipality | string | |
| region | string | Urabá |
| sales_area_m2 | decimal | |

---

## 7. Reglas de calidad ligadas al contrato

| Regla ID | Fuente | Regla | Severidad |
|----------|--------|-------|-----------|
| DQ-01 | pos_sales | `status = completed` para fact | Crítica |
| DQ-02 | pos_sales | `quantity &gt; 0` | Crítica |
| DQ-03 | pos_sales | PK `transaction_id, line_id` única | Crítica |
| DQ-04 | inventory | `qty_on_hand &gt;= 0` post-limpieza | Crítica |
| DQ-05 | all | `store_code` existe en `store_master` | Alta |
| DQ-06 | all | `sku` mapeable a `sku_canonical` | Alta |
| DQ-07 | pos_sales | `sale_ts` parseable | Crítica |
| DQ-08 | purchase_orders | `order_qty &gt; 0` | Alta |

---

## 8. Cambios de esquema (proceso)

1. Propuesta de cambio en issue Git con versión de contrato.
2. Impacto en Silver/Gold y en DQ.
3. Despliegue primero en Dev → Test → Prod.

---

## 9. Datos sintéticos (portafolio)

Para aprendizaje sin ERP real:

- Generador reproducible (semilla fija) que produzca 12 meses de ventas con estacionalidad (puentes, ferias).
- Inyectar **anomalías** (2 % duplicados, 0.5 % qty negativa) para validar cuarentena.

*(Implementación en fase de desarrollo; contrato aquí es la especificación.)*