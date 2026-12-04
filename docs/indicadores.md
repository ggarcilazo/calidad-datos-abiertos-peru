# Indicadores de calidad

Los nombres de campo son los habituales de CKAN y **deben confirmarse** con una respuesta real de `package_show` antes de fijar las fórmulas (limitación L-04). Todo se calcula por dataset y luego se agrega por entidad (`organization`).

| ID | Dimensión | Indicador | Fórmula | Campos CKAN (a confirmar) |
|----|-----------|-----------|---------|---------------------------|
| I1 | Formato | % de recursos en formato abierto y legible por máquina | recursos con formato en la lista abierta / recursos totales | `resources[].format` |
| I2 | Formato | % de recursos sin formato declarado | recursos sin formato / recursos totales | `resources[].format` |
| I3 | Licencia | % de datasets con licencia declarada | datasets con licencia no vacía / datasets totales | `license_id`, `license_title` |
| I4 | Licencia | % de datasets con licencia abierta | datasets con licencia en la lista abierta / datasets totales | `license_id` |
| I5 | Actualización | Antigüedad mediana (días) | fecha de la instantánea − fecha de última modificación | `metadata_modified`, `resources[].last_modified` |
| I6 | Actualización | % de datasets sin cambios en más de 365 días | datasets con antigüedad > 365 / datasets totales | igual que I5 |
| I7 | Metadatos | Índice de completitud (0 a 1) | promedio de campos presentes (pesos iguales) | `notes`, `tags`, `author`/`maintainer`, contacto, diccionario de datos |
| I8 | Escala | Número de datasets y recursos por entidad | conteo | `organization`, `resources` |

## Pendientes de decisión (ver `decisiones.md`)

- Lista de formatos abiertos (D-04) y de licencias abiertas (D-05).
- Qué se considera "campo presente" en I7 (por ejemplo, longitud mínima de la descripción).
- Umbral mínimo de datasets por entidad para reportar (D-06).

## Reglas de cálculo

- La fecha de referencia es la de la instantánea, nunca la fecha de ejecución.
- Los valores vacíos o con espacios se tratan como ausentes.
- Cada indicador debe tener una prueba mínima en `tests/` o en el notebook con un ejemplo a mano.