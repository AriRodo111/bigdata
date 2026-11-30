# Guía de las 60 preguntas del tercer parcial

Grupos 511 y 512 · agosto–diciembre de 2026. Se conservaron el orden y las respuestas recuperadas de las siete páginas del PDF. Se normalizaron los saltos de línea. El enunciado 53 tiene una fuente sin correspondencia Unicode recuperable. Su respuesta se conserva. Las explicaciones, ejercicios y repreguntas son material de estudio del equipo.

## I · Bases teóricas

### 1. ¿Cuál es la diferencia entre probabilidad, estadística descriptiva, estadística inferencial y análisis predictivo?

**Respuesta oficial.** La probabilidad cuantifica la incertidumbre; la estadística descriptiva resume los datos observados; la inferencial permite generalizar desde una muestra a una población, y el análisis predictivo estima resultados futuros o desconocidos mediante modelos.

**Para memorizar.** La probabilidad cuantifica incertidumbre. La descripción resume observaciones, la inferencia generaliza bajo supuestos y la predicción estima valores desconocidos.

**Ejemplo complementario para desarrollar en voz alta.** Contar solicitudes de marzo describe el registro. Estimar mediante una muestra la proporción de usuarios satisfechos sería inferencia. Pronosticar solicitudes para abril requeriría validar un modelo en datos posteriores.

**Error frecuente.** Generalizar de las quejas a todos los daños físicos.

**Repregunta.** ¿Qué hace el equipo? Describe las solicitudes registradas en 2025.

**Palabras clave.** Probabilidad, estadística descriptiva, inferencial y análisis predictivo

### 2. Si de una producción de 10,000 piezas se identifican 250 defectuosas, ¿cuál es la probabilidad observada de obtener una pieza defectuosa y cuántas se esperarían en una producción de 20,000 piezas?

**Respuesta oficial.** P = 250/10,000 = 0.025 = 2.5%. Si se mantiene la proporción, se esperarían 20,000 × 0.025 = 500 piezas defectuosas.

**Para memorizar.** Divide eventos observados entre ensayos y multiplica esa proporción por el número de ensayos futuros comparables.

**Ejemplo complementario para desarrollar en voz alta.** Ejercicio complementario: 8 piezas defectuosas entre 400 dan 8/400 = 0.02. Para 1,500 piezas producidas en condiciones comparables, 1,500 × 0.02 = 30 defectuosas esperadas. La cifra real podría variar.

**Error frecuente.** Confundir 0.02 con 0.02 %.

**Repregunta.** ¿Qué supone la extrapolación? Que la probabilidad de defecto permanece aproximadamente estable.

**Palabras clave.** Probabilidad observada y cantidad esperada de piezas defectuosas

### 3. ¿Qué información proporciona la desviación estándar de un conjunto de datos?

**Respuesta oficial.** Indica la dispersión de los valores respecto a su media. Una desviación pequeña indica mayor concentración y una grande, mayor variabilidad.

**Para memorizar.** Mide la dispersión alrededor de la media en las unidades de la variable.

**Ejemplo complementario para desarrollar en voz alta.** Para la población {2,4,6}, la media es 4. Las desviaciones al cuadrado suman 8. La desviación poblacional es √(8/3) ≈ 1.63. La muestral es √(8/2) = 2.

**Error frecuente.** Dividir siempre entre n sin precisar la población.

**Repregunta.** ¿En qué unidad se expresa? En la unidad de la variable original.

**Palabras clave.** Desviación estándar

### 4. ¿Qué diferencia existe entre los datos, la información y el conocimiento?

**Respuesta oficial.** Los datos son valores individuales; la información surge al organizarlos y procesarlos; el conocimiento surge al interpretar la información para explicar comportamientos o tomar decisiones.

**Para memorizar.** Al contextualizar un registro se obtiene información. Una interpretación justificada permite usarla para decidir.

**Ejemplo complementario para desarrollar en voz alta.** Una fecha y un tipo son datos. Un conteo por mes informa cuándo se registró la demanda. Reconocer sesgos antes de proponer una inspección aporta conocimiento para la decisión.

**Error frecuente.** Confundir una observación con una explicación causal.

**Repregunta.** ¿Qué dato adicional ayudaría? Longitud de calles o población de referencia por zona.

**Palabras clave.** Datos, información y conocimiento

### 5. ¿Por qué Big Data no consiste únicamente en almacenar grandes cantidades de datos?

**Respuesta oficial.** También implica gestionar, procesar y analizar datos, identificar patrones, generar información útil y apoyar decisiones.

**Para memorizar.** También requiere capturar, procesar, gobernar y consultar datos según su escala y uso.

**Ejemplo complementario para desarrollar en voz alta.** Guardar archivos crudos conserva evidencia. Un proceso repetible valida identificadores, integra esquemas y construye agregados consultables. El respaldo por sí solo no responde la pregunta analítica.

**Error frecuente.** Llamar análisis a una copia de archivos.

**Repregunta.** ¿Qué evidencia demuestra procesamiento? La reconciliación entre solicitudes válidas y agregados.

**Palabras clave.** Big Data más allá del almacenamiento

### 6. ¿Qué son los macrodatos y por qué requieren tecnologías diferentes a las convencionales?

**Respuesta oficial.** Son conjuntos masivos, complejos y dinámicos que pueden superar las capacidades del software convencional y requieren tecnologías escalables.

**Para memorizar.** Divide datos y trabajo entre particiones y combina resultados parciales.

**Ejemplo complementario para desarrollar en voz alta.** Para contar por distrito, varios ejecutores pueden contar localmente y Spark reúne los parciales por distrito. El intercambio entre nodos consume tiempo y red, por lo que la distribución tiene un costo.

**Error frecuente.** Suponer que usar más nodos siempre acelera.

**Repregunta.** ¿Qué operación puede requerir intercambio? Agrupar registros de una misma clave repartidos entre particiones.

**Palabras clave.** Macrodatos y tecnologías escalables

### 7. ¿Cuáles son las cinco V del Big Data y qué representa cada una?

**Respuesta oficial.** Volumen: cantidad de datos; velocidad: rapidez de generación y procesamiento; variedad: diversidad de formatos y fuentes; veracidad: calidad y confiabilidad; valor: utilidad del análisis.

**Para memorizar.** Volumen, velocidad, variedad, veracidad y valor describen retos diferentes.

**Ejemplo complementario para desarrollar en voz alta.** El volumen se mide en filas o bytes. La velocidad se relaciona con altas y actualizaciones. La variedad aparece en texto, fechas y coordenadas. La veracidad exige validar claves. El valor depende de la decisión que el análisis facilita.

