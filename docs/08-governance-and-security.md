# 08 — Gobierno y seguridad

## 1. Clasificación de datos

| Clase | Ejemplos en proyecto | Tratamiento |
|-------|----------------------|-------------|
| Público / sintético | Ventas agregadas ficticias | Repo y Fabric Dev |
| Interno | Maestros producto/tienda | Workspace restringido |
| Confidencial | N/A en v1 (sin PII clientes) | — |
| Restringido | Credenciales Fabric | Key vault / env local, nunca Git |

---

## 2. Roles Fabric (modelo objetivo)

| Rol Fabric | Miembro | Permisos |
|------------|---------|----------|
| Admin | Edwin (portafolio) | Workspace config |
| Member | (futuro equipo datos) | Editar Dev |
| Contributor | Analista negocio | Test read, PBI publish Test |
| Viewer | Gerencia | Prod PBI solo lectura |

---

## 3. Row-Level Security (Power BI)

| Rol PBI | Filtro | Usuario ejemplo |
|---------|--------|-----------------|
| `RegionalManager` | sin filtro | Gerente |
| `StoreManager` | `[store_code] = USERPRINCIPALNAME()` mapeo | Encargado tienda |

*v1: documentar roles y DAX; implementar si el trial permite cuentas múltiples.*

---

## 4. Linaje y metadata

- Cada tabla Silver/Gold incluye columnas de linaje: `load_id`, `source_system`, `updated_at_utc`.
- Documentar en README de `fabric/` el flujo Bronze→Gold (enlaza doc 05).

---

## 5. Retención

| Capa | Retención MVP |
|------|---------------|
| Bronze | 90 días rolling (diseño) |
| Silver/Gold | 12 meses negocio |
| Logs ops | 30 días |

---

## 6. Cumplimiento

- Datos sintéticos → sin Habeas Data de clientes reales.
- Si en el futuro hay datos reales: actualizar este documento con base legal y DPIA simplificada.

---

## 7. Secretos

- No commitear tokens, connection strings, `tenant_id` reales en capturas públicas.
- Usar `.gitignore` para `*.env`, credenciales locales.