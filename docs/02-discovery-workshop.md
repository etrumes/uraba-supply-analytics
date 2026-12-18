# 02 — Descubrimiento (workshop con negocio)

Documento que registra las **preguntas que un ingeniero de datos senior haría** antes de construir, con respuestas acordadas para el escenario RUR (ficticio). Simula un workshop de 90 minutos con Comercial, Logística, TI y un sponsor (Gerente regional).

---

## Participantes (roles)

| Rol | Interés |
|-----|---------|
| Sponsor — Gerente regional | Margen, disponibilidad, crecimiento |
| Jefe de logística | Stock, órdenes, proveedores |
| Líder comercial | Ventas, promociones, tiendas |
| TI / Sistemas | POS, archivos, accesos |
| Data Engineer (proyecto) | Fuentes, SLAs, arquitectura |

---

## Bloque A — Negocio y decisiones

| # | Pregunta | Respuesta acordada | Impacto en diseño |
|---|----------|-------------------|-------------------|
| A1 | ¿Qué decisiones deben mejorar primero? | Reorden de SKU en riesgo de quiebre; reducir sobre-stock categoría “baja rotación” | Priorizar KPIs cobertura días, rotación, fill rate |
| A2 | ¿Horizonte temporal del análisis? | Rolling 12 meses; granularidad diaria | Particiones por fecha en Lakehouse |
| A3 | ¿Qué es una “venta” oficial? | Transacción POS completada, sin devoluciones anuladas el mismo día | Regla en Silver: excluir `status = void` |
| A4 | ¿Cómo definen “stock disponible”? | Unidades en piso + bodega tienda, no tránsito | Join inventario por `location_type` |
| A5 | ¿Comparan tiendas entre sí? | Sí, ranking por ventas/m² y por rotación | Dimensión tienda con atributos estandarizados |

---

## Bloque B — Usuarios y consumo

| # | Pregunta | Respuesta acordada | Impacto en diseño |
|---|----------|-------------------|-------------------|
| B1 | ¿Quién usa el tablero operativo? | Encargados de bodega / logística (diario) | Power BI: filtros tienda, alertas visuales SKU |
| B2 | ¿Quién usa el tablero gerencial? | Gerencia (semanal) | Agregaciones semana/mes, comparativo tienda |
| B3 | ¿Necesitan móvil? | Deseable, no crítico v1 | Diseño responsive Power BI |
| B4 | ¿Exportan a Excel? | Sí, ocasionalmente | Permitir export; documentar en gobierno |

---

## Bloque C — Datos y sistemas fuente

| # | Pregunta | Respuesta acordada | Impacto en diseño |
|---|----------|-------------------|-------------------|
| C1 | ¿Sistemas authoritative? | POS (ventas), Excel/CSV inventario, CSV órdenes compra | Tres pipelines Bronze |
| C2 | ¿Frecuencia de actualización? | Ventas: cierre diario 23:00; Inventario: conteo nocturno; OC: cuando comprador carga archivo | Schedules distintos |
| C3 | ¿Histórico disponible? | 12 meses ventas; inventario solo 6 meses fiable | Backfill controlado; gaps documentados |
| C4 | ¿Identificador de producto? | Código interno SKU; algunos proveedores usan EAN distinto | Tabla de conformidad SKU↔EAN en Silver |
| C5 | ¿Datos personales? | No PII de clientes en v1 (solo tickets agregados) | Sin GDPR complejo; minimizar columnas |

---

## Bloque D — Calidad, confianza y excepciones

| # | Pregunta | Respuesta acordada | Impacto en diseño |
|---|----------|-------------------|-------------------|
| D1 | ¿Qué hace falta si falla una carga? | No publicar Gold; notificar (email simulado en portafolio) | Gate antes de Gold |
| D2 | ¿Tolerancia a duplicados? | Cero en hecho ventas por `transaction_id` | PK / dedup en Silver |
| D3 | ¿Valores negativos en inventario? | Error de captura | Regla DQ: flag + cuarentena |
| D4 | ¿Moneda? | COP únicamente | Sin FX |

---

## Bloque E — Seguridad y gobierno

| # | Pregunta | Respuesta acordada | Impacto en diseño |
|---|----------|-------------------|-------------------|
| E1 | ¿Quién ve todas las tiendas? | Gerencia | RLS en Power BI (diseño documentado) |
| E2 | ¿Encargado solo su tienda? | Sí | Rol `StoreManager` filtrado por `store_id` |
| E3 | ¿Auditoría? | Log de ejecuciones de pipeline | Log tables / Fabric monitoring |

---

## Bloque F — Operación y DataOps

| # | Pregunta | Respuesta acordada | Impacto en diseño |
|---|----------|-------------------|-------------------|
| F1 | ¿Ventanas de mantenimiento? | 02:00–05:00 COT | Schedule pipelines |
| F2 | ¿Ambientes? | Dev (experimentos), Test (UAT), Prod (oficial) | Deployment pipeline Fabric |
| F3 | ¿Código versionado? | Sí, GitHub | Repo + docs |
| F4 | ¿Rollback? | Re-ejecutar versión anterior de pipeline / revert commit | Runbook en doc 07 |

---

## Bloque G — Éxito y priorización (MoSCoW acordado)

| Prioridad | Capacidad |
|-----------|-----------|
| **Must** | Ingesta 3 fuentes, Silver limpio, Gold dimensional, 2 dashboards, reglas DQ críticas |
| **Should** | Deployment pipeline, RLS documentado, linaje básico |
| **Could** | Notebook PySpark, alertas Fabric |
| **Won't (v1)** | Streaming, ML forecast |

---

## Preguntas abiertas (backlog de discovery)

| ID | Pregunta | Dueño | Fecha objetivo |
|----|----------|-------|----------------|
| OQ-01 | ¿Incluir devoluciones como hecho separado? | Comercial | Antes de Gold |
| OQ-02 | ¿Promociones en POS vienen como línea o descuento? | TI | Al mapear POS |
| OQ-03 | ¿Costo de producto para margen? | Finanzas | Fase 2 si no hay feed |

---

## Acta de cierre del discovery

- **Alcance MVP** confirmado en [03-requirements.md](03-requirements.md).
- **Fuentes** detalladas en [04-data-sources-and-contracts.md](04-data-sources-and-contracts.md).
- **Riesgo principal:** calidad de inventario en origen → mitigar con DQ y cuarentena, no “arreglar en el dashboard”.