**Error frecuente.** Usar velocidad como sinónimo de tamaño.

**Repregunta.** ¿Cómo observarías veracidad? Midiendo registros inválidos y documentando sus consecuencias.

**Palabras clave.** Cinco V de Big Data

### 8. Una organización almacena millones de registros con duplicados, valores incorrectos e inconsistencias. ¿Qué dimensiones del Big Data se ven principalmente afectadas?

**Respuesta oficial.** La veracidad, por los problemas de calidad, y el valor, porque las inconsistencias pueden provocar conclusiones incorrectas.

**Para memorizar.** La calidad mide aptitud para un uso y sustenta la confianza en una conclusión.

**Ejemplo complementario para desarrollar en voz alta.** Un registro con ZIP ausente puede contar en la tendencia mensual. Para un mapa por ZIP falta una dimensión esencial. Reportar cuántos quedan fuera permite interpretar la cobertura de ese mapa.

**Error frecuente.** Descartar toda fila incompleta.

**Repregunta.** ¿Qué denominador elegirías? El conjunto elegible para la visualización, con su cobertura declarada.

**Palabras clave.** Calidad, veracidad y valor

### 9. ¿Cuál es la diferencia entre datos estructurados, semiestructurados y no estructurados?

**Respuesta oficial.** Los estructurados tienen un esquema definido, como tablas; los semiestructurados tienen elementos organizativos sin esquema tabular rígido, como JSON; los no estructurados carecen de un esquema tabular predefinido, como imágenes y audios.

**Para memorizar.** Las tablas tienen esquema explícito, JSON organiza claves flexibles y el contenido libre requiere interpretación adicional.

**Ejemplo complementario para desarrollar en voz alta.** Una fila con columnas tipadas es estructurada. Un objeto JSON puede omitir claves opcionales. Una fotografía de una banqueta es contenido no estructurado aunque su archivo tenga metadatos.

**Error frecuente.** Clasificar un archivo solo por su extensión.

**Repregunta.** ¿Puede un CSV ser difícil de procesar? Sí, sus columnas pueden contener formatos inconsistentes.

**Palabras clave.** Datos estructurados, semiestructurados y no estructurados

### 10. ¿Qué diferencia existe entre integración, transformación y consolidación de datos?

**Respuesta oficial.** La integración combina fuentes; la transformación modifica estructura, formato o contenido; la consolidación reúne los datos en un conjunto o repositorio unificado.

**Para memorizar.** Transformar modifica una representación, integrar hace compatibles fuentes y consolidar reúne los resultados para su uso.

**Ejemplo complementario para desarrollar en voz alta.** Convertir una fecha textual en fecha tipada es transformar. Alinear campos de calle y banqueta y unir filas es integrar. Materializar la tabla depurada facilita consultas repetibles.

**Error frecuente.** Usar JOIN para apilar solicitudes.

**Repregunta.** ¿Cuándo usarías JOIN? Al añadir atributos mediante una clave con cardinalidad verificada.

**Palabras clave.** Integración, transformación y consolidación

## II · Roles y negocio

### 11. ¿Cuál es la diferencia entre las responsabilidades de un Data Engineer y un Data Scientist?

**Respuesta oficial.** El Data Engineer desarrolla procesos de ingesta, almacenamiento, transformación e integración. El Data Scientist identifica patrones, construye modelos y genera predicciones.

**Para memorizar.** El ingeniero construye datos fiables y accesibles. El científico formula y evalúa métodos estadísticos o predictivos.

**Ejemplo complementario para desarrollar en voz alta.** En este proyecto la paginación y la trazabilidad son ingeniería. Estimar la demanda futura con validación temporal sería una extensión de ciencia de datos y necesitaría un objetivo separado.

**Error frecuente.** Afirmar que cualquier tablero entrena un modelo.

**Repregunta.** ¿Qué comparten los roles? El entendimiento de la fuente y de los sesgos.

**Palabras clave.** Data Engineer y Data Scientist

### 12. ¿Cuál es la función de un Data Architect dentro de un proyecto de Big Data?

**Respuesta oficial.** Diseñar la arquitectura de datos, definir cómo se almacenan, integran, organizan y consumen, y seleccionar tecnologías adecuadas.

**Para memorizar.** Define componentes, interfaces, modelos, estándares y dependencias según requisitos.

**Ejemplo complementario para desarrollar en voz alta.** Si se exige trazabilidad, diseña una capa que conserve los originales y otra para transformaciones. Decide qué motor procesa, dónde persisten las tablas y quién puede escribirlas.

**Error frecuente.** Enumerar marcas sin explicar el flujo.

**Repregunta.** ¿Qué justifica la capa cruda? Permite auditar la extracción y repetir la limpieza.

**Palabras clave.** Data Architect

### 13. ¿Qué diferencia existe entre un Data Analyst y un Machine Learning Engineer?

**Respuesta oficial.** El Data Analyst genera indicadores, reportes y visualizaciones; el Machine Learning Engineer implementa, despliega y mantiene modelos en producción.

**Para memorizar.** El analista interpreta indicadores. El ingeniero de ML despliega y supervisa modelos en operación.

**Ejemplo complementario para desarrollar en voz alta.** El analista revisa qué distritos concentran solicitudes y si hay cobertura desigual. Operar un pronóstico implicaría versionar, desplegar y monitorear predicciones frente a nuevos resultados.

**Error frecuente.** Confundir una agregación con una predicción.

**Repregunta.** ¿Cuál rol explica el dashboard? El analista.

**Palabras clave.** Data Analyst y Machine Learning Engineer

### 14. ¿Cuál es la diferencia entre un Data Governance Specialist y un Data Quality Engineer?

**Respuesta oficial.** El primero establece políticas, estándares y responsabilidades; el segundo implementa controles de calidad, completitud, consistencia y validez.

**Para memorizar.** Gobernanza define responsabilidades, acceso y políticas. Calidad comprueba reglas y gestiona incidencias.

**Ejemplo complementario para desarrollar en voz alta.** Definir quién puede publicar una tabla y qué campos difundir es gobernanza. Contar claves duplicadas y aislar registros con conflicto son actividades de calidad.

**Error frecuente.** Suponer que todos los datos públicos deben redistribuirse completos.

**Repregunta.** ¿Qué artefacto ayuda a ambas? Un diccionario con procedencia, significado y reglas.

**Palabras clave.** Data Governance Specialist y Data Quality Engineer

### 15. ¿Por qué la comprensión del negocio debe realizarse antes de seleccionar los datos y construir un modelo?

**Respuesta oficial.** Permite identificar la problemática, objetivos y resultados esperados, evitando soluciones técnicamente correctas que no aporten valor.

