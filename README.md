# Urabá Supply Analytics

Proyecto de portafolio — **Data Engineering con Microsoft Fabric y prácticas DataOps**.

### Aviso de autenticidad de datos

Por limitaciones de acceso a datos comerciales confidenciales, la **capa operacional** (ventas POS, inventario, órdenes de compra) usa **datos sintéticos** reproducibles **solo para demostrar conocimientos** de ingeniería de datos. La **capa territorial** usa **datos abiertos** oficiales (DANE, ICFES, DNP, etc.) con atribución. Detalle: [Política de sintéticos y autenticidad](docs/13-policy-synthetic-data-and-authenticity.md).

## Estado

| Fase | Estado |
|------|--------|
| Descubrimiento y diseño | Documentado en `docs/00`–`13` |
| Workspace Fabric + Lakehouse (dev) | `uraba-supply-dev` / `lh_uraba_supply` |
| Generador sintéticos v1 | `data/synthetic/` (salida local ignorada por Git) |
| Bronze OneLake (muestra + abiertos) | Cargado en Fabric; copia abiertos en `data/open_uraba/` |
| Plata ventas (notebook) | Validado — ver [fabric/README.md](fabric/README.md) |
| Plata inventario / OC + Oro + PBI | Pendiente |

## Documentación

La documentación sigue el ciclo de vida típico de un proyecto de datos empresarial:

| # | Documento | Propósito |
|---|-----------|-----------|
| 00 | [Resumen ejecutivo](docs/00-executive-summary.md) | Visión para negocio y reclutadores |
| 01 | [Planteamiento del problema](docs/01-problem-statement.md) | Por qué existe el proyecto |
| 02 | [Descubrimiento](docs/02-discovery-workshop.md) | Preguntas y respuestas con negocio |
| 03 | [Requerimientos](docs/03-requirements.md) | Funcionales y no funcionales |
| 04 | [Fuentes y contratos de datos](docs/04-data-sources-and-contracts.md) | Origen, calidad, SLA |
| 05 | [Arquitectura](docs/05-architecture.md) | Conceptual, lógica, física (Fabric) |
| 06 | [Modelo de datos](docs/06-data-model.md) | Medallón y modelo dimensional |
| 07 | [DataOps y despliegue](docs/07-dataops-and-deployment.md) | Git, ambientes, releases |
| 08 | [Gobierno y seguridad](docs/08-governance-and-security.md) | Acceso, linaje, PII |
| 09 | [Roadmap](docs/09-roadmap.md) | Fases, hitos, criterios de done |
| 10 | [Riesgos y supuestos](docs/10-risks-and-assumptions.md) | Registro vivo |
| 11 | [Datos abiertos Apartadó / opciones](docs/11-open-data-options-apartado.md) | Fuentes reales + alternativas de proyecto |
| 12 | [Catálogo ampliado factible](docs/12-expanded-portfolio-options.md) | 14 ideas con nivel F1–F3 y fuentes |
| 13 | [Política sintéticos y autenticidad](docs/13-policy-synthetic-data-and-authenticity.md) | Divulgación obligatoria y etiquetado |

## Autor

Edwin Trujillo — Ingeniería de Sistemas (10.º semestre). Proyecto de aprendizaje y portafolio alineado a vacantes **Data Engineer Microsoft Azure / Fabric**.

## Licencia

Documentación y código (cuando exista): uso educativo / portafolio.