# Artefactos Microsoft Fabric

Workspace: **`uraba-supply-dev`** · Lakehouse: **`lh_uraba_supply`**

## Notebooks (fuente en Git)

Los `.py` en `notebooks/` son la **fuente versionada**. En Fabric se pegan por bloques en celdas PySpark (ver comentarios `# %% Celda N` en cada archivo).

| Archivo | Paso | Salida (tablas Delta) |
|---------|------|------------------------|
| `notebooks/nb_plata_ventas.py` | 10 | `plata_ventas_linea`, `plata_cuarentena_ventas` |

### Evidencia Paso 10 (dt=2025-01-01)

Ejecución `nb_plata_ventas` en Fabric (2026-12-19):

```text
Bronce=3060 | Plata=2928 | Cuarentena=132
```

Rutas Bronze en OneLake: `Files/bronce/ventas_pos/dt=2025-01-01/`, maestros en `Files/bronce/maestros/`.

## Convención de nombres

- Carpetas en Files: español (`bronce`, `plata`, `oro`).
- Tablas SQL: sin tildes (`plata_*`, `oro_*`).

## Próximos artefactos

- `nb_plata_inventario.py`, `nb_plata_ordenes_compra.py` (Paso 11)
- `sql/gold/` (Paso 15)