**Para memorizar.** La pregunta determina la unidad de análisis, las fuentes, los filtros y la evidencia necesaria.

**Ejemplo complementario para desarrollar en voz alta.** Si la profesora pregunta por quejas durante 2025, se agrupa por fecha de creación. Seleccionar por cierre respondería otra pregunta y excluiría reportes abiertos.

**Error frecuente.** Elegir el modelo antes de definir el objetivo.

**Repregunta.** ¿Cuál es la unidad aquí? Una solicitud identificada por su clave.

**Palabras clave.** Comprensión del negocio antes de seleccionar datos y modelos

### 16. ¿Cuál es la diferencia entre el macroentorno y el microentorno de una empresa?

**Respuesta oficial.** El macroentorno comprende factores externos económicos, políticos, sociales y tecnológicos; el microentorno comprende actores cercanos como clientes, proveedores y competidores.

**Para memorizar.** El macroentorno reúne condiciones generales y el microentorno, actores y circunstancias inmediatas.

**Ejemplo complementario para desarrollar en voz alta.** Una política municipal y un fenómeno meteorológico amplio forman parte del contexto general. El canal 311, la agencia receptora y los usuarios concretos forman parte del entorno operativo cercano.

**Error frecuente.** Atribuir un pico a una causa contextual sin comprobarla.

**Repregunta.** ¿Cómo tratar una hipótesis causal? Plantearla como hipótesis y buscar evidencia independiente.

**Palabras clave.** Macroentorno y microentorno

### 17. ¿Qué significa considerar los datos como un activo estratégico de una organización?

**Respuesta oficial.** Reconocer que generan conocimiento para mejorar procesos, anticipar cambios, identificar oportunidades y apoyar decisiones.

**Para memorizar.** Cuando apoyan decisiones repetibles con calidad, responsabilidad y acceso adecuados.

**Ejemplo complementario para desarrollar en voz alta.** Una serie trazable de solicitudes puede orientar dónde investigar primero. El valor aumenta si se conocen las limitaciones y si una inspección posterior verifica las condiciones físicas.

**Error frecuente.** Equiparar cantidad de registros con valor.

**Repregunta.** ¿Qué riesgo reduce la trazabilidad? Actuar sobre cifras cuyo origen no puede explicarse.

**Palabras clave.** Datos como activo estratégico

## III · Python y Git

### 18. ¿Cuál es la diferencia entre un DataFrame y una Series en Pandas?

**Respuesta oficial.** Un DataFrame es bidimensional, con filas y columnas; una Series es unidimensional y tiene un índice.

**Para memorizar.** Una Series es una secuencia unidimensional con índice. Un DataFrame tiene filas y columnas etiquetadas.

**Ejemplo complementario para desarrollar en voz alta.** En Pandas, una columna seleccionada con un nombre escalar suele dar una Series si los nombres son únicos. Una selección con una lista conserva el eje de columnas incluso si solo pide una.

**Error frecuente.** Confundir una tabla de una columna con una Series.

**Repregunta.** ¿Cómo compruebas la dimensionalidad? Con .ndim y .shape.

**Palabras clave.** DataFrame y Series

### 19. ¿Cuál es la diferencia entre los indexadores loc e iloc de Pandas?

**Respuesta oficial.** loc selecciona por etiquetas e iloc por posiciones numéricas. La posición no necesariamente coincide con la etiqueta del índice.

**Para memorizar.** loc selecciona por etiquetas o máscara booleana e iloc por posiciones enteras.

**Ejemplo complementario para desarrollar en voz alta.** Con índice [10,20,30], df.loc[20] selecciona la etiqueta 20 y df.iloc[1] la segunda fila. Los cortes por etiqueta pueden incluir ambos extremos. Los cortes posicionales excluyen el final.

**Error frecuente.** Suponer que índice equivale siempre a posición.

**Repregunta.** ¿Qué hace iloc[-1]? Selecciona la última fila.

**Palabras clave.** loc e iloc

### 20. ¿Qué diferencia existe entre df["population"] y df[["population"]]?

**Respuesta oficial.** La primera devuelve una Series; la segunda, un DataFrame de una columna.

**Para memorizar.** Usa df[["population"]] para un DataFrame y df["population"] para una Series con nombres de columna únicos.

**Ejemplo complementario para desarrollar en voz alta.** En una tabla de n filas la selección con lista tiene forma (n,1). La Series tiene forma (n,). Esto afecta cómo se aplican métodos o qué forma de entrada recibe un estimador.

**Error frecuente.** Afirmar que ambas selecciones producen la misma dimensión.

**Repregunta.** ¿Cómo seleccionas dos columnas? df[["Entity","Year"]].

**Palabras clave.** Selección de columna como Series o DataFrame

### 21. Escribe una instrucción en Pandas para seleccionar los registros de México de 2020 y mostrar únicamente Entity y Year.

**Respuesta oficial.** df.loc[(df["Entity"] == "Mexico") & (df["Year"] == 2020), ["Entity", "Year"]]

**Para memorizar.** Combina las dos condiciones entre paréntesis con & y selecciona las columnas con loc.

**Ejemplo complementario para desarrollar en voz alta.** Ejemplo complementario: df.loc[(df["Entity"] == "Mexico") & (df["Year"] == 2020), ["Entity","Year"]]. Conviene revisar si el año es numérico y si la etiqueta real lleva acento antes del filtro.

**Error frecuente.** Usar and entre Series o comparar texto con entero.

**Repregunta.** ¿Qué revisarías ante un resultado vacío? Tipos y valores reales de ambas columnas.

**Palabras clave.** Filtrado de registros de México durante 2020

### 22. ¿Qué resultado devuelve df.iloc[0:5, 0:3]?

**Respuesta oficial.** Las primeras cinco filas y tres columnas, si existen suficientes registros y columnas.

**Para memorizar.** Selecciona hasta cinco filas y tres columnas por posición, empezando por cero.

**Ejemplo complementario para desarrollar en voz alta.** El primer intervalo incluye posiciones 0,1,2,3,4. El segundo incluye 0,1,2. Si solo hay tres filas, el corte devuelve las disponibles. Las etiquetas de índice originales se conservan.

**Error frecuente.** Contar seis filas o cuatro columnas.

**Repregunta.** ¿Incluye la posición 5? No, es el límite superior exclusivo.

**Palabras clave.** Interpretación de df.iloc[0:5, 0:3]

### 23. ¿Cuál es la diferencia entre Pandas, NumPy y Matplotlib dentro de un proceso de análisis de datos?

**Respuesta oficial.** Pandas manipula datos estructurados; NumPy realiza operaciones matemáticas sobre arreglos; Matplotlib representa gráficamente los resultados.

