# 12 — Catálogo ampliado de proyectos factibles (Apartadó / Urabá)

Criterios de **factibilidad** para estudiante 10.º semestre, sin cert Azure, con Microsoft Fabric trial:

| Nivel | Significado |
|-------|-------------|
| **F1** | 2–4 semanas; fuentes pequeñas o CSV; bajo riesgo técnico |
| **F2** | 4–8 semanas; APIs con filtros o varias fuentes; requiere incremental/DQ |
| **F3** | 8+ semanas o datasets masivos; solo con alcance acotado |

**DIVIPOLA Apartadó:** `05045` (útil para filtros SIVIGILA y similares).

---

## Matriz rápida (elige por fila)

| ID | Proyecto | Factible | Fabric/SQL/PBI | Datos abiertos clave | Alineación vacante Data Engineer |
|----|----------|----------|----------------|----------------------|----------------------------------|
| A | Supply retail + contexto territorial (híbrido) | F2 | ★★★★★ | Uraba.org + sintético | Máxima |
| B | Urabá Indicadores 360 | F1 | ★★★☆☆ | Uraba.org CSV | Media |
| C | Compras públicas Apartadó | F2 | ★★★★☆ | SECOP `p6dx-8zbt` | Alta |
| D | Educación y talento Urabá | F1 | ★★★☆☆ | Uraba.org / ICFES | Media |
| E | Retail 100 % sintético | F2 | ★★★★★ | Ninguno | Alta técnica |
| **F** | **Agroexportación banano Urabá** | **F1–F2** | ★★★★☆ | MADR `gaic-b8aw`, `rfip-pkv5`; anuario agro Antioquia PDF | Alta (sector local) |
| **G** | **Clima + agro (lluvia / riesgo cultivo)** | **F2** | ★★★★☆ | IDEAM estaciones `hp9r-jxuu` + precip `s54a-sgyg` **filtrado** | Alta |
| **H** | **Vigilancia epidemiológica Urabá** | **F1** | ★★★☆☆ | SIVIGILA `4hyg-wa9d` (OData) filtro municipio | Media-alta |
| **I** | **Riesgo y emergencias subregión Urabá** | **F2** | ★★★☆☆ | DAGRAN histórico (ArcGIS FeatureServer) | Media (GIS+) |
| **J** | **SECOP los 11 municipios Urabá** | **F2** | ★★★★☆ | SECOP multi-municipio | Alta |
| **K** | **Comercio urbano OSM + población** | **F1–F2** | ★★★☆☆ | OpenStreetMap Overpass + Uraba.org | Media |
| **L** | **Precios abastecimiento (SIPSA)** | **F2** | ★★★★☆ | Microdatos DANE SIPSA-A (ZIP) | Alta (retail/agro) |
| **M** | **Red vial Urabá + logística** | **F2** | ★★★☆☆ | Gobernación ArcGIS Circular 10 / infra | Media |
| **N** | **Panel “municipio inteligente” mini** | **F1** | ★★★★☆ | Uraba.org + SECOP Apartadó + SIVIGILA | Máxima narrativa local |

---

## Detalle por opción nueva

### F — Inteligencia de agroexportación (banano Urabá)

**Problema:** productores y cadenas no integran en un solo tablero **exportaciones**, **toneladas** y **tendencia** frente al contexto departamental (Urabá concentra banano exportación en Antioquia).

