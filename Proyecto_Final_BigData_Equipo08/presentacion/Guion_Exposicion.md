# Exposición del equipo 08

Secuencia acordada para ensayar. Diego y Ariadna pueden intercambiarse los segmentos de práctica. Las intervenciones siguientes son propuestas; la demostración en Databricks y la revisión nativa del workbook dependen de completar primero sus pruebas de la lista final.

## Versiones cronometradas

El tiempo es total e incluye dos respuestas orales. En el examen, ajustar el último tramo al tiempo que permita la profesora. El intervalo se cuenta desde el inicio en formato min:seg.

| Tiempo total | Presentación | Notebook Databricks | Dashboard Tableau | Evaluación oral |
|---|---|---|---|---|
| 5 min | 0:00–1:30. Diego abre con 1, 3 y 4; Ariadna sintetiza 9–12 y 15. | 1:30–2:25. Diego enseña la unicidad de claves en 06 y Ariadna el total de Gold en 08. | 2:25–3:40. Ariadna selecciona Queens y lee el KPI. Diego restablece «Todos» y comprueba el total. | 3:40–5:00. Dos preguntas, 40 s cada una. |
| 10 min | 0:00–4:00. Diego cubre 1, 3–7; Ariadna 2 y 8–15. Omitir detalles de los tooltips. | 4:00–6:00. Diego muestra 02, 05–06; Ariadna 07–09 y un CSV. | 6:00–8:00. Ariadna aplica Queens y un tipo; Diego prueba restauración y códigos faltantes. | 8:00–10:00. Dos preguntas, 60 s cada una. |
| 15 min | 0:00–7:00. Diapositivas 1–16. Alternar según las notas y dar más tiempo a las cuatro gráficas. | 7:00–10:15. Diego muestra origen, controles y Silver; Ariadna contrasta PySpark con SQL y exporta Gold. | 10:15–13:00. Ariadna filtra y selecciona una barra. Diego explica porcentajes y verifica contra Gold. | 13:00–15:00. Dos preguntas, 60 s cada una. |
| 20 min | 0:00–8:30. Diapositivas 1–16. Explicar un dato y una limitación por gráfica. | 8:30–13:30. Diego amplía perfil y reglas; Ariadna muestra rankings y lectura de los archivos exportados. | 13:30–17:45. Ariadna muestra filtros combinados, caso sin coincidencias y restauración. Diego comprueba los totales con las tablas. | 17:45–20:00. Dos respuestas de hasta 60 s y 15 s para una repregunta. |

## Diapositivas y texto oral

Archivo de exposición: `presentacion/Presentacion_Final.pptx`. El texto de apoyo también está en Notas del orador. Los tiempos orientan el ensayo extendido; en los demás formatos seguir el cuadro anterior.

### 01. Condiciones de calles para caminar

**Diego · 25 s.** Abrimos con la pregunta que guía el proyecto. Con los reportes de NYC 311 podemos describir cuándo y dónde se solicitó atención y cómo se clasificó cada caso.

Comprobación: Portada y objetivo. Pregunta de práctica: ¿Qué cuenta exactamente una queja?

### 02. ¿Cómo se distribuyeron las quejas durante 2025?

**Ariadna · 28 s.** Una solicitud reúne fecha, clasificación y datos territoriales. Agregamos esas observaciones en cuatro cortes que la profesora puede comprobar en las tablas Gold.

Comprobación: Portada; secciones 07–08. Pregunta de práctica: ¿Por qué seleccionaron la fecha de creación?

### 03. Dos consultas al mismo registro de NYC 311

**Diego · 24 s.** Street Condition y Sidewalk Condition comparten el sistema de origen y el identificador de solicitud. Conservamos la etiqueta de procedencia para contrastar su cobertura.

Comprobación: 02 · Extracción verificable. Pregunta de práctica: ¿Son dos plataformas independientes?

### 04. Del registro ciudadano a las vistas analíticas

**Diego · 35 s.** Procesamos un año cerrado por lotes. Bronze conserva el origen, Silver normaliza e integra y Gold resume a la granularidad que necesita el dashboard. El histórico permite recalcular resultados.

Comprobación: 01 · Configuración; 03 · Bronze; 06 · Silver; 08 · Gold. Pregunta de práctica: ¿Qué cambiaría si el tablero tuviera que actualizarse en minutos?