**Para memorizar.** Pandas organiza tablas, NumPy opera sobre arreglos y Matplotlib dibuja gráficos.

**Ejemplo complementario para desarrollar en voz alta.** Se puede leer una tabla con Pandas, calcular una magnitud mediante operaciones vectorizadas y pasar los resultados a Matplotlib para trazar una tendencia. Cada biblioteca resuelve una etapa diferente.

**Error frecuente.** Pensar que dibujar una línea realiza inferencia estadística.

**Repregunta.** ¿Cuál usarías para una matriz numérica? NumPy.

**Palabras clave.** Pandas, NumPy y Matplotlib

### 24. ¿Qué funcionalidades proporciona la biblioteca Scikit-learn?

**Respuesta oficial.** Preprocesamiento, selección de variables y modelos, reducción de dimensionalidad, entrenamiento y evaluación de clasificación, regresión y agrupamiento.

**Para memorizar.** Ofrece estimadores, preprocesamiento, métricas y herramientas de validación en Python.

**Ejemplo complementario para desarrollar en voz alta.** Para una práctica de clustering se pueden encadenar estandarización y K-Means. En un problema predictivo, un pipeline ajustado en entrenamiento ayuda a evitar que la evaluación use información futura.

**Error frecuente.** Interpretar fit como evaluación independiente.

**Repregunta.** ¿Qué hace predict? Aplica un estimador ya ajustado a nuevas observaciones.

**Palabras clave.** Scikit-learn

### 25. ¿Por qué Pandas puede resultar insuficiente para procesar grandes volúmenes de datos?

**Respuesta oficial.** Trabaja principalmente en la memoria RAM de una computadora; al superar los recursos disponibles pueden surgir problemas de memoria y rendimiento.

**Para memorizar.** La memoria y los recursos del proceso limitan el tamaño y el costo de las operaciones.

**Ejemplo complementario para desarrollar en voz alta.** Un archivo puede caber en disco y exceder la RAM al descomprimirse o al crear copias intermedias. Spark distribuye parte del trabajo. Convertir una tabla distribuida completa a Pandas vuelve a concentrarla en el controlador.

**Error frecuente.** Usar toPandas sobre todos los registros sin medir.

**Repregunta.** ¿Cuándo es razonable convertir? Después de agregar y comprobar que el resultado cabe en memoria.

**Palabras clave.** Limitaciones de Pandas

### 26. ¿Cuál es la diferencia entre git add, git commit y git push?

**Respuesta oficial.** git add prepara cambios; git commit los registra en el historial local; git push envía commits al repositorio remoto.

**Para memorizar.** add prepara contenido, commit crea una revisión local y push transmite referencias y objetos al remoto.

**Ejemplo complementario para desarrollar en voz alta.** Se revisa git diff, se preparan archivos concretos y se revisa git diff --cached antes de registrar un cambio. El historial debe reflejar revisiones reales y la participación de quien las hizo.

**Error frecuente.** Creer que guardar un archivo lo publica.

**Repregunta.** ¿Cuál paso necesita el remoto? push.

**Palabras clave.** git add, git commit y git push

### 27. ¿Por qué no se recomienda subir .venv a GitHub y qué función cumple requirements.txt?

**Respuesta oficial.** El entorno virtual puede reconstruirse y ocupa espacio innecesario. requirements.txt registra las dependencias para reproducir el entorno.

**Para memorizar.** El entorno aísla dependencias de Python. El archivo registra paquetes que se pueden reinstalar.

**Ejemplo complementario para desarrollar en voz alta.** Se puede crear un entorno con python3 -m venv .venv y usar su intérprete para instalar dependencias. Versiones fijadas mejoran repetibilidad. Java, permisos y el runtime de Spark se documentan por separado.

**Error frecuente.** Creer que requirements.txt instala por sí solo.

**Repregunta.** ¿Qué más conviene registrar? La versión del intérprete y la plataforma.

**Palabras clave.** Entornos virtuales y requirements.txt

## IV · Preparación y aprendizaje automático

### 28. ¿Qué es el aprendizaje automático y en qué se diferencia de la programación tradicional?

**Respuesta oficial.** Permite aprender patrones a partir de datos. En la programación tradicional se establecen reglas explícitas; en el aprendizaje automático se ajustan parámetros a partir de los datos.

**Para memorizar.** Un algoritmo de ML ajusta parámetros usando datos y un objetivo. Una regla explícita fija directamente la decisión.

**Ejemplo complementario para desarrollar en voz alta.** Definir que un ZIP válido cumple cinco dígitos es una regla. Entrenar un clasificador para categorizar texto requiere ejemplos, objetivo y evaluación. En ambos casos existe programación.

**Error frecuente.** Tratar una expresión regular como modelo entrenado.

**Repregunta.** ¿El conteo mensual aprende parámetros? No, aplica una agregación definida.

**Palabras clave.** Aprendizaje automático y programación tradicional

### 29. ¿Qué es un patrón dentro del contexto del aprendizaje automático?

**Respuesta oficial.** Una relación o regularidad recurrente que puede utilizarse para describir comportamientos o realizar predicciones.

**Para memorizar.** Es una regularidad observable cuya estabilidad y explicación deben comprobarse.

**Ejemplo complementario para desarrollar en voz alta.** Si varios meses muestran más solicitudes en una categoría, aparece un patrón descriptivo. Puede surgir por cobertura o por hábitos de reporte. Antes de generalizar hay que revisar cambios de registro y otros periodos.

**Error frecuente.** Confundir patrón con ley causal.

**Repregunta.** ¿Qué lo refuerza? Que persista bajo controles pertinentes y datos adicionales.

**Palabras clave.** Patrones

### 30. ¿Cuál es la diferencia entre las variables predictoras y la variable objetivo?

**Respuesta oficial.** Las predictoras (features) son las entradas del modelo; la objetivo (target) es el resultado que se desea predecir.

**Para memorizar.** Las predictoras son entradas disponibles al predecir. El objetivo es la cantidad o clase que se desea estimar.

**Ejemplo complementario para desarrollar en voz alta.** Si se quiere estimar tiempo de atención al recibir una queja, el tipo inicial puede ser predictor. La fecha real de cierre define parte del objetivo y todavía no está disponible en ese instante.

**Error frecuente.** Introducir como entrada información de cierre.

**Repregunta.** ¿Por qué sería fuga? Porque entrega información futura del resultado.

**Palabras clave.** Variables predictoras y objetivo

### 31. Si se desea predecir la esperanza de vida utilizando población, natalidad y mortalidad, ¿cuáles son las variables predictoras y la variable objetivo?

