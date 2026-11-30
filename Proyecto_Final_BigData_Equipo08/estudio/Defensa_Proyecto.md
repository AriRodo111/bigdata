# Defensa técnica del equipo 08

Localiza el código por el número de sección del notebook y busca el campo, tabla u operación al final de cada ficha. En el ensayo intercambien quién explica y quién reproduce el control.

### 1. ¿Qué pregunta organiza el proyecto?

Dónde y cuándo se abrieron solicitudes de calle y banqueta en 2025, y qué detalles registraron.

**Comprobación:** sección 01 del notebook, `report_year`.

### 2. ¿Qué significa una solicitud?

Es un folio de servicio. Una persona puede reportar un desperfecto ya registrado por otra.

**Comprobación:** sección 01 del notebook, `complaint_id`.

### 3. ¿Por qué se usa el mismo enlace dos veces?

El Excel asigna dos subconjuntos de la misma tabla. Cada filtro origina archivos y conteos independientes.

**Comprobación:** sección 02 del notebook, `TYPES`.

### 4. ¿Qué fija la frontera temporal?

El límite inferior incluye el primer instante de 2025 y el superior excluye 2026; se usa fecha de creación.

**Comprobación:** sección 02 del notebook, `where`.

### 5. ¿Por qué elegir la fecha de creación?

Mide la llegada de la demanda. El cierre puede suceder después del año o faltar.

**Comprobación:** sección 02 del notebook, `created_date`.

### 6. ¿Cómo comprueban que se descargaron todas las páginas?

Comparan conteo inicial, tamaño esperado de cada página y conteo final. Dentro de cada tipo verifican claves únicas.

**Comprobación:** sección 02 del notebook, `expected_after`.

### 7. ¿Por qué ordenar la API?

Un orden por clave estabiliza la paginación. Un catálogo que cambia durante la lectura todavía puede alterar el corte.

**Comprobación:** sección 02 del notebook, `$order`.

### 8. ¿Qué pasa con un archivo cambiado?

Al reutilizar la extracción, cada hash debe coincidir. Una instantánea dañada detiene el proceso.

**Comprobación:** sección 02 del notebook, `digest`.

### 9. ¿Qué ocurre ante un HTTP 429?

La función vuelve a intentar con pausas crecientes y conserva el error cuando agota el máximo.

**Comprobación:** sección 02 del notebook, `fetch`.

### 10. ¿Por qué procesamiento batch?

La pregunta abarca un año cerrado y se puede recalcular con un corte versionado. Un tablero operativo en vivo tendría otra exigencia de latencia.

**Comprobación:** sección 01 del notebook, `run_id`.

### 11. ¿Dónde se guardan los archivos y las tablas?

En Databricks se usa un volumen para los archivos y tablas Delta para las capas. La ejecución comprobada localmente utiliza Parquet.

**Comprobación:** sección 01 del notebook, `store`.

### 12. ¿Qué conserva Bronze?

La proyección recibida, los dos orígenes y metadatos del archivo. Esto permite volver del resultado al lote.

**Comprobación:** sección 03 del notebook, `source_file`.

### 13. ¿Para qué sirve conocer cuántos ZIP son nulos?

Permite informar cuántas solicitudes desaparecen del denominador postal.

**Comprobación:** sección 04 del notebook, `field_profile`.

### 14. ¿Qué agencia recibe estas dos categorías en el corte?

El perfil muestra un valor distinto en cada subconjunto y el ejemplo es DOT en ambos.

**Comprobación:** sección 04 del notebook, `agency`.

### 15. ¿Qué hace withColumn?

Añade o redefine una columna del DataFrame. Se usa para producir una clave depurada y para derivar el mes.

**Comprobación:** sección 05 del notebook, `withColumn`.

### 16. ¿Por qué guardar ZIP como texto?

Es un código. La regla conserva cinco dígitos y permite agruparlos sin interpretarlos como medida numérica.

**Comprobación:** sección 05 del notebook, `valid_zip`.

### 17. ¿Qué controla la envolvente de coordenadas?

Detecta pares ausentes o fuera de un rectángulo amplio de NYC. Un par interior todavía podría caer fuera de la ciudad.

**Comprobación:** sección 05 del notebook, `valid_coord`.

### 18. ¿Una concentración de quejas es un error?

Una frecuencia alta amerita interpretación. La regla geográfica se aplica a las coordenadas, nunca al volumen observado.

**Comprobación:** sección 05 del notebook, `coordinates_valid`.

### 19. ¿Por qué no deduplicar por fecha y calle?

Dos solicitudes legítimas pueden coincidir. La unicidad se comprueba por folio registrado.

**Comprobación:** sección 05 del notebook, `complaint_id`.

### 20. ¿Qué riesgo tendría usar solo dropDuplicates sobre una clave?

