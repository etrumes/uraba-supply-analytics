# 01 — Planteamiento del problema

## Contexto organizacional (ficticio, realista)

**Red Urabá Retail (RUR)** opera 8 puntos de venta en Apartadó, Turbo, Carepa y municipios aledaños. Compra a 15–20 proveedores locales y regionales (abarrotes, lácteos, cárnicos). El área comercial y logística depende de:

- POS exportado a CSV por tienda
- Conteos de inventario en hojas de cálculo
- Órdenes a proveedor en formatos distintos por comprador

No existe un **repositorio analítico central** ni un equipo de datos formal; un analista de sistemas consolidaba reportes los fines de semana.

## Síntomas (dolor observable)

1. **Stockouts frecuentes** en productos de alta rotación (leche, huevos, arroz), especialmente después de puente festivo o feria regional.
2. **Sobre-stock** en productos de baja rotación → capital inmovilizado y mermas.
3. **Discrepancias** entre “lo que dice el POS” y “lo que hay en bodega” sin trazabilidad.
4. **Decisiones de compra reactivas** basadas en intuición del encargado de tienda.
5. **Imposibilidad de comparar** desempeño entre tiendas con definiciones homogéneas de KPI.

## Problema raíz (formulación para ingeniería de datos)

> La ausencia de una **cadena de datos integrada, gobernada y reproducible** impide medir la salud del inventario y la demanda con la misma semántica en todas las tiendas, lo que degrada disponibilidad, margen y confianza en los números.

Esto no se resuelve solo con “un dashboard”: requiere **ingesta confiable**, **modelo de negocio compartido**, **calidad** y **despliegue controlado** — el núcleo del rol Data Engineer.

## Objetivos de negocio (OKR simplificado)

| Objetivo | Resultado clave |
|----------|-----------------|
| O1 — Visibilidad | Un solo conjunto de KPIs de inventario y ventas para todas las tiendas |
| O2 — Velocidad | Datos de ventas del día D disponibles para análisis en D+1 |
| O3 — Confiabilidad | Errores de carga detectados antes de publicar a Gold |
| O4 — Escalabilidad | Incorporar una tienda nueva sin reescribir pipelines a mano |

## Objetivos técnicos (derivados)

- Implementar medallón en Fabric con **linaje documentado**.
- Exponer **SQL endpoint** Gold para Power BI y consumo futuro.
- Establecer **DataOps** mínimo viable (Git + ambientes + checklist de release).
- Mantener **costo en trial / capa gratuita** adecuado a portafolio estudiantil.

## Anti-objetivos (qué NO perseguimos en v1)

- Reemplazar el ERP o el POS.
- Predicción avanzada de demanda (propuesto en fase 2).
- Gobierno corporativo multi-tenant a escala multinacional.

## Criterio de éxito del proyecto (portafolio)

Un reclutador o líder técnico puede, en **15 minutos**:

1. Leer este planteamiento y los requerimientos.
2. Ver el diagrama de arquitectura y el modelo dimensional.
3. Entender cómo se despliega y cómo se valida calidad.
4. Opcionalmente ver una demo en Fabric / capturas de Power BI.

## Relación con la vacante

La oferta pide diseño e implementación **DataOps** en entornos **Microsoft Fabric**, coordinación y soporte técnico. Este proyecto demuestra **diseño previo** (este paquete de docs) antes de codificar — comportamiento esperado de un ingeniero senior.