**Respuesta oficial.** Predictoras: población, natalidad y mortalidad. Objetivo: esperanza de vida.

**Para memorizar.** Identifica una esperanza de vida definida como objetivo y predictores disponibles en el lugar y año considerados.

**Ejemplo complementario para desarrollar en voz alta.** Ingreso per cápita y acceso a servicios podrían ser candidatos si se conocen al predecir. Se deben evaluar cobertura, desfase temporal y comparabilidad entre países. Son ejemplos de práctica y requieren verificar la fuente original.

**Error frecuente.** Usar una métrica que deriva directamente del objetivo.

**Repregunta.** ¿Por qué separar por tiempo? Para aproximar una predicción sobre años futuros.

**Palabras clave.** Variables de un caso de esperanza de vida

### 32. ¿Por qué es necesario explorar y limpiar los datos antes de entrenar un modelo?

**Respuesta oficial.** Los valores faltantes, duplicados, errores e inconsistencias pueden afectar los patrones aprendidos y la confiabilidad de los resultados.

**Para memorizar.** Explorar cuantifica problemas y distribuciones. Limpiar aplica decisiones explícitas basadas en esa evidencia.

**Ejemplo complementario para desarrollar en voz alta.** Antes de rellenar un distrito, se cuentan nulos y etiquetas desconocidas. Después se documenta si se conserva como desconocido y qué gráficos cambian de denominador. Se guardan los conteos anteriores y posteriores.

**Error frecuente.** Limpiar sin registrar la pérdida de filas.

**Repregunta.** ¿Cuál paso viene primero? Perfilar los datos originales.

**Palabras clave.** Exploración y limpieza

### 33. ¿Qué es un valor atípico y por qué no necesariamente debe eliminarse?

**Respuesta oficial.** Es una observación considerablemente diferente al resto. Puede representar un evento real y relevante; su tratamiento debe justificarse según el contexto.

**Para memorizar.** Investiga si es un error, un extremo válido o el efecto de mezclar poblaciones.

**Ejemplo complementario para desarrollar en voz alta.** Una concentración alta de quejas puede ser real y merece contexto. Una latitud fuera de [-90,90] es imposible. El criterio intercuartílico puede señalar observaciones para revisar sin justificar su descarte automático.

**Error frecuente.** Eliminar todo valor fuera de 1.5 IQR.

**Repregunta.** ¿Qué es IQR? El tercer cuartil menos el primero.

**Palabras clave.** Valores atípicos

### 34. ¿Cuál es la diferencia entre los conjuntos de entrenamiento, validación y prueba?

**Respuesta oficial.** Entrenamiento: ajuste de parámetros; validación: comparación y configuración de modelos; prueba: evaluación final con datos no utilizados para entrenar ni seleccionar el modelo.

**Para memorizar.** Entrenamiento ajusta parámetros, validación orienta elecciones y prueba estima rendimiento final independiente.

**Ejemplo complementario para desarrollar en voz alta.** Si se prueban distintos valores de complejidad, se elige con validación. El conjunto de prueba debe conservarse para la evaluación final. En predicción temporal la partición debe respetar la cronología.

**Error frecuente.** Ajustar hiperparámetros con la prueba.

**Repregunta.** ¿Qué pasa si reutilizas la prueba? La estimación puede volverse optimista.

**Palabras clave.** Entrenamiento, validación y prueba

### 35. ¿Por qué las transformaciones de los datos deben ajustarse utilizando únicamente el conjunto de entrenamiento?

**Respuesta oficial.** Para evitar que información de validación o prueba influya en el entrenamiento y produzca una evaluación artificialmente favorable.

**Para memorizar.** Aprender medias o rangos de validación o prueba filtra información que no estaría disponible al predecir.

**Ejemplo complementario para desarrollar en voz alta.** Se calcula μ y σ en entrenamiento y se reutilizan para transformar validación y prueba. En un pipeline, fit se ejecuta sobre entrenamiento y transform aplica los parámetros aprendidos.

**Error frecuente.** Hacer fit_transform a cada conjunto por separado.

**Repregunta.** ¿También afecta la imputación? Sí, la mediana u otros parámetros se aprenden en entrenamiento.

**Palabras clave.** Ajuste de transformaciones únicamente con entrenamiento

### 36. ¿Cuál es la diferencia entre aprendizaje supervisado y no supervisado?

**Respuesta oficial.** El supervisado utiliza entradas asociadas a resultados esperados; el no supervisado descubre patrones sin una variable objetivo conocida.

**Para memorizar.** El supervisado aprende con objetivos etiquetados. El no supervisado busca estructura sin esos objetivos.

**Ejemplo complementario para desarrollar en voz alta.** Predecir una categoría conocida requiere ejemplos con etiqueta. Agrupar zonas por perfiles de reportes puede prescindir de una clase previa, aunque la utilidad de los grupos debe examinarse.

**Error frecuente.** Decir que un clúster representa una clase verdadera.

**Repregunta.** ¿Agrupar por borough existente es clustering? No, es una agregación por etiqueta conocida.

**Palabras clave.** Aprendizaje supervisado y no supervisado

### 37. ¿Cuál es la diferencia entre clasificación, regresión y agrupamiento?

**Respuesta oficial.** Clasificación predice categorías; regresión estima valores numéricos; agrupamiento descubre grupos similares sin categorías previamente conocidas.

**Para memorizar.** Clasificación predice una clase, regresión estima una magnitud y agrupamiento construye grupos por similitud.

**Ejemplo complementario para desarrollar en voz alta.** Predecir si un caso cerrará tarde es clasificación. Predecir sus horas hasta el cierre es regresión. Agrupar perfiles de solicitudes sin etiqueta es clustering. La elección depende de la pregunta.

**Error frecuente.** Decidir por la biblioteca usada.

**Repregunta.** ¿Una clase 0/1 implica regresión? No, el código numérico puede representar una categoría.

**Palabras clave.** Clasificación, regresión y agrupamiento

### 38. ¿Qué tipo de problema corresponde a: a) predecir abandono de un cliente, b) estimar población del próximo año, c) descubrir perfiles de consumo?

**Respuesta oficial.** a) Clasificación supervisada. b) Regresión supervisada. c) Agrupamiento no supervisado.

**Para memorizar.** Examina si pide resumir registros, estimar una variable desconocida o descubrir agrupaciones.

**Ejemplo complementario para desarrollar en voz alta.** Cuántas solicitudes hubo por mes requiere conteo. Cuántas habrá el próximo mes requeriría pronóstico con información disponible al cierre del mes anterior. Parecen preguntas similares, pero sus métodos y evidencias cambian.