**Fuentes:**
- [Exportaciones agrícolas MADR](https://www.datos.gov.co/resource/gaic-b8aw.json) — filtrar `departamento='ANTIOQUIA'` y productos banano/plátano.
- [Anuario agropecuario Antioquia 2023 (PDF)](https://www.antioquia.gov.co/images/PDF2/Agricultura/2024/anuario-estadistico-agropecuario-ano-2023.pdf) — tablas subregión Urabá (carga manual puntual a Bronze, documentada).

**MVP Fabric:** Bronze API + tabla manual; Silver normalización; Gold series tiempo; Power BI tendencia exportación.

**Factible F1** si solo Antioquia + 3–5 años; **F2** si combinas con clima (G).

---

### G — Clima y precipitación (Apartadó / Urabá)

**Problema:** apoyar decisiones agro/logística con **lluvia acumulada** por estación cercana.

**Fuentes:**
- Catálogo estaciones IDEAM [`hp9r-jxuu`](https://www.datos.gov.co/resource/hp9r-jxuu.json) — `$where=municipio='APARTADO'` (validar nombre exacto en catálogo).
- Precipitación [`s54a-sgyg`](https://www.datos.gov.co/resource/s54a-sgyg.json) — **obligatorio:** filtrar por `codigoestacion` + rango fechas + `$limit`; el dataset completo es enorme.

**Riesgo:** volumen → mitigar con **incremental diario** y solo 1–2 estaciones.

**Encaje DE:** ingesta API, partición por fecha, DQ de valores anómalos.

---

### H — Salud pública municipal (SIVIGILA)

**Problema:** visualizar eventos prioritarios en **Apartadó** y comparar con subregión (opcional).

**Fuente:** [Vigilancia en salud `4hyg-wa9d`](https://www.datos.gov.co/api/odata/v4/4hyg-wa9d) — filtro `cod_mun_o eq 5045` (validar código en metadata).

**MVP:** Gold por semana epidemiológica; PBI mapa/tendencia; frecuencia anual batch.

**Factible F1** para un municipio y pocos eventos (dengue, IRA, etc.).

---

### I — Emergencias y gestión del riesgo (DAGRAN)

**Problema:** concentrar histórico de **eventos de desastre** en municipios del Urabá para planeación.

**Fuente:** [Histórico emergencias DAGRAN](https://open-data-gobantioquia.hub.arcgis.com/) — FeatureServer con campo `MUNICIPIO` / `Subregion`.

**MVP:** ingesta GeoJSON paginada (máx 2000 reg/query); Silver limpieza; Gold agregados por municipio-año; mapa PBI.

**Factible F2**; demuestra integración **geoespacial** (plus en CV).

---

### J — Contratación pública subregión Urabá (11 municipios)

Igual que opción C, ampliada: Turbo, Carepa, Chigorodó, Necoclí, etc.

**Fuente:** `p6dx-8zbt` con `$where` múltiple o varias cargas.

**MVP:** ranking entidades, modalidad, fases; pipeline incremental por mes.

---

### K — Tejido comercial abierto (OpenStreetMap + demografía)

**Problema:** estimar **densidad de comercios** vs población en Apartadó (proxy de dinámica retail sin POS real).

**Fuentes:**
- Overpass API OSM (shop=supermarket|convenience|clothes en bbox Apartadó).
- Población Uraba.org / DANE.

**MVP:** no requiere POS; buen **complemento** de A o sustituto si no quieres sintético.

**Factible F1–F2**; menos alineado a “inventario” pero muy creíble desde Apartadó.

---

### L — Precios y abastecimiento alimentario (SIPSA)

**Problema:** relacionar **precios mayoristas** (cadena agro) con departamento; referencia para retail.

**Fuente:** [Microdatos SIPSA-A DANE](https://microdatos.dane.gov.co/index.php/catalog/697) — ZIP semestral (elegir **un** semestre reciente, filtrar Antioquia en Silver).

**Factible F2**; archivos grandes → no descargar todo el histórico.

---

### M — Infraestructura vial y conectividad logística

**Problema:** apoyar análisis de **acceso** (red vial departamental) en subregión Urabá.

**Fuente:** [Datos Abiertos Antioquia — Circular 10](https://open-data-gobantioquia.hub.arcgis.com/datasets) y capas transporte.

**MVP:** Lakehouse con capas recortadas a Urabá; PBI mapa; opcional cruzar con exportaciones (F).

**Factible F2** si te interesa GIS; si no, puede consumir tiempo.

---

### N — “Gemelo ligero” municipal (recomendado si quieres máximo local)

**Problema:** un solo cuadro de mando para **Apartadó** con pilares: demografía, educación, salud, contratación.

**Fuentes:** Uraba.org (CSV) + SECOP Apartadó + SIVIGILA Apartadó — todas acotadas.

**MVP:** 4 pipelines pequeños, Gold conformed `dim_municipio`, PBI 4 páginas.

**Factible F1–F2**; narrativa excelente en entrevista desde tu ciudad; un poco menos “supply chain” pero **muy** demostrativo como ingeniero de datos territorial.

---

## Combinaciones híbridas (las más fuertes para tu perfil)

| Combo | Por qué |
|-------|---------|
| **A + F** | Retail/abastecimiento + banano/export (identidad Urabá) |
| **A + K** | Demanda retail sintética calibrada con OSM + población |
| **F + G** | Agro Urabá con clima (muy regional) |
| **N + C** | Municipal + transparencia (si apuntas también a sector público) |

---

## Proyectos poco factibles (evitar como MVP)

| Idea | Motivo |
|------|--------|
| IDEAM precipitación nacional sin filtros | Volumen extremo |
| SECOP completo Colombia | Necesita arquitectura incremental seria |
| Tiempo real / streaming | No requerido por vacante ni trial |
| Scraping sitios sin API legal clara | Riesgo y mantenimiento |

---

## Siguiente paso

Marca **2–3 IDs** (ej. A + F + N). Con eso actualizamos docs 01–05 con la opción ganadora o híbrido.