# Repaso rápido

Para cada pregunta, contesta sin mirar y después contrasta con la solución oficial. El simulador reserva el número 53 para estudio dirigido mientras se recupera su enunciado.

## I · Bases teóricas

**1. ¿Cuál es la diferencia entre probabilidad, estadística descriptiva, estadística inferencial y análisis predictivo?**  
La probabilidad cuantifica la incertidumbre; la estadística descriptiva resume los datos observados; la inferencial permite generalizar desde una muestra a una población, y el análisis predictivo estima resultados futuros o desconocidos mediante modelos.

**2. Si de una producción de 10,000 piezas se identifican 250 defectuosas, ¿cuál es la probabilidad observada de obtener una pieza defectuosa y cuántas se esperarían en una producción de 20,000 piezas?**  
P = 250/10,000 = 0.025 = 2.5%. Si se mantiene la proporción, se esperarían 20,000 × 0.025 = 500 piezas defectuosas.

**3. ¿Qué información proporciona la desviación estándar de un conjunto de datos?**  
Indica la dispersión de los valores respecto a su media. Una desviación pequeña indica mayor concentración y una grande, mayor variabilidad.

**4. ¿Qué diferencia existe entre los datos, la información y el conocimiento?**  
Los datos son valores individuales; la información surge al organizarlos y procesarlos; el conocimiento surge al interpretar la información para explicar comportamientos o tomar decisiones.

**5. ¿Por qué Big Data no consiste únicamente en almacenar grandes cantidades de datos?**  
También implica gestionar, procesar y analizar datos, identificar patrones, generar información útil y apoyar decisiones.

**6. ¿Qué son los macrodatos y por qué requieren tecnologías diferentes a las convencionales?**  
Son conjuntos masivos, complejos y dinámicos que pueden superar las capacidades del software convencional y requieren tecnologías escalables.

**7. ¿Cuáles son las cinco V del Big Data y qué representa cada una?**  
Volumen: cantidad de datos; velocidad: rapidez de generación y procesamiento; variedad: diversidad de formatos y fuentes; veracidad: calidad y confiabilidad; valor: utilidad del análisis.

**8. Una organización almacena millones de registros con duplicados, valores incorrectos e inconsistencias. ¿Qué dimensiones del Big Data se ven principalmente afectadas?**  
La veracidad, por los problemas de calidad, y el valor, porque las inconsistencias pueden provocar conclusiones incorrectas.

**9. ¿Cuál es la diferencia entre datos estructurados, semiestructurados y no estructurados?**  
Los estructurados tienen un esquema definido, como tablas; los semiestructurados tienen elementos organizativos sin esquema tabular rígido, como JSON; los no estructurados carecen de un esquema tabular predefinido, como imágenes y audios.

**10. ¿Qué diferencia existe entre integración, transformación y consolidación de datos?**  
La integración combina fuentes; la transformación modifica estructura, formato o contenido; la consolidación reúne los datos en un conjunto o repositorio unificado.

## II · Roles y negocio

**11. ¿Cuál es la diferencia entre las responsabilidades de un Data Engineer y un Data Scientist?**  
El Data Engineer desarrolla procesos de ingesta, almacenamiento, transformación e integración. El Data Scientist identifica patrones, construye modelos y genera predicciones.

**12. ¿Cuál es la función de un Data Architect dentro de un proyecto de Big Data?**  
Diseñar la arquitectura de datos, definir cómo se almacenan, integran, organizan y consumen, y seleccionar tecnologías adecuadas.

**13. ¿Qué diferencia existe entre un Data Analyst y un Machine Learning Engineer?**  
El Data Analyst genera indicadores, reportes y visualizaciones; el Machine Learning Engineer implementa, despliega y mantiene modelos en producción.

**14. ¿Cuál es la diferencia entre un Data Governance Specialist y un Data Quality Engineer?**  
El primero establece políticas, estándares y responsabilidades; el segundo implementa controles de calidad, completitud, consistencia y validez.

**15. ¿Por qué la comprensión del negocio debe realizarse antes de seleccionar los datos y construir un modelo?**  
Permite identificar la problemática, objetivos y resultados esperados, evitando soluciones técnicamente correctas que no aporten valor.

**16. ¿Cuál es la diferencia entre el macroentorno y el microentorno de una empresa?**  
El macroentorno comprende factores externos económicos, políticos, sociales y tecnológicos; el microentorno comprende actores cercanos como clientes, proveedores y competidores.

**17. ¿Qué significa considerar los datos como un activo estratégico de una organización?**  
Reconocer que generan conocimiento para mejorar procesos, anticipar cambios, identificar oportunidades y apoyar decisiones.

## III · Python y Git

**18. ¿Cuál es la diferencia entre un DataFrame y una Series en Pandas?**  
Un DataFrame es bidimensional, con filas y columnas; una Series es unidimensional y tiene un índice.