**Error frecuente.** Entrenar un modelo para computar totales conocidos.

**Repregunta.** ¿Qué solicita este proyecto? Distribuciones observadas durante 2025.

**Palabras clave.** Identificación del tipo de problema

### 39. ¿Cuál es la diferencia entre sobreajuste (overfitting) y subajuste (underfitting)?

**Respuesta oficial.** El sobreajuste se adapta excesivamente al entrenamiento y pierde generalización; el subajuste no representa adecuadamente los patrones existentes.

**Para memorizar.** En sobreajuste el modelo aprende detalles que no generalizan. En subajuste no captura ni la estructura de entrenamiento.

**Ejemplo complementario para desarrollar en voz alta.** Error bajo en entrenamiento y alto en validación sugiere sobreajuste si los conjuntos son comparables. Error alto en ambos puede indicar subajuste. También conviene revisar cambios de distribución y calidad de etiquetas.

**Error frecuente.** Diagnosticar solo con precisión de entrenamiento.

**Repregunta.** ¿Cómo reducir sobreajuste? Regularización, menor complejidad o más datos representativos.

**Palabras clave.** Overfitting y underfitting

### 40. ¿Cuál es la diferencia entre interpolación y extrapolación?

**Respuesta oficial.** La interpolación estima dentro del rango conocido; la extrapolación, fuera de él. Un buen ajuste histórico no garantiza predicciones futuras confiables.

**Para memorizar.** Interpolar estima dentro del intervalo observado y extrapolar fuera de él.

**Ejemplo complementario para desarrollar en voz alta.** Estimar un valor entre dos años conocidos es interpolación si el contexto es comparable. Proyectar después del último año es extrapolación. Una tendencia anterior puede cambiar, aunque el ajuste histórico sea bueno.

**Error frecuente.** Prometer la misma precisión fuera del rango.

**Repregunta.** ¿Qué debes comunicar? El soporte de los datos y la incertidumbre creciente.

**Palabras clave.** Interpolación y extrapolación

## V · K-Means

### 41. ¿Qué es K-Means y a qué paradigma pertenece?

**Respuesta oficial.** Es un algoritmo de aprendizaje no supervisado que divide observaciones en grupos mediante centroides y distancias.

**Para memorizar.** Busca K grupos que minimicen la suma de distancias euclidianas al cuadrado de los puntos a sus centroides.

**Ejemplo complementario para desarrollar en voz alta.** Alterna asignación y actualización. Con puntos [0,2,8,10] y centros iniciales 0 y 10, los grupos quedan [0,2] y [8,10]. Sus medias son 1 y 9. Los grupos dependen de la escala y la inicialización.

**Error frecuente.** Interpretar los números de clúster como orden de calidad.

**Repregunta.** ¿Es supervisado? No utiliza etiquetas objetivo para ajustar grupos.

**Palabras clave.** K-Means y aprendizaje no supervisado

### 42. ¿Qué representa el parámetro K en K-Means?

**Respuesta oficial.** El número de clústeres que se deben generar. Se establece antes del entrenamiento y puede seleccionarse mediante inercia y silueta.

**Para memorizar.** El número de grupos que se solicita antes de ajustar K-Means.

**Ejemplo complementario para desarrollar en voz alta.** K=1 resume todo con un centroide. Aumentar K permite describir más grupos pero complica la interpretación. Se valora si hay suficiente estructura y si el resultado se mantiene con otras inicializaciones.

**Error frecuente.** Elegir K por el número de columnas.

**Repregunta.** ¿Qué límite pone la muestra? No se pueden estimar más grupos no vacíos que puntos distintos.

**Palabras clave.** Parámetro K

### 43. ¿Cuáles son las principales etapas de K-Means?

**Respuesta oficial.** Inicializar K centroides, calcular distancias, asignar observaciones al centroide más cercano, actualizar centroides mediante medias y repetir hasta convergencia o límite de iteraciones.

**Para memorizar.** Inicializar centroides, asignar cada punto al más cercano y recalcular medias hasta converger o alcanzar un límite.

**Ejemplo complementario para desarrollar en voz alta.** En cada iteración se compara la distancia de cada observación a los K centros. Después cada centro se mueve a la media de los puntos asignados. Se comprueba si las asignaciones o los centros dejan de cambiar significativamente.

**Error frecuente.** Suponer que cada inicio alcanza el óptimo global.

**Repregunta.** ¿Cómo reducir dependencia del inicio? Usar inicialización adecuada y varias ejecuciones.

**Palabras clave.** Etapas del algoritmo

### 44. Si una observación tiene coordenadas (2, 3) y un centroide (5, 7), ¿cuál es la distancia euclidiana?

**Respuesta oficial.** d = √((5 − 2)² + (7 − 3)²) = √25 = 5 unidades.

**Para memorizar.** Se extrae la raíz de la suma de diferencias coordenada a coordenada al cuadrado.

**Ejemplo complementario para desarrollar en voz alta.** Ejercicio complementario: A=(1,2), B=(4,6). Las diferencias son 3 y 4. Sus cuadrados son 9 y 16. √(9+16)=5. Esto mide distancia en el espacio de variables bajo la escala elegida.

**Error frecuente.** Sumar las diferencias sin elevarlas al cuadrado.

**Repregunta.** ¿Qué pasa con coordenadas geográficas? Los grados de latitud y longitud no son distancias cartesianas uniformes en metros.

**Palabras clave.** Distancia euclidiana

### 45. Un clúster contiene (2, 4), (4, 6) y (6, 8). ¿Cuáles son las coordenadas del nuevo centroide?

**Respuesta oficial.** Cx = (2 + 4 + 6)/3 = 4; Cy = (4 + 6 + 8)/3 = 6. Centroide: (4, 6).

**Para memorizar.** Calcula la media de cada coordenada de los puntos de su grupo.

**Ejemplo complementario para desarrollar en voz alta.** Para (0,2), (2,4) y (4,6), las medias son (0+2+4)/3=2 y (2+4+6)/3=4. El centro es (2,4). Puede coincidir o no con un dato observado.

**Error frecuente.** Confundir centroide con el punto real más cercano.

**Repregunta.** ¿Es sensible a extremos? Sí, la media se desplaza con valores extremos.

**Palabras clave.** Centroides

### 46. ¿Por qué es recomendable estandarizar las variables antes de aplicar K-Means cuando tienen escalas diferentes?

**Respuesta oficial.** Porque una variable con valores numéricos mayores podría dominar las distancias y reducir la influencia de las demás.

**Para memorizar.** Las distancias dependen de las unidades. Centrar y dividir por desviación típica ayuda a hacer comparables las escalas.

