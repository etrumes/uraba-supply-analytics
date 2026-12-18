# 11 — Datos abiertos (Apartadó / Urabá) y opciones de portafolio

**Autor del contexto:** Edwin Alonso Trujillo Mesa  
**Ubicación:** Apartadó, Antioquia, Colombia  
**GitHub:** [github.com/etrumes](https://github.com/etrumes)  
**LinkedIn:** [linkedin.com/in/edwin-alonso-trujillo-mesa-72624b13b](https://www.linkedin.com/in/edwin-alonso-trujillo-mesa-72624b13b)

---

## 1. Perfil profesional (estado actual)

| Canal | Hallazgo | Implicación para el portafolio |
|-------|----------|--------------------------------|
| GitHub | Cuenta activa, **0 repos públicos** aún | El repo `uraba-supply-analytics` debe ser el **primer proyecto visible** con README bilingüe corto + docs |
| LinkedIn | URL confirmada; bio detallada no verificada automáticamente | Alinear titular: *Estudiante Ing. Sistemas \| Data Engineering (Fabric)* + link al repo |
| Bio GitHub | Administrativo + comercial + tecnología | Narrar proyectos que mezclen **negocio regional + datos** |

---

## 2. Fuentes abiertas útiles desde Apartadó

### A. [Uraba.org](https://uraba.org/datos/municipios/apartado) (recomendada para arrancar)

- Indicadores **municipales** (11 municipios del Urabá), con **CSV descargable** por indicador.
- Fuentes primarias citadas: **DANE**, **ICFES**, **DNP TerriData**.
- Licencia agregador: **CC BY-SA 4.0** (citar Uraba.org + fuente original).
- Apartadó: ~**125.881** hab. (proyección 2026), hub comercial regional.

**Uso en Fabric:** ingesta HTTP → Bronze `Files/` o tablas vía pipeline Copy; frecuencia **mensual/trimestral** según indicador.

### B. [Portal Nacional datos.gov.co](https://www.datos.gov.co) (API Socrata)

Patrón: `https://www.datos.gov.co/resource/{ID}.json`

| ID | Dataset | Relevancia Apartadó |
|----|---------|---------------------|
| `evm3-92yw` | Población Antioquia censo 2018 por edad/sexo/área | Filtrar `nombremunicipio='Apartadó'` |
| `p6dx-8zbt` | SECOP II procesos de contratación | Filtrar `ciudad_entidad='Apartadó'` (y Urabá) |
| `jbjy-vk9h` / `p8vk-huva` | Contratos electrónicos SECOP | Alcaldía / entidades locales |
| `kgxf-xxbe` (hist.) | ICFES Saber 11 | Colegios municipio (validar vigencia) |

**Token:** opcional (`X-App-Token`); para portafolio usar `$limit` + filtros `$where`.

Ejemplo:

```text
https://www.datos.gov.co/resource/p6dx-8zbt.json?$where=ciudad_entidad='Apartadó'&$limit=1000
```

### C. [Datos Abiertos Gobernación de Antioquia](https://www.antioquia.gov.co/datos-abiertos-gobernacion-de-antioquia)

- Hub ArcGIS: `open-data-gobantioquia.hub.arcgis.com` — búsqueda OGC API Records.
- Temas: infraestructura, ambiente, catastro (según capas publicadas).

### D. DANE directo

- Proyecciones municipales, DIVIPOLA — referenciadas por Uraba.org; útil para **dimensiones territoriales** y series de población.

### E. Catálogo comunitario APIs Colombia

- [AmunM9/datos-gov-co-api-catalog](https://github.com/AmunM9/datos-gov-co-api-catalog) — índice de IDs frecuentes.

---

## 3. Opciones de proyecto (comparativa)

Criterios: alineación vacante **Data Engineer Fabric**, uso de **datos abiertos**, narrativa **Apartadó/Urabá**, factibilidad estudiante **sin cert Azure**.

| Opción | Nombre corto | Datos | Alineación oferta | Dificultad | Destaca en CV |
|--------|--------------|-------|-------------------|------------|-------------|
| **A** | **Urabá Supply Analytics (híbrido)** | Sintético POS/inventario + **abiertos** (población, IPM, ICFES vía Uraba.org) | ★★★★★ | Media | Fabric + SQL + PBI + DataOps + contexto local |
| **B** | **Urabá Indicadores 360** | Solo Uraba.org + datos.gov.co | ★★★☆☆ | Baja–media | Análisis territorial, menos “supply chain” |
| **C** | **Compras Públicas Apartadó (SECOP)** | `p6dx-8zbt`, contratos | ★★★★☆ | Media–alta | Ingesta API volumen, incremental, muy “ingeniero datos” |
| **D** | **Educación y talento Urabá** | ICFES + TerriData (CSV Uraba.org) | ★★★☆☆ | Baja | Social/educación; complementario |
| **E** | **Retail puro sintético** | Solo generado | ★★★★★ | Media | Máxima alineación rol pero **sin** storytelling local abierto |

---

## 4. Recomendación (ingeniero senior)

### Opción **A — Híbrido** (evolución del diseño actual docs 00–10)

**Problema refinado:**  
En Apartadó, cadenas de abastecimiento no solo fallan por operación interna: la **demanda territorial** (crecimiento poblacional, IPM, estacionalidad regional) no está en el mismo sistema que ventas e inventario.

**Fuentes:**

| Tipo | Fuente | Capa |
|------|--------|------|
| Operacional (sintética) | POS, inventario, OC | Bronze → Gold hechos |
| Contexto territorial (abierta) | Uraba.org CSV + DANE vía datos.gov.co | Bronze `open_uraba_*` → `dim_territory_metrics` |
| Opcional fase 2 | SECOP Apartadó (compras públicas alimentos/salud) | Enriquecimiento |

**Por qué:** cumple la vacante Comfama/Fabric **y** demuestra ingesta real desde **tu ciudad**, con atribución y contratos de datos documentados.

---

## 5. Próximas decisiones (Edwin)

1. ¿Opción **A** (híbrido), **B**, **C** u otra combinación?
2. ¿Publicar repo en `github.com/etrumes/uraba-supply-analytics` cuando exista código?
3. ¿Registrar **App Token** en datos.gov.co para pipelines con más volumen?

---

## 6. Actualización de documentos si eliges A

| Documento | Cambio |
|-----------|--------|
| 01 problem-statement | Mencionar Apartadó y datos abiertos territoriales |
| 04 data contracts | Añadir contratos `open_population`, `open_terridata` |
| 05 architecture | Pipeline `pl_ingest_open_data_uraba` |
| 09 roadmap | Fase 1b: primera carga CSV Uraba.org |