# Bitácora y guía paso a paso  
## Urabá Supply Analytics — Opción A (híbrido)

**Autor:** Edwin Alonso Trujillo Mesa  
**Ubicación:** Apartadó, Antioquia, Colombia  
**Objetivo:** Portafolio Data Engineer — Microsoft Fabric, SQL, Power BI, DataOps  
**Versión del documento:** 1.0 — 17 de diciembre de 2026  

---

## Cómo usar esta guía

- Sigue los pasos en orden; marca **Bitácora** al completar cada uno.  
- No saltes a Power BI sin tener **Gold** validado en SQL.  
- Recuerda: operación = **datos sintéticos**; territorio = **datos abiertos** (política doc 13).

---

# Parte I — Bitácora del proyecto

| ID | Fecha | Hito | Estado | Evidencia / notas |
|----|-------|------|--------|-------------------|
| B-00 | 2026-12-17 | Diseño docs 00–13, opción A, política sintéticos | Completado | Carpeta `uraba-supply-analytics/docs/` |
| B-01 | 2026-12-19 | Cuenta Microsoft + trial Fabric habilitado | Completado | Trial ~58 días; cuenta SENA |
| B-02 | 2026-12-19 | Repo GitHub `etrumes/uraba-supply-analytics` publicado | Completado | https://github.com/etrumes/uraba-supply-analytics |
| B-03 | 2026-12-19 | Workspace Fabric Dev | Completado | `uraba-supply-dev` + lakehouse `lh_uraba_supply` |
| B-04 | 2026-12-19 | Generador sintético v1 + primera carga Bronze | Completado | Semilla 42; `dt=2025-01-01` en OneLake |
| B-05 | 2026-12-19 | Primera ingesta datos abiertos | Completado | `data/open_uraba/` → `Files/bronce/datos_abiertos_uraba/` |
| B-06 | 2026-12-19 | Plata ventas + reglas DQ (parcial) | En curso | `plata_ventas_linea`: Bronce=3060, Plata=2928, Cuarentena=132 |
| B-07 | | Gold dimensional + consultas SQL validación | Pendiente | |
| B-08 | | Power BI (2 informes) | Pendiente | |
| B-09 | | Git integration + deployment pipeline | Pendiente | |
| B-10 | | Demo 3 min + README + LinkedIn | Pendiente | |

*(Amplía filas en cada sesión de trabajo.)*

---

# Parte II — Pasos 1 a 1

## Fase 0 — Preparación (antes de Fabric)

### Paso 1 — Leer documentación base

**Acción:** Leer en orden: `00-executive-summary`, `01-problem-statement`, `03-requirements`, `13-policy-synthetic-data-and-authenticity`.

**Criterio de listo:** Puedes explicar en 2 minutos el problema RUR y qué es sintético vs abierto.

**Bitácora:** anotar fecha en B-00 (ya hecho si leíste).

---

### Paso 2 — Herramientas locales

**Acción:**