**Ejemplo complementario para desarrollar en voz alta.** Si una variable está en pesos y otra en años, las diferencias en pesos pueden dominar. En una observación x=14 con media 10 y desviación 2, z=(14−10)/2=2.

**Error frecuente.** Afirmar que estandarizar elimina los atípicos.

**Repregunta.** ¿Qué hacer si la varianza es cero? Tratar la variable constante explícitamente, evitando dividir por cero.

**Palabras clave.** Estandarización

### 47. ¿Qué es la inercia en K-Means y qué sucede al incrementar K?

**Respuesta oficial.** Es la suma de las distancias cuadráticas al centroide asignado. Generalmente disminuye o permanece igual al aumentar K; minimizarla por sí sola no garantiza una agrupación adecuada.

**Para memorizar.** Suma las distancias cuadradas entre cada observación y su centroide asignado.

**Ejemplo complementario para desarrollar en voz alta.** Para [0,2] con centro 1 y [8,10] con centro 9, la inercia total es 1+1+1+1=4. La escala de las variables afecta la magnitud. Tiene sentido comparar K sobre los mismos datos y transformación.

**Error frecuente.** Escoger sin más el K con menor inercia.

**Repregunta.** ¿Por qué cae al aumentar K? Hay más centroides disponibles para representar los datos.

**Palabras clave.** Inercia

### 48. ¿En qué consiste el método del codo?

**Respuesta oficial.** Se grafica la inercia para distintos valores de K y se busca el punto donde aumentar K deja de reducir considerablemente la inercia.

**Para memorizar.** Examina dónde aumentar K empieza a producir reducciones pequeñas de inercia.

**Ejemplo complementario para desarrollar en voz alta.** Si pasar de uno a dos grupos reduce mucho la inercia y luego las mejoras son modestas, K=2 merece evaluación. El codo puede ser ambiguo. Conviene contrastar estabilidad, separación y utilidad.

**Error frecuente.** Asegurar que siempre hay un codo nítido.

**Repregunta.** ¿Qué graficas? El número K frente a la inercia del ajuste.

**Palabras clave.** Método del codo

### 49. ¿Qué mide el coeficiente de silueta y cómo se interpretan sus valores?

**Respuesta oficial.** Mide cohesión y separación. Cercano a 1: buena agrupación; cercano a 0: límite entre grupos; cercano a −1: posible asignación incorrecta.

**Para memorizar.** Para cada punto compara distancia media interna a con la menor distancia media a otro grupo b mediante (b−a)/max(a,b).

**Ejemplo complementario para desarrollar en voz alta.** Si a=2 y b=6, la silueta es 4/6≈0.67. Cerca de 1 indica buena separación, cerca de 0 frontera y negativa asignación potencialmente dudosa. Se revisa distribución y promedio.

**Error frecuente.** Usar la métrica convencional para K=1.

**Repregunta.** ¿Por qué se necesita otro grupo? Para calcular b como distancia al grupo vecino.

**Palabras clave.** Coeficiente de silueta

### 50. ¿Por qué utilizar tanto el método del codo como la silueta para seleccionar K?

**Respuesta oficial.** El codo analiza la dispersión interna y la silueta considera cohesión y separación; juntos permiten una decisión mejor fundamentada.

**Para memorizar.** Usa la inercia para detectar rendimientos decrecientes y la silueta para examinar separación.

**Ejemplo complementario para desarrollar en voz alta.** Cuando sugieren valores distintos, revisa tamaños, estabilidad y significado de los grupos. Un valor matemáticamente atractivo puede producir un grupo demasiado pequeño o poco útil para el problema.

**Error frecuente.** Sumar métricas con escalas incompatibles.

**Repregunta.** ¿Cómo justificar K? Mostrar curvas, características de grupos y decisión razonada.

**Palabras clave.** Uso combinado de codo y silueta

## VI · Correlación

### 51. ¿Qué es un modelo bidimensional y cómo puede representarse gráficamente?

**Respuesta oficial.** Representa observaciones mediante pares de variables X e Y. Un gráfico de dispersión permite identificar relaciones y tendencias.

**Para memorizar.** Cada punto representa un par de valores de la misma observación y permite inspeccionar forma, dispersión y extremos.

**Ejemplo complementario para desarrollar en voz alta.** Con precipitación y número diario de solicitudes cada punto sería un día. Una nube curva puede revelar relación incluso con Pearson cercano a cero. Es esencial alinear fechas y verificar cobertura.

**Error frecuente.** Emparejar variables de días diferentes.

**Repregunta.** ¿Qué observas antes de calcular r? Linealidad, puntos influyentes y rango de observación.

**Palabras clave.** Modelo bidimensional y gráfica de dispersión

### 52. ¿Qué mide el coeficiente de correlación de Pearson y cuál es su rango?

**Respuesta oficial.** Mide intensidad y dirección de la relación lineal entre variables numéricas. Su rango es de −1 a 1; el signo indica dirección y la magnitud absoluta, intensidad.

**Para memorizar.** Mide asociación lineal. Con varianzas positivas se calcula r=Σ[(x−x̄)(y−ȳ)]/√(Σ(x−x̄)²·Σ(y−ȳ)²), entre −1 y 1.

**Ejemplo complementario para desarrollar en voz alta.** Con x=(1,2,3) e y=(2,4,6), las desviaciones son (−1,0,1) y (−2,0,2). El numerador vale 4 y el denominador √(2·8)=4. Así r=1. La fórmula es material de explicación independiente.

**Error frecuente.** Interpretar r como pendiente o causalidad.

**Repregunta.** ¿Y con una variable constante? El denominador es cero y r queda indefinido.

**Palabras clave.** Correlación de Pearson y su rango

### 53. [Enunciado y coeficientes ilegibles en el PDF suministrado.]

**Respuesta oficial.** Positiva muy fuerte; negativa fuerte; lineal prácticamente nula; negativa perfecta, respectivamente.

**Para memorizar.** El signo indica dirección de la asociación lineal y la magnitud su intensidad relativa en el contexto.

**Ejemplo complementario para desarrollar en voz alta.** Un signo negativo significa que los valores altos de una variable tienden a acompañar valores bajos de la otra. Se revisa el diagrama y la posibilidad de factores comunes. Los coeficientes específicos del examen siguen pendientes del PDF.

**Error frecuente.** Inventar los valores del ejercicio o fijar umbrales universales.

**Repregunta.** ¿Un r cercano a cero descarta toda relación? Solo indica poca asociación lineal, puede haber una relación curva.

**Palabras clave.** Interpretación de coeficientes de correlación

### 54. Si un conjunto contiene siete variables numéricas, ¿cuántos pares diferentes pueden analizarse mediante Pearson?

