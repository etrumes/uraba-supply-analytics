# Datos abiertos — Urabá / Apartadó (Paso 8)

**Clase:** `official_open` / `aggregator_open` · **Solo contexto territorial** (no confundir con ventas sintéticas).

## Archivos descargados (2026-12-19)

### Uraba.org (agregador · CC BY-SA 4.0)

Citar: *Uraba.org, a partir de [fuente original citada en cada CSV]*.

| Archivo | Origen | Uso en el proyecto |
|---------|--------|--------------------|
| `uraba_org/municipio_apartado.csv` | [ficha Apartadó](https://uraba.org/datos/descargas/municipio-apartado.csv) | Contexto municipal completo |
| `uraba_org/poblacion_total_uraba.csv` | [población total](https://uraba.org/datos/descargas/poblacion-total.csv) | Demografía 11 municipios (DANE) |
| `uraba_org/pobreza_ipm_censal_uraba.csv` | [IPM](https://uraba.org/datos/descargas/pobreza-ipm-censal.csv) | Pobreza multidimensional (DNP) |
| `uraba_org/saber11_global_promedio_uraba.csv` | [Saber 11](https://uraba.org/datos/descargas/saber11-global-promedio.csv) | Educación / talento (ICFES) |

### datos.gov.co (oficial · API Socrata)

| Archivo | Dataset ID | Filtro |
|---------|------------|--------|
| `datos_gov_co/poblacion_antioquia_apartado_evm3-92yw.csv` | `evm3-92yw` | Municipio Apartadó |
| `datos_gov_co/secop2_procesos_apartado_p6dx-8zbt.csv` | `p6dx-8zbt` | `ciudad_entidad = Apartadó` (muestra) |

## Subir a Microsoft Fabric

Destino en lakehouse `lh_uraba_supply`:

```text
Files/bronce/datos_abiertos_uraba/
  uraba_org/
  datos_gov_co/
  extracted_at=2026-12-19/
```

1. En Fabric → Files → `bronce/datos_abiertos_uraba/`.
2. Crear subcarpetas `uraba_org` y `datos_gov_co` (opcional pero recomendado).
3. **Cargar** estos CSV desde:
   `C:\Users\Edwin Trujillo\Documents\uraba-supply-analytics\data\open_uraba\`

## Regenerar

Ver `metadata/extraccion_2026-12-19.json` (URLs usadas).