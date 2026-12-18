# 09 — Roadmap

## Fase 0 — Diseño (actual)

| Hito | Entregable | Estado |
|------|------------|--------|
| 0.1 | Problem statement + discovery | Hecho |
| 0.2 | Requerimientos + arquitectura | Hecho |
| 0.3 | Modelo + DataOps + gobierno | Hecho |
| 0.4 | Revisión “¿listo para Fabric?” checklist abajo | Pendiente tu OK |

**Checklist antes de codificar:**

- [ ] ¿La problemática te convence para contarla en entrevista?
- [ ] ¿Tienes cuenta Microsoft apta para trial Fabric?
- [ ] ¿Semanas disponibles por semestre (4–8 h/semana)?

---

## Fase 1 — Fundación Fabric (semana 1–2)

- Crear workspaces Dev/Test/Prod (o Dev solo al inicio).
- Lakehouse `lh_uraba_supply`, carpetas Bronze.
- Generador de datos sintéticos según doc 04.
- Primera pipeline `pl_ingest_daily` manual exitosa.

**Done cuando:** archivos Bronze particionados por fecha visibles en OneLake.

---

## Fase 2 — Silver + calidad (semana 3–4)

- Tablas Silver y reglas DQ-01..08.
- Cuarentena y reporte de calidad.
- Schedules diarios.

**Done cuando:** un día completo pasa DQ y queda documentado en `ops`.

---

## Fase 3 — Gold + SQL (semana 5)

- Dims y facts según doc 06.
- Vistas para métricas de cobertura y rotación.
- Consultas SQL de validación guardadas en repo.

**Done cuando:** consulta de negocio ejemplo (“top 20 SKUs riesgo quiebre tienda X”) funciona en SQL endpoint.

---

## Fase 4 — Power BI (semana 6)

- Semantic model + informe operativo + gerencial.
- Guía de usuario 1 página.

**Done cuando:** informes leen Gold sin transformaciones ad hoc en Power Query.

---

## Fase 5 — DataOps (semana 7–8)

- Git integrado.
- Deployment pipeline Dev→Test→Prod.
- Video o GIF 3 min demo para LinkedIn.

**Done cuando:** criterios doc 03 sección 4 todos marcados.

---

## Fase 6 — Opcional (post-MVP)

- DP-600 study path / examen.
- PySpark en Silver.
- Forecast demanda (ML).
- Warehouse dedicado si el caso crece.

---

## Hitos para postulación

| Fecha orientativa | Acción |
|-------------------|--------|
| Al terminar Fase 3 | Actualizar CV + bullet Fabric/SQL |
| Al terminar Fase 5 | Publicar repo + post LinkedIn con problema/solución |
| Postulación Comfama | Adjuntar link GitHub + capturas PBI; honestidad “proyecto académico/portafolio” |