**Respuesta oficial.** C(7, 2) = 7!/(2!5!) = 7 × 6/2 = 21 pares.

**Para memorizar.** Hay 21 pares distintos de variables sin repetición.

**Ejemplo complementario para desarrollar en voz alta.** Cada una puede combinarse con otras seis: 7×6=42 pares ordenados. Como (A,B) y (B,A) representan el mismo par, se divide entre dos: 42/2=21. En la matriz aparecen dos celdas por par.

**Error frecuente.** Contar los siete elementos de la diagonal.

**Repregunta.** ¿Cuál es la fórmula general? n(n−1)/2.

**Palabras clave.** Número de pares posibles entre siete variables

## VII · Arquitectura

### 55. ¿Cuáles son las principales capas de una arquitectura Big Data y qué función cumple cada una?

**Respuesta oficial.** Ingesta: captura datos; almacenamiento: persiste y organiza; procesamiento: limpia, transforma, integra y analiza; consumo o servicio: facilita el acceso mediante BI, APIs y visualizaciones.

**Para memorizar.** Identifica captura, almacenamiento, transformación y consumo, con controles y trazabilidad en cada etapa.

**Ejemplo complementario para desarrollar en voz alta.** La API entrega registros, Bronze conserva extracción, Silver estandariza y controla claves, Gold alimenta métricas comparables y Tableau presenta distribuciones. Indica qué evidencia demuestra cada paso realizado.

**Error frecuente.** Confundir una capa lógica con una máquina física.

**Repregunta.** ¿Dónde revisarías filas descartadas? En el registro de rechazos asociado a las reglas de Silver.

**Palabras clave.** Capas de arquitectura Big Data

### 56. ¿Cuál es la diferencia entre procesamiento Batch y Streaming?

**Respuesta oficial.** Batch procesa datos acumulados por lotes; Streaming procesa flujos continuos conforme se reciben, con menor latencia.

**Para memorizar.** Batch procesa conjuntos delimitados. Streaming procesa eventos conforme llegan con objetivos de latencia.

**Ejemplo complementario para desarrollar en voz alta.** El análisis de un año cerrado se puede ejecutar por lotes y reconciliar. Para alertas casi inmediatas serían importantes eventos tardíos, ventanas y estado. La frecuencia requerida cambia la elección.

**Error frecuente.** Llamar streaming a cualquier proceso programado.

**Repregunta.** ¿Un lote diario sigue siendo batch? Sí, si procesa conjuntos delimitados cada día.

**Palabras clave.** Batch y Streaming

### 57. ¿Cuál es la diferencia entre Apache Spark, PySpark y Databricks?

**Respuesta oficial.** Spark es un motor de procesamiento distribuido; PySpark es su API para Python; Databricks es una plataforma en la nube para ejecutar Spark y desarrollar soluciones de datos.

**Para memorizar.** Spark es el motor, PySpark es su interfaz de Python y Databricks es una plataforma que permite operar esos recursos y otros servicios.

**Ejemplo complementario para desarrollar en voz alta.** Un DataFrame expresa una transformación en Python mediante PySpark. Spark planifica el trabajo. El entorno Databricks proporciona el notebook y el cómputo, sujeto a permisos. Se puede utilizar Spark fuera de Databricks.

**Error frecuente.** Afirmar que Databricks es un lenguaje.

**Repregunta.** ¿Spark SQL usa otro conjunto de datos? Puede consultar la misma tabla o vista que PySpark.

**Palabras clave.** Apache Spark, PySpark y Databricks

### 58. ¿Qué es una SparkSession y para qué se utiliza en PySpark?

**Respuesta oficial.** Es el punto de entrada a Spark para leer archivos, crear DataFrames y ejecutar SQL. Ejemplo: SparkSession.builder.appName("BigData").getOrCreate(), previa importación desde pyspark.sql.

**Para memorizar.** Es el punto de entrada a DataFrames, lectura de datos y Spark SQL.

**Ejemplo complementario para desarrollar en voz alta.** Ejemplo de práctica: from pyspark.sql import SparkSession importa la clase. spark = SparkSession.builder.appName("BigData").getOrCreate() configura el nombre y obtiene o crea una sesión. En Databricks suele estar disponible como spark.

**Error frecuente.** Crear un contexto nuevo en cada celda.

**Repregunta.** ¿Cómo ejecutar SQL desde Python? Con spark.sql("SELECT 1 AS resultado").

**Palabras clave.** SparkSession

### 59. Explica qué realizan las instrucciones df = spark.read.parquet("viajes.parquet") y df.groupBy("payment_type").count().show().

**Respuesta oficial.** La primera lee Parquet y crea un DataFrame de Spark. La segunda agrupa por tipo de pago, cuenta registros por grupo y muestra los resultados.

**Para memorizar.** Usa spark.read.parquet para cargar el DataFrame y groupBy seguido de count para agregarlo.

**Ejemplo complementario para desarrollar en voz alta.** Ejemplo de práctica: df = spark.read.parquet("viajes.parquet") lee el esquema y construye el DataFrame. df.groupBy("payment_type").count().show() agrupa por tipo, cuenta filas y muestra el resultado. La ruta y la columna deben existir.

**Error frecuente.** Creer que show guarda una tabla.

**Repregunta.** ¿Qué operación dispara la presentación del resultado? show(), que ejecuta el plan necesario para mostrar filas.

**Palabras clave.** Lectura de Parquet y agrupación con PySpark

### 60. ¿Cuáles son las principales diferencias entre las arquitecturas Lambda, Kappa y Lakehouse?

**Respuesta oficial.** Lambda combina rutas Batch y Streaming; Kappa utiliza principalmente un flujo continuo y permite reprocesar eventos históricos; Lakehouse integra características de Data Lakes y Data Warehouses con formatos abiertos, control transaccional y metadatos.

**Para memorizar.** Lambda combina rutas batch y rápida. Kappa centra el procesamiento en un flujo de eventos reproducible. Lakehouse combina almacenamiento tipo lake y gestión analítica de tablas.

**Ejemplo complementario para desarrollar en voz alta.** Lambda debe mantener dos rutas consistentes. Kappa requiere retener eventos para reprocesar. Un lakehouse puede recibir lotes o flujos y ofrecer tablas transaccionales. Describen decisiones arquitectónicas que pueden coexistir.

**Error frecuente.** Afirmar que lakehouse exige streaming.

**Repregunta.** ¿Por qué elegir lotes aquí? La pregunta usa un periodo anual delimitado y tolera actualización periódica.

**Palabras clave.** Lambda, Kappa y Lakehouse