### 05. Cada descarga debe cuadrar con la API

**Diego · 30 s.** El intervalo termina antes del primer instante de 2026. Ordenar las páginas y comparar el conteo esperado facilita detectar una interrupción o un cambio en la fuente.

Comprobación: 02 · Extracción verificable; manifiesto. Pregunta de práctica: ¿Por qué usan el límite superior abierto?

### 06. La ubicación faltante afecta solo algunas vistas

**Diego · 33 s.** Un caso con fecha y clave válidas sigue siendo útil para contar solicitudes por mes aunque falte el ZIP. Conservamos el distrito desconocido para que los desgloses se puedan reconciliar.

Comprobación: 04 · Perfil; 05 · Reglas; 06 · Silver. Pregunta de práctica: ¿Cuántos casos se excluyen al comparar códigos postales?

### 07. Una clave mantiene su identidad entre las dos fuentes

**Diego · 32 s.** Los dos subconjuntos comparten columnas y describen eventos del mismo tipo. Se apilan y se verifica que las claves no se repitan. Una dimensión territorial aporta el nombre oficial del distrito.

Comprobación: 05 · Reglas; 06 · Silver. Pregunta de práctica: ¿Por qué una unión vertical en vez de un JOIN entre las quejas?

### 08. PySpark y SQL ofrecen dos caminos de comprobación

**Ariadna · 32 s.** Con funciones nativas construimos la dimensión mensual. Spark SQL sirve para agrupar, calcular participaciones y establecer rankings. Una verificación de totales detecta desajustes antes de exportar.

Comprobación: 07 · PySpark y Spark SQL; 08 · Gold. Pregunta de práctica: ¿Qué diferencia hay entre contar filas del dashboard y sumar su medida?

### 09. Mayo concentró el mayor número de solicitudes

**Ariadna · 35 s.** Las líneas muestran las dos categorías por separado. El máximo agregado se obtiene al sumar las dos series en mayo. Las diferencias temporales describen el volumen que llegó a 311.

Comprobación: 07 · Tabla mensual. Pregunta de práctica: ¿Coincidieron los máximos de pavimento y banquetas?

### 10. Queens encabezó el volumen de reportes

**Ariadna · 35 s.** La longitud completa de cada barra da el total del distrito. Los dos colores permiten comparar su composición. La extensión vial y la participación en 311 pueden incidir en el volumen.

Comprobación: 08 · Tabla por distrito. Pregunta de práctica: ¿Permite este ranking afirmar que Queens tiene peores calles?

### 11. Los baches fueron el descriptor más frecuente

**Ariadna · 35 s.** Conservamos las etiquetas oficiales en inglés. Pothole concentra el mayor volumen. Algunos descriptores aparecen en las dos familias, por lo que mostramos los colores dentro de cada barra.

Comprobación: 08 · Tabla de categorías. Pregunta de práctica: ¿Qué descriptor predominó dentro de las banquetas?

### 12. El ZIP 10314 reunió el mayor número de reportes

**Ariadna · 32 s.** Comparamos los ZIP con barras para leer diferencias pequeñas y evitar ambigüedades en la geocodificación. El porcentaje usa solo solicitudes que tienen ZIP válido.

Comprobación: 08 · Tabla postal. Pregunta de práctica: ¿Un ZIP identifica la residencia de quien reporta?

### 13. Un filtro cambia el universo de comparación

**Ariadna · 25 s.** Mostramos primero el total. Después elegimos un distrito y verificamos que la serie mensual, el detalle de daños y la comparación postal se actualicen. Comparamos el nuevo total con la consulta de control.

Comprobación: 09 · Exportación; tableau/Guia_Tableau.md. Pregunta de práctica: ¿Cómo comprueban que el filtro llega también a los indicadores?

### 14. Tres factores cambian el significado de un ranking

**Diego · 29 s.** Una vía extensa o con muchos usuarios puede acumular más reportes. Dos claves pueden referirse al mismo defecto. Para priorizar reparación física tendríamos que triangular con inspecciones e inventario vial.

Comprobación: 10 · Interpretación y limitaciones. Pregunta de práctica: ¿Qué necesitarían para comparar tasas de deterioro?

### 15. La demanda reportada se concentró en pavimento