Con versiones contradictorias faltaría un criterio para elegir. La ventana ordena candidatos y conserva evidencia de los demás.

**Comprobación:** sección 05 del notebook, `row_number`.

### 21. ¿Qué hacen con una clave presente en ambas fuentes?

Se identifica antes de unir y se aparta por conflicto de procedencia. En esta extracción el conteo fue cero.

**Comprobación:** sección 05 del notebook, `cross_keys`.

### 22. ¿Qué diferencia hay entre unión vertical y JOIN?

La primera añade filas con nombres de columna compatibles. El cruce DCP añade un código de distrito a cada fila.

**Comprobación:** sección 06 del notebook, `unionByName`.

### 23. ¿Cómo verifican la cardinalidad del cruce?

La dimensión tiene cinco nombres únicos y comparan el número de solicitudes antes y después de enriquecerlas.

**Comprobación:** sección 06 del notebook, `Cardinalidad LEFT JOIN DCP`.

### 24. ¿Para qué usar LEFT JOIN?

Preserva 133 solicitudes sin correspondencia territorial, útiles para la evolución mensual.

**Comprobación:** sección 06 del notebook, `borocode`.

### 25. ¿Qué prueba conecta Silver con Bronze?

La suma de conservados y rechazados iguala los originales. Cada ID en la integrada aparece una vez.

**Comprobación:** sección 06 del notebook, `rejected_records`.

### 26. ¿Para qué sirve groupBy?

Cambia la unidad de análisis a mes y tipo antes de contar solicitudes.

**Comprobación:** sección 07 del notebook, `monthly_group`.

### 27. ¿Qué pasa si falta todo un mes?

El calendario de doce meses se combina con los dos tipos y el cruce izquierdo completa con cero.

**Comprobación:** sección 07 del notebook, `months.crossJoin`.

### 28. ¿Por qué enero carece de variación porcentual?

El corte carece de diciembre de 2024. El cálculo también excluye divisiones entre cero.

**Comprobación:** sección 07 del notebook, `change_pct`.

### 29. ¿Cómo saben que SQL y PySpark concuerdan?

Se comparan ambos conjuntos agrupados con exceptAll en las dos direcciones.

**Comprobación:** sección 07 del notebook, `sql_months`.

### 30. ¿Los empates comparten rango?

Sí. DENSE_RANK asigna igual puesto al mismo conteo dentro de cada tipo.

**Comprobación:** sección 08 del notebook, `DENSE_RANK`.

### 31. ¿Cuál es el grano usado en Tableau?

Cada fila es una combinación de mes, distrito, ZIP, tipo y detalle. La medida suma los folios de esa combinación.

**Comprobación:** sección 08 del notebook, `dashboard_dataset`.

### 32. ¿Por qué sería incorrecto contar filas del CSV del dashboard?

Hay 19 949 combinaciones para 96 137 solicitudes. Una fila puede representar varios reportes.

**Comprobación:** sección 08 del notebook, `complaint_count`.

### 33. ¿Cuál es el denominador de la distribución postal?

Las 95 384 solicitudes con ZIP de cinco dígitos. Para participación por tipo se usa el subconjunto válido correspondiente.

**Comprobación:** sección 08 del notebook, `zipcode_complaints`.

### 34. ¿Qué comprueban tras exportar?

Encabezados, número de filas y suma de solicitudes tras releer los CSV. El archivo de validación identifica la corrida.

**Comprobación:** sección 09 del notebook, `validation.json`.

### 35. ¿Qué filtro demuestra que las cuatro vistas comparten fuente?

Seleccionar un mes y un distrito y contrastar SUM(complaint_count) contra el mismo WHERE en el agregado.

**Comprobación:** sección 09 del notebook, `dashboard_dataset.csv`.

### 36. ¿Qué mes tuvo más solicitudes?

Mayo sumó 9 771. El máximo de banquetas ocurrió en septiembre con 2 588, por eso conviene separar las series.

**Comprobación:** sección 10 del notebook, `monthly_complaints`.

### 37. ¿Qué distrito lideró y cambia con el tipo?

Queens tuvo 34 335 reportes combinados. Para banquetas lideró Brooklyn con 8 591.

**Comprobación:** sección 10 del notebook, `borough_complaints`.

### 38. ¿Qué daños fueron más frecuentes?

Pothole registró 38 438 solicitudes de calle. Broken Sidewalk reunió 9 988 de banqueta.

**Comprobación:** sección 10 del notebook, `damage_categories`.

### 39. ¿Qué ZIP encabeza las solicitudes?

10314 sumó 1 467. La validación comprueba el formato del código; el conteo por código no requiere geocodificar.

**Comprobación:** sección 10 del notebook, `zipcode_complaints`.

