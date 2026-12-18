# Datos sintéticos — Urabá Supply Analytics

**Clase:** `synthetic` · **Sistema:** `rur_synthetic_generator` · **Solo demostración.**

## Requisitos

- Python 3.10+ (stdlib únicamente; no hay `pip install` obligatorio).

## Uso

Ruta del proyecto: `C:\Users\Edwin Trujillo\Documents\uraba-supply-analytics`

Desde la raíz del repositorio:

```powershell
python data/synthetic/generate_synthetic.py --seed 42 --days 90
```

Salida por defecto: `data/synthetic/output/`

### Estructura generada (alineada a Fabric)

```text
output/
  maestros/
    store_master.csv
    product_master.csv
  bronce/
    ventas_pos/dt=YYYY-MM-DD/ventas_pos_YYYY-MM-DD.csv
    inventario_diario/dt=YYYY-MM-DD/inventario_diario_YYYY-MM-DD.csv
    ordenes_compra/dt=YYYY-MM-DD/ordenes_compra_YYYY-MM-DD.csv
  manifest_generacion.json
```

Cada CSV incluye un sidecar `*.csv.meta.json` con `data_authenticity_class`, `generator_version` y `seed`.

## Parámetros documentados (v1)

| Parámetro | Valor por defecto | Notas |
|-----------|-------------------|--------|
| `--seed` | `42` | Reproducibilidad (política doc 13) |
| `--days` | `90` | Usar `365` para 12 meses |
| `--start-date` | `2025-01-01` | |
| Tiendas | 8 fijas Urabá | Ver `STORES` en el script |
| Anomalías DQ | ~2 % duplicados POS, negativos controlados | `--no-inject-anomalies` para desactivar |

## Contratos

Columnas según [docs/04-data-sources-and-contracts.md](../../docs/04-data-sources-and-contracts.md).

## Cargar en Microsoft Fabric

Sube el contenido de `output/bronce/...` a las mismas rutas en `lh_uraba_supply` → **Files**, o usa un trabajo de copia en un pipeline posterior.