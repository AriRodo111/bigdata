# Ejercicios y plan de estudio

## Resolución de ejercicios del PDF

| Pregunta | Procedimiento | Qué expresar en voz alta |
|---|---|---|
| 2 | 250 / 10 000 = 0.025. Multiplicar por 100 da 2.5 %. Con la misma proporción, 20 000 × 0.025 = 500 piezas. | Es una cantidad esperada. Que el siguiente lote tenga exactamente 500 defectos depende de su comportamiento. |
| 20 | `df["population"]` devuelve una Series con índice. `df[["population"]]` pasa una lista al selector y conserva una tabla de una columna. | Compara `.ndim` y `.shape` para verificarlo. |
| 21 | Construye las máscaras `df["Entity"] == "Mexico"` y `df["Year"] == 2020`, agrúpalas con paréntesis y combínalas con `&`. Termina con `df.loc[mascara, ["Entity","Year"]]`. | El nombre de país debe coincidir con el valor guardado. |
| 44 | Restar coordenadas da 3 y 4. Al cuadrarlas se obtiene 9 + 16 = 25. La raíz cuadrada es 5. | La distancia está en las mismas unidades de las coordenadas. |
| 45 | Promedia X e Y por separado. X = 12 / 3 = 4. Y = 18 / 3 = 6. Centroide (4, 6). | El centroide representa la media del grupo y puede coincidir con un punto observado. |
| 52 y 53 | El signo de Pearson marca la dirección; la magnitud indica fuerza lineal. Se divide la covariación por el producto de las desviaciones. Si una variable es constante el coeficiente queda indefinido. | El PDF conserva las cuatro interpretaciones de la 53. Para memorizar los valores concretos hace falta una copia legible de ese enunciado. |
| 54 | Siete opciones para la primera variable y seis para la segunda. Hay 42 pares ordenados. Dividir entre dos evita contar X,Y e Y,X por separado: 21. | Cada par contiene dos variables distintas. |
| 58–59 | Importar SparkSession da acceso al constructor. `builder.appName("BigData").getOrCreate()` reutiliza o crea una sesión. `spark.read.parquet(...)` define un DataFrame; `groupBy("payment_type").count()` agrupa y cuenta; `show()` solicita el resultado. | En Databricks ya está disponible la sesión `spark`. |

## Ejercicios complementarios

Corre `python3 estudio/ejercicio_kmeans.py`. Usa seis puntos didácticos y dos centroides iniciales conocidos. Antes de ejecutar, dibuja ambos ejes, decide el grupo más próximo a cada punto y calcula su media. Contrasta asignaciones y el cambio de inercia. El script imprime cada iteración. Para correlación, toma X = [1,2,3] e Y = [2,4,6]. Las desviaciones son [-1,0,1] y [-2,0,2]. La suma de sus productos es 4 y la raíz del producto de las sumas de cuadrados es √(2 × 8) = 4. Por tanto r = 1. Cambiar el orden de Y a [6,4,2] produce r = −1.

En el notebook, predice el total de `SELECT COUNT(*) FROM e08_silver_complaints_integrated` y compáralo con `SUM(complaint_count)` en Gold. Para ZIP, anticipa la diferencia de 753. Después ensaya la misma pregunta con un solo tipo. Explica por qué contar filas del agregado no puede sustituir la suma.

## Planes

| Tiempo disponible | Práctica | Verificación al terminar |
|---|---|---|
| Una sesión, 45 min | 10 min de fórmulas; 15 min de bloques más difíciles; 10 min de recorrido del notebook; 10 min para dos rondas alternando quién pregunta. | Responder la repregunta sin abrir las notas. |
| Un día | Mañana: bloques I–III y ejercicios. Tarde: IV–VII y filtros. Noche: tres rondas con cronómetro. | Registrar errores por estudiante y explicar cada corrección. |
| Tres días | Día 1: teoría e ingesta; día 2: ML, integración y controles; día 3: arquitectura y ensayo completo. | Diego demuestra Gold y Ariadna explica Bronze en el último ensayo. |
| Una semana | Días 1–4: cubrir dos bloques diarios con recuperación del día anterior; día 5: recorrer tablas y gráficos; día 6: exposición completa; día 7: repasar pendientes. | Cada integrante contesta dos sorteos inéditos y demuestra un filtro. |

## Glosario

**Agregación** reúne filas y calcula una medida por grupo. **Batch** procesa un conjunto delimitado. **Borough** es uno de los cinco distritos administrativos de NYC. **Bronze** preserva la proyección original. **Cardinalidad** describe cuántas correspondencias puede tener una clave. **Centroide** es la media de coordenadas de un grupo. **Delta Lake** incorpora un registro transaccional al almacenamiento de tablas. **Descriptor** detalla el problema registrado. **Gold** contiene las tablas analíticas. **Granularidad** indica qué representa una fila. **Inercia** suma distancias cuadradas al centroide asignado. **Lakehouse** combina almacenamiento de lago con administración de tablas. **Manifiesto** identifica filtros, páginas, conteos y huellas de una extracción. **Pearson** mide asociación lineal. **PySpark** ofrece la API de Spark para Python. **Silver** contiene solicitudes limpias y trazables. **Silueta** compara cohesión dentro del grupo y separación del grupo vecino. **Streaming** procesa eventos que llegan de forma continua. **Unity Catalog** organiza y gobierna objetos de datos. **ZIP** identifica un código postal registrado. 