**19. ¿Cuál es la diferencia entre los indexadores loc e iloc de Pandas?**  
loc selecciona por etiquetas e iloc por posiciones numéricas. La posición no necesariamente coincide con la etiqueta del índice.

**20. ¿Qué diferencia existe entre df["population"] y df[["population"]]?**  
La primera devuelve una Series; la segunda, un DataFrame de una columna.

**21. Escribe una instrucción en Pandas para seleccionar los registros de México de 2020 y mostrar únicamente Entity y Year.**  
df.loc[(df["Entity"] == "Mexico") & (df["Year"] == 2020), ["Entity", "Year"]]

**22. ¿Qué resultado devuelve df.iloc[0:5, 0:3]?**  
Las primeras cinco filas y tres columnas, si existen suficientes registros y columnas.

**23. ¿Cuál es la diferencia entre Pandas, NumPy y Matplotlib dentro de un proceso de análisis de datos?**  
Pandas manipula datos estructurados; NumPy realiza operaciones matemáticas sobre arreglos; Matplotlib representa gráficamente los resultados.

**24. ¿Qué funcionalidades proporciona la biblioteca Scikit-learn?**  
Preprocesamiento, selección de variables y modelos, reducción de dimensionalidad, entrenamiento y evaluación de clasificación, regresión y agrupamiento.

**25. ¿Por qué Pandas puede resultar insuficiente para procesar grandes volúmenes de datos?**  
Trabaja principalmente en la memoria RAM de una computadora; al superar los recursos disponibles pueden surgir problemas de memoria y rendimiento.

**26. ¿Cuál es la diferencia entre git add, git commit y git push?**  
git add prepara cambios; git commit los registra en el historial local; git push envía commits al repositorio remoto.

**27. ¿Por qué no se recomienda subir .venv a GitHub y qué función cumple requirements.txt?**  
El entorno virtual puede reconstruirse y ocupa espacio innecesario. requirements.txt registra las dependencias para reproducir el entorno.

## IV · Preparación y aprendizaje automático

**28. ¿Qué es el aprendizaje automático y en qué se diferencia de la programación tradicional?**  
Permite aprender patrones a partir de datos. En la programación tradicional se establecen reglas explícitas; en el aprendizaje automático se ajustan parámetros a partir de los datos.

**29. ¿Qué es un patrón dentro del contexto del aprendizaje automático?**  
Una relación o regularidad recurrente que puede utilizarse para describir comportamientos o realizar predicciones.

**30. ¿Cuál es la diferencia entre las variables predictoras y la variable objetivo?**  
Las predictoras (features) son las entradas del modelo; la objetivo (target) es el resultado que se desea predecir.

**31. Si se desea predecir la esperanza de vida utilizando población, natalidad y mortalidad, ¿cuáles son las variables predictoras y la variable objetivo?**  
Predictoras: población, natalidad y mortalidad. Objetivo: esperanza de vida.

**32. ¿Por qué es necesario explorar y limpiar los datos antes de entrenar un modelo?**  
Los valores faltantes, duplicados, errores e inconsistencias pueden afectar los patrones aprendidos y la confiabilidad de los resultados.

**33. ¿Qué es un valor atípico y por qué no necesariamente debe eliminarse?**  
Es una observación considerablemente diferente al resto. Puede representar un evento real y relevante; su tratamiento debe justificarse según el contexto.

**34. ¿Cuál es la diferencia entre los conjuntos de entrenamiento, validación y prueba?**  
Entrenamiento: ajuste de parámetros; validación: comparación y configuración de modelos; prueba: evaluación final con datos no utilizados para entrenar ni seleccionar el modelo.

**35. ¿Por qué las transformaciones de los datos deben ajustarse utilizando únicamente el conjunto de entrenamiento?**  
Para evitar que información de validación o prueba influya en el entrenamiento y produzca una evaluación artificialmente favorable.

**36. ¿Cuál es la diferencia entre aprendizaje supervisado y no supervisado?**  
El supervisado utiliza entradas asociadas a resultados esperados; el no supervisado descubre patrones sin una variable objetivo conocida.

**37. ¿Cuál es la diferencia entre clasificación, regresión y agrupamiento?**  
Clasificación predice categorías; regresión estima valores numéricos; agrupamiento descubre grupos similares sin categorías previamente conocidas.

**38. ¿Qué tipo de problema corresponde a: a) predecir abandono de un cliente, b) estimar población del próximo año, c) descubrir perfiles de consumo?**  
a) Clasificación supervisada. b) Regresión supervisada. c) Agrupamiento no supervisado.

**39. ¿Cuál es la diferencia entre sobreajuste (overfitting) y subajuste (underfitting)?**  
El sobreajuste se adapta excesivamente al entrenamiento y pierde generalización; el subajuste no representa adecuadamente los patrones existentes.

**40. ¿Cuál es la diferencia entre interpolación y extrapolación?**  
La interpolación estima dentro del rango conocido; la extrapolación, fuera de él. Un buen ajuste histórico no garantiza predicciones futuras confiables.

