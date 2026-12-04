# Registro de decisiones

Cada decisión lleva ID, fecha, autor, motivo y estado. No se borran: si cambia una, se agrega una nueva que la reemplaza.

| ID | Fecha | Autor | Decisión | Motivo | Estado |
|----|-------|-------|----------|--------|--------|
| D-01 | 2026-12-04 | Gio | Obtener el catálogo desde la API CKAN de datosabiertos.gob.pe (no scraping) y guardar una instantánea con fecha. | Es la vía estándar y reproducible; evita depender del HTML del portal. | Vigente (pendiente de verificar con la prueba de `package_list`) |
| D-02 | 2026-12-04 | Gio | Conjunto de indicadores inicial: formato, licencia, actualización y metadatos, agregados por entidad (ver `indicadores.md`). | Salen de campos que CKAN ya expone; no requieren descargar los archivos. | Vigente |
| D-03 | 2026-12-04 | Gio | Las instantáneas crudas no se versionan en Git; se versionan su manifiesto (fecha, tamaño, SHA-256) y se depositan en Zenodo junto al preprint. | Evita un repositorio pesado y mantiene la trazabilidad. | Propuesta (confirmar con el compañero) |
| D-04 | | | Lista de formatos considerados abiertos / legibles por máquina. | Debe fijarse antes de calcular el indicador I1. | Pendiente |
| D-05 | | | Lista de licencias consideradas abiertas. | Debe fijarse antes de calcular el indicador I3. | Pendiente |
| D-06 | | | Umbral mínimo de datasets por entidad para reportar resultados. | Evitar conclusiones con muestras muy pequeñas. | Pendiente |
| D-07 | | | Reparto definitivo de responsables (ver `manual_trabajo.md`). | | Pendiente |

## Plantilla para nuevas decisiones

| D-__ | AAAA-MM-DD | Autor | Qué se decide | Por qué | Vigente / Reemplazada por D-__ |