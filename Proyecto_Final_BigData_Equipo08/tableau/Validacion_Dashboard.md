# Validación del libro Tableau

**Resultado local.** El paquete contiene un libro TWB y una fuente CSV agregada. Su XML pasó el esquema de Tableau 2026.2 con lxml y cwtwb 0.28.0, resolviendo localmente las dos importaciones de espacios de nombres del XSD. El CSV del paquete es la exportación `dashboard_dataset.csv` generada en **Databricks** el 29/11/2026 (ejecución `20261129T072350Z_0ef30ab7`); la cobertura de códigos postales y los totales de abajo se calcularon con ese archivo. [Esquema oficial de Tableau](https://github.com/tableau/tableau-document-schemas/blob/main/schemas/2026_2/twb_2026.2.0.xsd).

| Prueba | Esperado | Observado | Evidencia local |
|---|---|---|---|
| V01. Integridad del archivo | ZIP legible; ninguna entrada corrupta | Aprobada | Comprobación CRC del paquete |
| V02. Estructura de libro | TWB válido ante el XSD 2026.2 | Aprobada, sin advertencias del esquema | Validación del XML extraído |
| V03. Fuente portable | Un CSV dentro del paquete, idéntico a Gold | Aprobada | SHA-256 del CSV: `2d05cf24b466771cf9df389980cfe146c37585b4fa1faabe9276e705f20803c0` |
| V04. Tipado y granularidad | ZIP texto, fecha 2025, combinación dimensional única | Aprobada | 19 949 combinaciones distintas; positivos y ambos tipos |
| V05. Vistas | Cuatro gráficas y cuatro KPI referenciados en el dashboard | Aprobada | Una línea, tres barras y cuatro hojas de texto |
| V06. Filtros | Mes, distrito, tipo y categoría enlazados a las ocho hojas | Aprobada en XML | Grupo de filtro idéntico en cada hoja para el mismo campo |
| V07. Acción | Selección en distrito y restauración al quitarla | Declarada en el archivo | Acción nativa de filtro; verificación interactiva pendiente |
| V08. Datos | Reconciliar total con la exportación de Databricks | Aprobada | 96 137 solicitudes, 70 330 Street y 25 807 Sidewalk |
| V09. Sesión nativa | Abrir, filtrar y restaurar sin errores | Pendiente | Tableau no se encontró en las aplicaciones instaladas ni en Spotlight |

## Valores que deben verse al practicar

Resultados de `validar_filtros.py`. Las filas muestran selecciones concretas reproducibles, incluso la combinación ausente. La suma postal excluye ZIP vacíos.

| Caso | Filtro | Total | Pavimento | Banquetas | Distritos | Total postal |
|---|---|---:|---:|---:|---:|---:|
| todos | Todos | 96 137 | 70 330 | 25 807 | 5 | 95 384 |
| mes | month_start = 2025-04-01 | 8 983 | 6 659 | 2 324 | 5 | 8 904 |
| distrito | borough = QUEENS | 34 335 | 25 981 | 8 354 | 1 | 33 972 |
| street | complaint_type = Street Condition | 70 330 | 70 330 | 0 | 5 | 69 581 |
| sidewalk | complaint_type = Sidewalk Condition | 25 807 | 0 | 25 807 | 5 | 25 803 |
| categoria | damage_category = Pothole | 38 438 | 38 438 | 0 | 5 | 37 699 |
| combinacion | month_start = 2025-04-01, borough = QUEENS, complaint_type = Street Condition, damage_category = Pothole | 1 587 | 1 587 | 0 | 1 | 1 552 |
| sin_resultados | month_start = 2025-01-01, borough = BRONX, complaint_type = Sidewalk Condition, damage_category = Blocked - ATM | 0 | 0 | 0 | 0 | 0 |

**Comprobación pendiente en Tableau.** Ariadna abre el .twbx en 2026.2 o posterior y aplica T01–T10 de la guía. Diego contrasta los valores contra el notebook, documenta la versión, el filtro, la fecha y una captura real. Si Tableau empaqueta una copia nueva, conservar el original hasta confirmar los totales. Los resultados de la tabla son referencias calculadas sobre los datos, pendientes de comparación visual.