### 40. ¿Cómo interpretar una zona con pocas quejas?

Puede haber menos demanda o menor propensión a reportar. Harían falta exposición e inspecciones para atribuir causas.

**Comprobación:** sección 10 del notebook, `borough_complaints`.

### 41. ¿Es posible calcular velocidad de reparación con todas las filas?

Hay cierres ausentes y ocho anteriores a la creación. Además, el cierre administrativo no prueba reparación física.

**Comprobación:** sección 10 del notebook, `negative_duration`.

### 42. ¿Qué cambiarían si el volumen creciera mucho?

Mantendrían filtros y agregación distribuida; revisarían tamaño antes de usar una sola partición en la salida agregada.

**Comprobación:** sección 08 del notebook, `coalesce(1)`.

### 43. ¿Cómo definieron los valores atípicos y por qué no los eliminan?

Con la valla de Tukey (Q3 + 1,5 veces el rango intercuartílico) sobre dos variables: horas hasta el cierre y solicitudes por día. En Databricks marcó 5 956 solicitudes de pavimento y 1 578 de banquetas por duración, y 2 días de pavimento por volumen. Solo se marcan: un día con muchas solicitudes es demanda real y no un error de captura. Los errores evidentes sí tienen regla propia (fechas fuera de 2025, cierres anteriores a la creación, coordenadas fuera de NYC).

**Comprobación:** sección «06 · Valores atípicos» del notebook; `quality_summary.csv` (filas RQ-10).

### 44. ¿Qué significa que el notebook sea idempotente?

Que repetirlo no duplica datos ni deja objetos inconsistentes. Las tablas tienen nombre estable y se escriben con `overwrite`, de modo que cada corrida reemplaza solo las tablas del proyecto. Las descargas verificadas por SHA-256 se reutilizan, y el notebook se niega a escribir en catálogos del sistema (`system`, `samples`, `hive_metastore`, `main`).

**Comprobación:** sección 01 del notebook, funciones `store` y la guarda del catálogo.

### 45. ¿Qué objetos crea el notebook en Unity Catalog?

El catálogo `bigdata_equipo08`; los esquemas `bronze`, `silver` y `gold`; el volumen `equipo08_nyc311` (originales y CSV); y 14 tablas Delta: 3 en Bronze, 4 en Silver y 7 en Gold.

**Comprobación:** salida de la celda de configuración y Catalog Explorer; `validation.json`.

### 46. ¿Qué prueba que se ejecutó en Databricks y no solo en la computadora?

El `validation.json` de la ejecución indica `engine: Databricks / Delta`, Spark 4.2.0 y la ejecución `20261129T072350Z_0ef30ab7`; las rutas de salida son del volumen `/Volumes/bigdata_equipo08/...`. La comprobación local con Spark 4.3.0 se usó solo para cotejar: los seis CSV agregados coinciden fila por fila.

**Comprobación:** `exports/validation.json` y portada del notebook.

### 47. ¿Por qué el conteo de atípicos por duración varía entre ejecuciones?

Los cuartiles se calculan con `approxQuantile` (error relativo 0,001), que es aproximado y depende del reparto en particiones. En Databricks marcó 5 956 y 1 578; la comprobación local marcó 5 969 y 1 581. Los conteos de solicitudes, en cambio, son exactos e idénticos.

**Comprobación:** sección «06 · Valores atípicos», función `tukey`.

### 48. ¿Por qué usaron barras para el código postal y no un mapa?

Porque el ZIP es el código informado en el registro y un mapa exigiría geometrías de ZIP o coordenadas que no se validaron (el 20 % de las solicitudes no tiene una pareja de coordenadas válida). No se inventan ubicaciones.

**Comprobación:** `quality_summary.csv` (RQ-08) y sección 10 del notebook.

### 49. ¿Por qué no incluyeron Curb Condition ni Root/Sewer/Sidewalk Condition?

El Excel asigna dos subconjuntos exactos: Street Condition y Sidewalk Condition. Las categorías vecinas son tipos distintos de NYC 311 (8 070 y 10 446 solicitudes en 2025); incluirlas cambiaría la pregunta.

**Comprobación:** sección «00 · Fuentes de datos» del notebook.

### 50. ¿Cómo probaron las reglas de calidad sin usar datos reales?

Con una prueba de extremo a extremo con datos sintéticos, claramente separada de los resultados académicos: crea una instantánea mínima con casos conocidos (clave inválida, año 2024, tipo cruzado, copia exacta, clave compartida, ZIP de cuatro dígitos) y ejecuta el notebook real en modo local. Espera los rechazos RQ-01, RQ-03, RQ-04, RQ-09 y dos RQ-11, y que aceptadas + rechazadas = originales.

**Comprobación:** `tests/test_pipeline_sintetico.py`.
