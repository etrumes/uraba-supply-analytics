# 03 — Requerimientos

## 1. Requerimientos funcionales

### RF-01 Ingesta Bronze

| ID | Descripción | Prioridad |
|----|-------------|-----------|
| RF-01.1 | Cargar archivos de ventas POS (CSV) a zona Bronze sin transformar estructura | Must |
| RF-01.2 | Cargar inventario por tienda/SKU a Bronze | Must |
| RF-01.3 | Cargar órdenes de compra / recepción a Bronze | Must |
| RF-01.4 | Registrar metadata de carga (`load_id`, `source_file`, `loaded_at_utc`) | Must |

### RF-02 Transformación Silver

| ID | Descripción | Prioridad |
|----|-------------|-----------|
| RF-02.1 | Normalizar tipos, fechas (timezone America/Bogota) y códigos SKU | Must |
| RF-02.2 | Deduplicar ventas por `transaction_id` + `line_id` | Must |
| RF-02.3 | Conformar producto (SKU canónico, categoría, unidad de medida) | Must |
| RF-02.4 | Conformar tienda (id, nombre, municipio, m² venta) | Must |
| RF-02.5 | Aplicar reglas de calidad (ver RF-04) y enrutar rechazos a cuarentena | Must |

### RF-03 Capa Gold (analytics)

| ID | Descripción | Prioridad |
|----|-------------|-----------|
| RF-03.1 | Modelo dimensional: `dim_date`, `dim_store`, `dim_product`, `fact_sales`, `fact_inventory_snapshot`, `fact_purchase_orders` | Must |
| RF-03.2 | Métricas derivadas: ventas netas, unidades, rotación, días de cobertura, fill rate proxy | Must |
| RF-03.3 | Vista o tablas listas para Power BI (sin lógica compleja en el reporte) | Must |

### RF-04 Calidad de datos

| ID | Descripción | Prioridad |
|----|-------------|-----------|
| RF-04.1 | Al menos 8 reglas ejecutables documentadas | Must |
| RF-04.2 | Si reglas críticas fallan &gt; umbral, bloquear promoción a Gold | Must |
| RF-04.3 | Reporte de calidad por ejecución (conteos pass/fail) | Should |

### RF-05 Consumo (Power BI)

| ID | Descripción | Prioridad |
|----|-------------|-----------|
| RF-05.1 | Informe operativo: SKUs en riesgo, stock por tienda, últimas ventas | Must |
| RF-05.2 | Informe gerencial: ventas por tienda/categoría, tendencia, ranking | Must |
| RF-05.3 | Filtros por fecha, tienda, categoría | Must |
| RF-05.4 | Diseño RLS documentado (implementación Should en trial) | Should |

### RF-06 DataOps

| ID | Descripción | Prioridad |
|----|-------------|-----------|
| RF-06.1 | Artefactos Fabric conectados a Git | Must |
| RF-06.2 | Deployment pipeline Dev → Test → Prod | Must |
| RF-06.3 | Runbook de release y rollback | Must |

---

## 2. Requerimientos no funcionales

| ID | Categoría | Requerimiento | Métrica / nota |
|----|-----------|---------------|----------------|
| RNF-01 | Disponibilidad | Pipeline batch diario completado antes de 06:00 COT | 95 % en simulación mensual |
| RNF-02 | Latencia | Ventas D disponibles en Gold en D+1 | Objetivo diseño |
| RNF-03 | Escalabilidad | Añadir tienda = parametrización, no fork de código | Nueva fila dim + path |
| RNF-04 | Costo | Mantener dentro de límites trial Fabric | Sin cluster oversized |
| RNF-05 | Mantenibilidad | Convenciones de nombres documentadas | Ver doc 05 |
| RNF-06 | Seguridad | Principio mínimo privilegio en workspace | Roles Fabric |
| RNF-07 | Trazabilidad | Linaje Bronze→Gold describible en entrevista | Diagramas + tablas `load_id` |
| RNF-08 | Portabilidad | Datos sintéticos reproducibles | Scripts generación en fase implementación |

---

## 3. Definiciones de KPI (semántica de negocio)

| KPI | Definición | Fórmula (Gold) |
|-----|------------|----------------|
| Ventas netas (COP) | Suma precio × cantidad líneas válidas | `SUM(fact_sales.net_amount)` |
| Unidades vendidas | Suma cantidades | `SUM(fact_sales.quantity)` |
| Rotación (simple) | Unidades vendidas 30d / stock promedio 30d | Documentada en doc 06 |
| Días de cobertura | Stock actual / venta promedio diaria 14d | Por SKU-tienda |
| Fill rate (proxy) | % días sin stock=0 en ventana 30d para SKU top | Aproximación v1 |

---

## 4. Criterios de aceptación (MVP “done”)

- [ ] Tres fuentes en Bronze con histórico acordado.
- [ ] Silver sin duplicados críticos en ventas.
- [ ] Gold con modelo estrella documentado y consultable vía SQL.
- [ ] Dos informes Power BI publicados desde semantic model Gold.
- [ ] Ocho reglas DQ ejecutadas y registradas.
- [ ] Deployment pipeline demostrado (Dev→Test→Prod) con capturas o video corto.
- [ ] README + docs 00–10 revisados para entrega portafolio.

---

## 5. Trazabilidad discovery → requerimiento

| Pregunta discovery | Requerimiento |
|--------------------|---------------|
| A1 decisiones reorden | RF-03.2, RF-05.1 |
| C2 frecuencias | RF-01, RNF-02 |
| D2 duplicados | RF-02.2 |
| F2 ambientes | RF-06.2 |