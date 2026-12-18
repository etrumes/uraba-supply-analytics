# 07 — DataOps y despliegue

## 1. Principios DataOps del proyecto

1. **Todo como código:** pipelines, notebooks, definiciones SQL versionados en Git.
2. **Ambientes aislados:** Dev experimenta; Test valida; Prod alimenta Power BI oficial.
3. **Quality gates:** sin paso a Gold si DQ crítico falla.
4. **Releases repetibles:** mismo commit promovido, no “clicks mágicos” sin registro.
5. **Documentación junto al código:** este repositorio es parte del entregable.

---

## 2. Estructura de repositorio (objetivo implementación)

```
uraba-supply-analytics/
  docs/                 # Este paquete
  fabric/
    pipelines/          # Definiciones exportadas / JSON
    notebooks/
    sql/
      silver/
      gold/
  data/
    synthetic/          # Generador y muestras
  powerbi/              # PBIP si aplica
  .github/
    workflows/          # CI ligero (lint docs, validar scripts)
```

---

## 3. Flujo Git

| Rama | Uso |
|------|-----|
| `main` | Refleja Prod (protegida) |
| `develop` | Integración hacia Test |
| `feature/*` | Trabajo individual |

**Commits:** Conventional Commits (`feat:`, `docs:`, `fix:`).

---

## 4. Fabric Git integration

1. Conectar workspace **Dev** al repo GitHub.
2. Sincronizar Lakehouse, notebooks, pipelines.
3. Evitar editar directamente en Prod sin pasar por pipeline.

---

## 5. Deployment pipeline (Fabric)

| Stage | Workspace | Validación |
|-------|-----------|------------|
| Development | `rur-analytics-dev` | Desarrollo libre |
| Test | `rur-analytics-test` | Smoke: 1 día datos + DQ |
| Production | `rur-analytics-prod` | Aprobación manual Edwin + checklist |

**Artefactos promovidos:** Lakehouse, pipelines, semantic model (según soporte trial).

---

## 6. Runbook — Release a Prod

1. Verificar CI verde y PR aprobado.
2. Ejecutar deployment pipeline Dev→Test.
3. En Test: correr `pl_ingest_daily` + `pl_gold_build` para fecha de prueba.
4. Validar conteos: ventas Silver vs Gold ±0.
5. Revisar informe Power BI Test.
6. Aprobar promoción a Prod.
7. Ejecutar pipeline en Prod; capturar screenshot Monitor.
8. Tag Git `v1.x.x`.

---

## 7. Rollback

| Escenario | Acción |
|-----------|--------|
| Pipeline defectuoso | Desplegar commit anterior vía Git + redeploy |
| Datos Gold corruptos | Re-ejecutar Gold para partición afectada tras fix Silver |
| Modelo PBI roto | Restaurar versión semantic model desde Git |

---

## 8. CI (ligero, sin costo)

- Validar JSON/YAML de pipelines si se exportan.
- Ejecutar generador sintético en PR (smoke).
- Spellcheck opcional en `docs/`.

---

## 9. Coordinación y soporte (narrativa para CV)

Como único contributor se documentan:

- **Actas** de discovery (doc 02).
- **Checklist** de release (este doc).
- **FAQ** para usuario de negocio (Power BI: filtros, definiciones KPI).

En entrevista: ejemplificar cómo se **soportaría** a logística ante incidente (“pipeline falló → runbook paso 3”).