## V · K-Means

**41. ¿Qué es K-Means y a qué paradigma pertenece?**  
Es un algoritmo de aprendizaje no supervisado que divide observaciones en grupos mediante centroides y distancias.

**42. ¿Qué representa el parámetro K en K-Means?**  
El número de clústeres que se deben generar. Se establece antes del entrenamiento y puede seleccionarse mediante inercia y silueta.

**43. ¿Cuáles son las principales etapas de K-Means?**  
Inicializar K centroides, calcular distancias, asignar observaciones al centroide más cercano, actualizar centroides mediante medias y repetir hasta convergencia o límite de iteraciones.

**44. Si una observación tiene coordenadas (2, 3) y un centroide (5, 7), ¿cuál es la distancia euclidiana?**  
d = √((5 − 2)² + (7 − 3)²) = √25 = 5 unidades.

**45. Un clúster contiene (2, 4), (4, 6) y (6, 8). ¿Cuáles son las coordenadas del nuevo centroide?**  
Cx = (2 + 4 + 6)/3 = 4; Cy = (4 + 6 + 8)/3 = 6. Centroide: (4, 6).

**46. ¿Por qué es recomendable estandarizar las variables antes de aplicar K-Means cuando tienen escalas diferentes?**  
Porque una variable con valores numéricos mayores podría dominar las distancias y reducir la influencia de las demás.

**47. ¿Qué es la inercia en K-Means y qué sucede al incrementar K?**  
Es la suma de las distancias cuadráticas al centroide asignado. Generalmente disminuye o permanece igual al aumentar K; minimizarla por sí sola no garantiza una agrupación adecuada.

**48. ¿En qué consiste el método del codo?**  
Se grafica la inercia para distintos valores de K y se busca el punto donde aumentar K deja de reducir considerablemente la inercia.

**49. ¿Qué mide el coeficiente de silueta y cómo se interpretan sus valores?**  
Mide cohesión y separación. Cercano a 1: buena agrupación; cercano a 0: límite entre grupos; cercano a −1: posible asignación incorrecta.

**50. ¿Por qué utilizar tanto el método del codo como la silueta para seleccionar K?**  
El codo analiza la dispersión interna y la silueta considera cohesión y separación; juntos permiten una decisión mejor fundamentada.

## VI · Correlación

**51. ¿Qué es un modelo bidimensional y cómo puede representarse gráficamente?**  
Representa observaciones mediante pares de variables X e Y. Un gráfico de dispersión permite identificar relaciones y tendencias.

**52. ¿Qué mide el coeficiente de correlación de Pearson y cuál es su rango?**  
Mide intensidad y dirección de la relación lineal entre variables numéricas. Su rango es de −1 a 1; el signo indica dirección y la magnitud absoluta, intensidad.

**53. [Enunciado y coeficientes ilegibles en el PDF suministrado.]**  
Positiva muy fuerte; negativa fuerte; lineal prácticamente nula; negativa perfecta, respectivamente.

**54. Si un conjunto contiene siete variables numéricas, ¿cuántos pares diferentes pueden analizarse mediante Pearson?**  
C(7, 2) = 7!/(2!5!) = 7 × 6/2 = 21 pares.

## VII · Arquitectura

**55. ¿Cuáles son las principales capas de una arquitectura Big Data y qué función cumple cada una?**  
Ingesta: captura datos; almacenamiento: persiste y organiza; procesamiento: limpia, transforma, integra y analiza; consumo o servicio: facilita el acceso mediante BI, APIs y visualizaciones.

**56. ¿Cuál es la diferencia entre procesamiento Batch y Streaming?**  
Batch procesa datos acumulados por lotes; Streaming procesa flujos continuos conforme se reciben, con menor latencia.

**57. ¿Cuál es la diferencia entre Apache Spark, PySpark y Databricks?**  
Spark es un motor de procesamiento distribuido; PySpark es su API para Python; Databricks es una plataforma en la nube para ejecutar Spark y desarrollar soluciones de datos.

**58. ¿Qué es una SparkSession y para qué se utiliza en PySpark?**  
Es el punto de entrada a Spark para leer archivos, crear DataFrames y ejecutar SQL. Ejemplo: SparkSession.builder.appName("BigData").getOrCreate(), previa importación desde pyspark.sql.

**59. Explica qué realizan las instrucciones df = spark.read.parquet("viajes.parquet") y df.groupBy("payment_type").count().show().**  
La primera lee Parquet y crea un DataFrame de Spark. La segunda agrupa por tipo de pago, cuenta registros por grupo y muestra los resultados.

**60. ¿Cuáles son las principales diferencias entre las arquitecturas Lambda, Kappa y Lakehouse?**  
Lambda combina rutas Batch y Streaming; Kappa utiliza principalmente un flujo continuo y permite reprocesar eventos históricos; Lakehouse integra características de Data Lakes y Data Warehouses con formatos abiertos, control transaccional y metadatos.
