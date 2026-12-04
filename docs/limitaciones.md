# Limitaciones declaradas

Se declaran desde el inicio y se actualizan, no se borran.

| ID | Limitación | Efecto sobre los resultados | Mitigación | Estado |
|----|------------|-----------------------------|------------|--------|
| L-01 | Se mide la calidad **declarada** en los metadatos del catálogo, no la calidad real del contenido de los archivos. | Un dataset puede declarar un formato o licencia que no coincide con la realidad. | Declararlo en el artículo; verificación de enlaces y contenido solo como fase opcional. | Vigente |
| L-02 | El catálogo cambia con el tiempo. | Los resultados corresponden a una fecha concreta. | Instantánea con fecha y SHA-256 (ver `fuentes.md`); depósito en Zenodo. | Vigente |
| L-03 | La fecha de modificación del metadato puede reflejar cambios en la ficha y no en los datos. | Puede subestimar o sobreestimar la antigüedad real. | Calcular el indicador con ambas fechas (dataset y recurso) cuando existan y comparar. | Vigente |
| L-04 | La disponibilidad de la API y los nombres exactos de los campos aún no están verificados por el equipo. | Los indicadores podrían ajustarse. | Prueba de `package_list`/`package_show` antes de fijar fórmulas. | Pendiente de verificar |
| L-05 | Las cifras de paquetes de terceros no están fechadas ni verificadas. | No sirven como dato del artículo. | No citarlas; usar solo el conteo de la propia instantánea. | Vigente |
| L-06 | Algunas entidades publican pocos conjuntos de datos. | Promedios inestables. | Umbral mínimo por entidad (decisión D-06). | Pendiente |
| L-07 | Equipo de dos estudiantes, sin asesor y con costo cero. | Sin revisión externa previa a la publicación. | Revisión cruzada entre ambos y registro de decisiones. | Vigente |