1. Instalar **Git** y configurar usuario (mismo nombre que GitHub).
2. Instalar **Power BI Desktop** (Windows).
3. Crear cuenta **Microsoft** si no tienes (para Fabric trial).
4. Opcional: registrar **App Token** en [datos.gov.co](https://www.datos.gov.co/login) para APIs.

**Criterio de listo:** `git --version` y Power BI abre sin error.

---

### Paso 3 — Publicar repositorio

**Acción:**

1. En GitHub (`etrumes`), crear repo **`uraba-supply-analytics`** (público).
2. Subir carpeta local (sin secretos ni `.env`).
3. Verificar que README muestre el **aviso de datos sintéticos**.

**Criterio de listo:** URL del repo accesible; README con enlace a doc 13.

**Bitácora:** B-02.

---

### Paso 4 — Activar Microsoft Fabric

**Acción:**

1. Ir a [app.fabric.microsoft.com](https://app.fabric.microsoft.com).
2. Activar **trial** Fabric si aplica a tu cuenta.
3. Crear workspace **`rur-analytics-dev`** (más adelante `test` y `prod`).

**Criterio de listo:** Entras al workspace y puedes crear Lakehouse.

**Bitácora:** B-01, B-03.

---

## Fase 1 — Datos y Bronze

### Paso 5 — Lakehouse y estructura OneLake

**Acción:**

1. En workspace Dev, crear **Lakehouse** `lh_uraba_supply`.
2. Crear rutas lógicas (Files):

   - `bronze/pos_sales/`
   - `bronze/inventory_snapshot/`
   - `bronze/purchase_orders/`
   - `bronze/open_uraba/` (CSVs territoriales)

**Criterio de listo:** Carpetas visibles en explorador del Lakehouse.

---

### Paso 6 — Generador de datos sintéticos (v1)

**Acción:**

1. En el repo, carpeta `data/synthetic/` (script Python o notebook).
2. Parámetros documentados:
   - Semilla fija (ej. `42`)
   - 8 tiendas (nombres Urabá)
   - ~90 días o 12 meses de historia
   - Inyectar 2% duplicados y algunos `qty_on_hand < 0` para DQ
3. Exportar CSV según contratos en **doc 04**.
4. Metadata en nombre de archivo o sidecar: `data_authenticity_class=synthetic`.

**Criterio de listo:** Tres archivos CSV reproducibles con misma semilla.

**Bitácora:** B-04.

---

### Paso 7 — Cargar Bronze operacional

**Acción:**

1. Subir CSV sintéticos a `Files/bronze/...` particionado por `dt=YYYY-MM-DD` (manual o pipeline Copy).
2. Registrar tabla de control `bronze_load_log` (opcional en notebook): archivo, filas, `load_id`, timestamp.

**Criterio de listo:** Archivos listados en OneLake; conteo de filas documentado en bitácora.

---

### Paso 8 — Ingesta datos abiertos territoriales

**Acción:**

1. Descargar CSV de indicadores Apartadó (y/o Urabá) desde [Uraba.org](https://uraba.org/datos/municipios/apartado).
2. Guardar en `bronze/open_uraba/` con README de fuente y fecha de extracción.
3. Opcional: API datos.gov.co población filtro Apartadó (`evm3-92yw`).

**Criterio de listo:** Al menos 2 conjuntos abiertos en Bronze con atribución en `docs/04`.

**Bitácora:** B-05.

---

### Paso 9 — Pipeline `pl_ingest_daily` (v1)

**Acción:**

1. Data Factory in Fabric: pipeline que copie archivos nuevos a Bronze o valide que existan.
2. Schedule: diario (horario nocturno simulado).
3. On failure: no continuar a Silver (diseño).

**Criterio de listo:** Una ejecución exitosa manual + captura Monitor.

---

## Fase 2 — Silver y calidad

### Paso 10 — Tablas Plata ventas

**Acción:**

1. Notebook `nb_plata_ventas` (repo: `fabric/notebooks/nb_plata_ventas.py`): Bronze `ventas_pos` → `plata_ventas_linea` + `plata_cuarentena_ventas`.
2. Reglas: excluir `status=void`, tipos numéricos, join maestros tienda/SKU, flags DQ.
3. Deduplicar `transaction_id` + `line_id`.

**Criterio de listo:** `COUNT` Plata + Cuarentena = Bronce; sin duplicados PK en Plata.

**Evidencia (2026-12-19, dt=2025-01-01):** Bronce=3060 \| Plata=2928 \| Cuarentena=132.

---

### Paso 11 — Tablas Silver inventario y OC

**Acción:** Misma lógica para `silver.inventory_daily` y `silver.purchase_order_line`.

---

### Paso 12 — Implementar 8 reglas DQ (doc 04)

**Acción:** DQ-01 a DQ-08; filas fallidas a `silver.quarantine_*`.

**Criterio de listo:** Reporte por ejecución: filas pass/fail; gate documentado.

**Bitácora:** B-06.

---

## Fase 3 — Gold y SQL

### Paso 13 — Dimensiones Gold

**Acción:** Crear `gold.dim_date`, `dim_store`, `dim_product` (ver doc 06).

**Criterio de listo:** Consultas JOIN sin huérfanos críticos.

---

### Paso 14 — Hechos Gold

**Acción:** `gold.fact_sales`, `fact_inventory_snapshot`; vistas métricas (cobertura, rotación simple).

**Criterio de listo:** Query de negocio ejemplo funciona: *top SKUs riesgo quiebre por tienda*.

**Bitácora:** B-07.

---

### Paso 15 — SQL endpoint

**Acción:** Guardar scripts `.sql` en repo `fabric/sql/gold/`; ejecutar validaciones documentadas.

---

## Fase 4 — Power BI

### Paso 16 — Semantic model

**Acción:**

1. Conectar a Gold (Direct Lake o Import según trial).
2. Relaciones estrella; medidas simples (`Ventas netas`, `Unidades`).
3. **Dos contextos:** pestaña operación (etiqueta sintético) vs territorio (abierto).

**Criterio de listo:** Modelo sin errores de relación.

---

### Paso 17 — Informes

**Acción:**

1. **Operativo:** riesgo stock, filtros tienda/fecha.
2. **Gerencial:** ventas por categoría/tienda (sintético etiquetado).
3. **Territorio:** indicadores Apartadó (oficial).

**Bitácora:** B-08.

---

## Fase 5 — DataOps

### Paso 18 — Git integration

**Acción:** Conectar workspace Dev al repo GitHub; commit de notebooks/pipelines.

---

### Paso 19 — Deployment pipeline

**Acción:** Dev → Test → Prod; checklist release (doc 07).

**Bitácora:** B-09.

---

### Paso 20 — Cierre portafolio

**Acción:**

1. Completar tablas bitácora B-01…B-10.
2. Video o GIF demo 3 min.
3. Post LinkedIn con aviso sintéticos + link repo.
4. Actualizar perfil GitHub.

**Bitácora:** B-10.

---

# Parte III — Calendario sugerido (8 semanas, 4–8 h/semana)

| Semana | Pasos | Entregable |
|--------|-------|------------|
| 1 | 1–5 | Workspace + Lakehouse |
| 2 | 6–8 | Bronze completo |
| 3 | 9–11 | Silver |
| 4 | 12 | DQ |
| 5 | 13–15 | Gold + SQL |
| 6 | 16–17 | Power BI |
| 7 | 18–19 | DataOps |
| 8 | 20 | Demo + publicación |

---

# Parte IV — Checklist pre-entrevista

- [ ] Política doc 13 mencionada en README  
- [ ] Puedo explicar medallón y 3 fuentes Bronze  
- [ ] Muestro una regla DQ y qué pasa si falla  
- [ ] Diferencio sintético vs DANE/ICFES en un informe  
- [ ] Tengo captura de pipeline Monitor exitoso  

---

# Referencias

- Repositorio local: `C:\Users\Edwin Trujillo\uraba-supply-analytics`  
- GitHub objetivo: `https://github.com/etrumes/uraba-supply-analytics`  
- Documentación índice: `README.md` en el repo  

---

*Documento generado para impresión/PDF. Proyecto académico de portafolio — ingeniería de datos.*