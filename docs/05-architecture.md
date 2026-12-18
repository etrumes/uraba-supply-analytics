# 05 — Arquitectura

## 1. Vista conceptual

```mermaid
flowchart TB
  subgraph sources [Fuentes]
    POS[Ventas POS CSV]
    INV[Inventario CSV]
    PO[Órdenes compra CSV]
    REF[Maestros producto/tienda]
  end

  subgraph fabric [Microsoft Fabric Workspace]
    DF[Data Factory pipelines]
    LH[Lakehouse]
    WH[Warehouse opcional v1.1]
    SQL[SQL analytics endpoint]
  end

  subgraph medallion [OneLake Medallion]
    B[Bronze]
    S[Silver]
    G[Gold]
  end

  subgraph consumption [Consumo]
    PBI[Power BI Semantic Model]
    RPT[Informes]
  end

  POS --> DF
  INV --> DF
  PO --> DF
  REF --> DF
  DF --> B --> S --> G --> SQL --> PBI --> RPT
```

**Principio:** la lógica de negocio pesada vive en **Silver/Gold (SQL)**; Power BI **presenta**, no corrige datos.

---

## 2. Vista lógica por capa

| Capa | Responsabilidad | Tecnología Fabric |
|------|-----------------|-------------------|
| Bronze | Aterrizaje inmutable, trazabilidad archivo | Lakehouse Files / shortcut |
| Silver | Limpieza, conformidad, DQ, cuarentena | Notebooks o Spark SQL / Dataflow Gen2 |
| Gold | Modelo dimensional, KPIs | Lakehouse Tables + SQL endpoint |
| Serving | Agregados para BI | Vistas SQL, Direct Lake / Import según trial |

---

## 3. Vista física (nomenclatura)

**Workspace Fabric:** `rur-analytics-{env}` donde `env ∈ {dev, test, prod}`.

**Lakehouse:** `lh_uraba_supply`

| Ruta lógica | Contenido |
|-------------|-----------|
| `Files/bronze/pos_sales/dt=` | CSV crudos particionados |
| `Files/bronze/inventory_snapshot/dt=` | |
| `Files/bronze/purchase_orders/dt=` | |
| `Tables/silver/sales_line` | Ventas limpias |
| `Tables/silver/inventory_daily` | |
| `Tables/silver/purchase_order_line` | |
| `Tables/silver/quarantine_*` | Rechazos DQ |
| `Tables/gold/dim_*` | Dimensiones |
| `Tables/gold/fact_*` | Hechos |

**Convención nombres:** `snake_case`, prefijos `dim_`, `fact_`, `silver_`, sin espacios.

---

## 4. Pipelines (orquestación)

| Pipeline | Pasos | Schedule |
|----------|-------|----------|
| `pl_ingest_daily` | Copy Bronze + validar archivos existentes | Diario 23:45 COT |
| `pl_silver_sales` | Bronze → silver.sales_line + DQ | Tras ingest |
| `pl_silver_inventory` | Bronze → silver.inventory_daily + DQ | Tras ingest |
| `pl_silver_po` | Bronze → silver.purchase_order_line | Tras ingest o evento |
| `pl_gold_build` | SQL notebook/script dims + facts | Tras Silver OK |
| `pl_publish_check` | Si DQ crítico OK → marcar Gold listo | Final |

Dependencias en grafo acíclico; reintentos 2× con backoff en Copy.

---

## 5. Integración con Power BI

- **Semantic model** `sm_uraba_supply` apunta a tablas/vistas Gold.
- Relaciones estrella definidas en el modelo, no en DAX complejo para v1.
- DAX solo para medidas simples (`Total Ventas`, `Total Unidades`).

---

## 6. Decisiones de arquitectura (ADR resumidas)

| ID | Decisión | Alternativa rechazada | Razón |
|----|----------|----------------------|-------|
| ADR-01 | Medallón en un Lakehouse | Múltiples lakes dispersos | Simplicidad portafolio + patrón estándar |
| ADR-02 | Batch diario | Streaming | Suficiente para MVP y oferta |
| ADR-03 | SQL para Gold | Solo Spark | Alineación vacante SQL + Power BI |
| ADR-04 | Datos sintéticos | Cliente real | Legalidad y acceso estudiante |
| ADR-05 | Fabric Git integration | Solo export manual | DataOps |

---

## 7. Diagrama de despliegue (ambientes)

```mermaid
flowchart LR
  DEV[Workspace Dev]
  TST[Workspace Test]
  PRD[Workspace Prod]
  GIT[GitHub repo]
  GIT --> DEV
  DEV -->|Deployment Pipeline| TST
  TST -->|Approval manual| PRD
```

---

## 8. Observabilidad

- Historial de ejecución de pipelines en Fabric Monitor.
- Tabla `ops.pipeline_run` (Gold o Silver ops schema) con `run_id`, estado, filas procesadas.
- Dashboard interno opcional (Could) en Power BI “salud de datos”.