**Ariadna · 30 s.** Respondemos con cuatro cortes. Mayo tuvo el máximo agregado. Queens encabezó los distritos; Pothole, los descriptores; y 10314, los códigos postales válidos. Estas señales orientan una revisión territorial más detallada.

Comprobación: 07–10 · Análisis e interpretación. Pregunta de práctica: ¿Qué conclusión cambia si se exige ZIP válido?

### 16. Cómo comprobar las cifras

**Diego · 20 s.** Abrimos el notebook y revisamos la integración y sus controles. Después mostramos el libro de Tableau y verificamos una selección contra Gold. Al final, los dos integrantes respondemos la evaluación oral.

Comprobación: README; notebook 06–09; tableau/Guia_Tableau.md. Pregunta de práctica: ¿Dónde puede comprobarse una cifra exacta de esta presentación?

## Transiciones y demostración

1. **Presentación → Databricks. Diego.** «Ya vimos dónde se concentraron las solicitudes. Ahora podemos rastrear esos totales hasta las claves de 311». Abrir `notebooks/Proyecto_Final_BigData.ipynb` importado en Databricks. Ver el manifiesto en 02, luego las claves válidas, las reglas y la cardinalidad en 05–06.
2. **Diego → Ariadna.** «Cada clave quedó en una sola fila Silver. ¿Qué pasa cuando la agregamos?». Ariadna abre 07–08, muestra mayo (9 771) y verifica Queens (34 335 al sumar tipos). En 09 confirma que la medida exportada reconcilia 96 137.
3. **Databricks → Tableau. Ariadna.** «Desde esta exportación, un filtro debe conservar el mismo resultado». Abrir `tableau/Dashboard_Equipo08.twbx` ya comprobado. Leer el estado inicial; filtrar Queens; revisar las cuatro vistas; retirar selección; volver a «Todos». Si se presenta el ranking de ZIP, Diego señala los 753 sin código válido, de modo que la base postal es 95 384.
4. **Tableau → oral. Diego.** «Los resultados describen reportes de servicio. Podemos explicar el tratamiento de la calidad y las decisiones que sostienen esta comparación». El equipo recibe las dos preguntas oficiales que determine la profesora. Para el ensayo, usar el simulador local y respetar su identificación de preguntas oficiales o complementarias.

## Referencias de celdas

La numeración siguiente se cuenta desde uno, incluidas las celdas Markdown, en el archivo entregado. En la interfaz de Databricks es más fácil localizar el encabezado por su título.

- Sección 01: celda 2 (Configuración, arquitectura y almacenamiento) y bloque de código siguiente.
- Sección 02: celda 4 (Extracción verificable) y bloque de código siguiente.
- Sección 03: celda 7 (Bronze y procedencia) y bloque de código siguiente.
- Sección 04: celda 9 (Perfil por fuente y diccionario) y bloque de código siguiente.
- Sección 05: celda 11 (Reglas antes de la limpieza) y bloque de código siguiente.
- Sección 06: celda 13 (Silver e integración) y bloque de código siguiente.
- Sección 07: celda 15 (PySpark y Spark SQL para análisis mensual) y bloque de código siguiente.
- Sección 08: celda 17 (Gold e indicadores por distrito, daño y ZIP) y bloque de código siguiente.
- Sección 09: celda 19 (Exportación y verificación) y bloque de código siguiente.
- Sección 10: celda 21 (Interpretación y limitaciones) y bloque de código siguiente.


## Antes de presentar

- **Diego** confirma autenticación, cómputo, catálogo, esquema, tablas y espacio de trabajo. Ejecuta el notebook completo, verifica los controles y registra la salida real de Databricks.
- **Ariadna** abre el libro local y confronta T01–T10 con `tableau/Validacion_Dashboard.md`. Comprueba desde el proyector que se puedan leer leyendas, escalas y ventanas de detalle.
- **Ambos** abren la presentación, practican las transiciones y cronometran dos respuestas orales. Tienen disponibles notebook, datos agregados, libro y presentación en el mismo equipo.
- **Si falla Internet**, mostrar el resultado local identificado como tal, el CSV de Gold y el workbook local ya probado. Reprogramar la validación cloud si la profesora requiere esa ejecución. Si no se ha abierto el libro en Tableau, usar la presentación para explicar los resultados y declarar pendiente la interactividad.
