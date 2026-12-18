# 00 — Resumen ejecutivo

## Qué es

**Urabá Supply Analytics** es una iniciativa de datos (proyecto de portafolio con narrativa empresarial) para una cadena regional de abastecimiento minorista en el **Urabá antioqueño**. Unifica ventas, inventario y órdenes a proveedores en **Microsoft Fabric**, con gobierno básico y entrega analítica en **Power BI**.

## Problema de negocio (una frase)

La organización no puede anticipar **quiebres de stock** ni **exceso de inventario** a tiempo porque opera con archivos dispersos, criterios distintos por tienda y reportes manuales con retraso de varios días.

## Solución propuesta

- **Plataforma:** Microsoft Fabric (OneLake, Lakehouse, pipelines, SQL analytics, Power BI).
- **Patrón:** arquitectura **medallón** (Bronze → Silver → Gold) con **DataOps** (Git, ambientes Dev/Test/Prod, calidad mínima automatizada).
- **Entregables analíticos:** tablero operativo (reabastecimiento) y tablero gerencial (ventas, margen, rotación).

## Valor esperado (mensurable en el alcance del portafolio)

| KPI | Línea base (as-is) | Objetivo (to-be) |
|-----|--------------------|------------------|
| Latencia de datos de ventas | 3–5 días (Excel) | &lt; 24 h (batch diario; diseño listo para intradía) |
| Tiendas con vista unificada de stock | 0 % | 100 % en dataset Gold |
| Reglas de calidad documentadas y ejecutadas | Ninguna | ≥ 8 reglas en Silver |
| Tiempo de incorporar una nueva tienda (proceso) | No definido | Playbook documentado + pipeline parametrizado |

## Alcance del portafolio (MVP)

**Incluye:** 3 fuentes sintéticas/abertas, 5–8 tiendas ficticias, 12 meses de historia, modelo dimensional Gold, 2 reportes Power BI, deployment pipeline Fabric, documentación completa.

**No incluye (v1):** ML de demanda, integración ERP real, tiempo real con streaming, certificación Azure pagada.

## Autenticidad de los datos (declaración)

La **operación comercial** (POS, inventario, compras) es **sintética** y sirve únicamente para **demostración de competencias** técnicas. Los **indicadores territoriales** del Urabá/Apartadó provienen de **datos abiertos oficiales** (vía fuentes documentadas). Política completa: [13-policy-synthetic-data-and-authenticity.md](13-policy-synthetic-data-and-authenticity.md).

## Alineación con rol Data Engineer (oferta tipo Comfama)

| Competencia solicitada | Evidencia en el proyecto |
|------------------------|---------------------------|
| Microsoft Fabric | Workspace, Lakehouse, pipelines, SQL endpoint, deployment |
| SQL | Transformaciones y modelo estrella en T-SQL |
| Power BI | Semantic model + informes |
| Integración / despliegue | Pipelines de ingesta y promoción entre ambientes |
| DataOps | Git, CI conceptual, pruebas de calidad, runbooks |

## Próximo paso

Aprobación del alcance en [03-requirements.md](03-requirements.md) y ejecución según [09-roadmap.md](09-roadmap.md).