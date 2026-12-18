# 06 — Modelo de datos

## 1. Modelo conceptual (entidades de negocio)

```mermaid
erDiagram
  STORE ||--o{ SALE : sells
  PRODUCT ||--o{ SALE : contains
  DATE ||--o{ SALE : on
  STORE ||--o{ INVENTORY_SNAPSHOT : holds
  PRODUCT ||--o{ INVENTORY_SNAPSHOT : stock
  SUPPLIER ||--o{ PURCHASE_ORDER : supplies
  STORE ||--o{ PURCHASE_ORDER : receives
  PRODUCT ||--o{ PURCHASE_ORDER_LINE : ordered
```

---

## 2. Modelo dimensional (Gold)

### Dimensiones

**`gold.dim_date`**

| Columna | Tipo | Notas |
|---------|------|-------|
| date_key | int | YYYYMMDD |
| full_date | date | |
| year, month, day | int | |
| week_of_year | int | |
| is_weekend | bit | |
| is_holiday_co | bit | Tabla feriados opcional |

**`gold.dim_store`**

| Columna | Tipo | Notas |
|---------|------|-------|
| store_key | int | surrogate |
| store_code | string | NK |
| store_name, municipality, region | string | |
| sales_area_m2 | decimal | |

**`gold.dim_product`**

| Columna | Tipo | Notas |
|---------|------|-------|
| product_key | int | surrogate |
| sku_canonical | string | NK |
| product_name | string | |
| category_l1, category_l2 | string | |
| uom | string | |

**`gold.dim_supplier`** (v1 simplificada)

| Columna | Tipo |
|---------|------|
| supplier_key | int |
| supplier_id | string |
| supplier_name | string |

### Hechos

**`gold.fact_sales`** (granularidad: línea de venta)

| Columna | Tipo | FK |
|---------|------|-----|
| sales_line_key | bigint | degenerate |
| date_key | int | dim_date |
| store_key | int | dim_store |
| product_key | int | dim_product |
| quantity | decimal | |
| gross_amount | decimal | |
| discount_amount | decimal | |
| net_amount | decimal | |
| transaction_id | string | degenerate |

**`gold.fact_inventory_snapshot`** (granularidad: tienda × SKU × día)

| Columna | Tipo |
|---------|------|
| date_key | int |
| store_key | int |
| product_key | int |
| qty_on_hand | decimal |

**`gold.fact_purchase_order_line`**

| Columna | Tipo |
|---------|------|
| po_id, po_line_id | string/int |
| date_key | int | order date |
| store_key, product_key, supplier_key | int |
| order_qty | decimal |
| status | string |

---

## 3. Diagrama estrella (ventas)

```mermaid
flowchart TB
  FS[fact_sales]
  DD[dim_date]
  DS[dim_store]
  DP[dim_product]
  DD --> FS
  DS --> FS
  DP --> FS
```

---

## 4. Métricas (implementación)

| Métrica | Capa | Lógica |
|---------|------|--------|
| `net_sales_amount` | Gold view / PBI | `SUM(net_amount)` |
| `units_sold` | Gold view / PBI | `SUM(quantity)` |
| `avg_daily_sales_14d` | Gold view | ventana rolling por store+product |
| `days_of_cover` | Gold view | `qty_on_hand / NULLIF(avg_daily_sales_14d,0)` |
| `rotation_30d` | Gold view | unidades 30d / avg stock 30d |

---

## 5. Slowly Changing Dimensions

| Dimensión | Tipo v1 | Nota |
|-----------|---------|------|
| dim_product | Tipo 1 (overwrite) | Portafolio |
| dim_store | Tipo 1 | |
| dim_product SCD2 | Fase 2 | Si hay cambios frecuentes de categoría |

---

## 6. Silver → Gold mapping (resumen)

| Silver | Gold |
|--------|------|
| silver.sales_line | fact_sales + joins dims |
| silver.inventory_daily | fact_inventory_snapshot |
| silver.purchase_order_line | fact_purchase_order_line |

Carga Gold: **idempotente** por partición `date_key` (delete+insert o merge documentado en implementación).