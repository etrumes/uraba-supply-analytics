# 13 — Política de autenticidad de datos y uso de datos sintéticos

**Proyecto:** Urabá Supply Analytics (opción A — híbrido)  
**Titular:** Edwin Alonso Trujillo Mesa  
**Ubicación de referencia:** Apartadó, Antioquia, Colombia  
**Vigencia:** Desde la creación del repositorio; aplica a todas las fases (diseño, implementación, demo y divulgación pública).

---

## 1. Propósito

Este documento deja **explícito** que parte del proyecto utiliza **datos sintéticos** únicamente para **demostrar conocimientos y competencias de ingeniería de datos** (Microsoft Fabric, SQL, Power BI, integración, despliegue y DataOps), en ausencia de acceso a datos operacionales propietarios de una cadena comercial real.

La política busca:

- Transparencia ante reclutadores, docentes y terceros.
- Cumplimiento ético (no suplantar cifras comerciales reales).
- Trazabilidad entre datos **simulados**, **oficiales** y **agregados**.

---

## 2. Alcance

Aplica a:

- Todos los artefactos del repositorio (`docs/`, `fabric/`, `data/`, `powerbi/`, publicaciones LinkedIn/GitHub).
- Demos en video, capturas de pantalla y presentaciones de portafolio.
- Respuestas en procesos de selección cuando se cite este proyecto.

No aplica a datos personales de terceros: el proyecto **no** incorpora PII real de clientes finales en la capa operacional sintética.

---

## 3. Definiciones

| Término | Significado en este proyecto |
|--------|------------------------------|
| **Dato sintético** | Generado por proceso documentado (script, semilla, reglas de negocio), sin copiar extractos confidenciales de un sistema productivo real. |
| **Dato oficial / abierto** | Publicado por entidad pública o bajo programa de datos abiertos (p. ej. DANE, ICFES, DNP, MinAgricultura, datos.gov.co), sujeto a licencia y atribución. |
| **Dato agregador** | Republicado por tercero con fuente citada (p. ej. Uraba.org), usado como canal de acceso con atribución al origen. |
| **Organización ficticia** | “Red Urabá Retail (RUR)” — entidad narrativa para el caso de uso; **no** representa una empresa existente salvo aclaración futura explícita. |

---

## 4. Política principal

### 4.1 Uso legítimo de sintéticos

**Se autoriza** el uso de datos sintéticos **solo** para:

1. Demostrar diseño e implementación de pipelines, modelo de datos, calidad, seguridad básica y DataOps.
2. Simular escenarios de negocio (stockouts, duplicados, rezagos de carga) de forma **reproducible**.
3. Completar un MVP de portafolio académico/profesional sin violar confidencialidad.

**No se autoriza** presentar datos sintéticos como:

- Cifras auditadas de ventas o inventario de una empresa real.
- Resultados de una consultoría o empleo previo sin autorización escrita.
- Evidencia de impacto económico medido en el mercado real.

### 4.2 Declaración obligatoria (divulgación)

En **README**, resumen ejecutivo y primera diapositiva de demo debe figurar —o enlazar— esta frase base:

> *Por limitaciones de acceso a datos comerciales confidenciales, la capa operacional (ventas POS, inventario y órdenes de compra) usa **datos sintéticos** generados de forma reproducible. La capa de **contexto territorial** emplea **datos abiertos** con fuente y licencia documentadas. El objetivo del proyecto es demostrar **ingeniería de datos**, no publicar métricas comerciales reales.*

### 4.3 Etiquetado técnico

Toda tabla o archivo en zona **Bronze/Silver/Gold** debe poder clasificarse con:

| Campo de linaje | Valor ejemplo |
|-----------------|---------------|
| `data_authenticity_class` | `synthetic` \| `official_open` \| `aggregator_open` |
| `source_system` | `rur_synthetic_generator` \| `datos_gov_co` \| `uraba_org` |
| `is_demonstration_only` | `true` para sintéticos; `false` para oficiales |
| `attribution_required` | texto de cita según licencia |

*(Implementación en fase de desarrollo; el contrato está definido aquí.)*

### 4.4 Mezcla en Power BI

Los informes deben **separar visualmente**:

- Página o filtro **“Operación (demostración — datos sintéticos)”**.
- Página **“Territorio (datos abiertos — fuente oficial)”**.

No combinar en un mismo KPI sin indicar la clase de autenticidad.

---

## 5. Inventario por capa (opción A)

| Dominio | Ejemplos | Clase | ¿Demostración? |
|---------|----------|-------|----------------|
| Ventas POS | `bronze/pos_sales` | Sintético | Sí |
| Inventario tienda | `bronze/inventory_snapshot` | Sintético | Sí |
| Órdenes de compra | `bronze/purchase_orders` | Sintético | Sí |
| Maestro producto/tienda (operacional) | catálogo RUR | Sintético | Sí |
| Población, IPM, educación | vía Uraba.org → DANE/ICFES/DNP | Oficial / agregador | No (contexto real) |
| Población municipio Antioquia | datos.gov.co | Oficial | No |

Actualizar esta tabla si se agregan fuentes (p. ej. SECOP, SIPSA).

---

## 6. Generación de sintéticos (reproducibilidad)

Cuando exista el generador en `data/synthetic/`:

1. **Semilla fija** documentada en README para repetir mismos archivos.
2. **Versión** del generador en cada carga (`generator_version` en metadata).
3. Reglas documentadas: número de tiendas, SKU, tasa de errores DQ, estacionalidad.
4. Prohibido mezclar filas copiadas manualmente de hojas reales de terceros sin permiso.

---

## 7. Datos abiertos oficiales

Para clase `official_open` o `aggregator_open`:

1. Registrar URL, dataset ID, fecha de extracción y licencia en `04-data-sources-and-contracts.md`.
2. Mantener atribución en README y pie de informe Power BI.
3. No alterar valores en Silver sin documentar transformación (agregación y limpieza permitidas).

---

## 8. Comunicación en procesos de selección

El titular del proyecto **se compromete** a:

- Decir claramente “portafolio con capa sintética” si preguntan por la empresa o las cifras de ventas.
- Enfatizar habilidades demostradas: Fabric, SQL, PBI, DataOps, calidad, documentación.
- No inflar años de experiencia en Fabric; presentar el proyecto como **aprendizaje aplicado** equivalente a entorno controlado.

---

## 9. Revisión y cambios

| Versión | Fecha | Cambio |
|---------|-------|--------|
| 1.0 | 2026-12-17 | Política inicial aprobada por autor del proyecto |

Cualquier incorporación de **datos reales** de un empleador o cliente futuro requerirá **anexo escrito de autorización** y actualización de esta política (clasificación y retención).

---

## 10. Aprobación

| Rol | Nombre | Fecha |
|-----|--------|-------|
| Autor / responsable del proyecto | Edwin Alonso Trujillo Mesa | 2026-12-17 |

---

## Referencias internas

- [04 — Fuentes y contratos](04-data-sources-and-contracts.md)
- [00 — Resumen ejecutivo](00-executive-summary.md)
- [11 — Datos abiertos Apartadó](11-open-data-options-apartado.md)