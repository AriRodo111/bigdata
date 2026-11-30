# Condiciones de calles para caminar

## Pregunta y alcance

¿Cómo se distribuyeron las quejas por pavimento y banquetas durante 2025? El registro cuenta cuándo NYC311 abrió una solicitud. Esta fecha permite comparar el volumen de atención ciudadana a lo largo de doce meses y entre distritos. La unidad de observación es una solicitud identificada por su clave. La unidad geográfica es el lugar del incidente registrado. Una misma banqueta puede motivar varios folios y algunas personas pueden encontrar barreras para reportar. La pregunta interesa tanto al personal que recibe solicitudes como a quienes planean inspecciones o estudian el acceso peatonal.

El objetivo general es describir las solicitudes mediante un flujo reproducible que procese en PySpark y Spark SQL y presente cuatro vistas en Tableau. Los objetivos medibles son conciliar el número de solicitudes con el de identificadores aceptados, cuantificar la cobertura geográfica, calcular frecuencias por mes, borough, detalle y ZIP y comprobar que los cuatro cortes se remontan al mismo total o documentan su denominador.

## Origen de las solicitudes

NYC311 recibe peticiones de servicio y las canaliza a las agencias competentes. El dato permite estudiar lo que llega al sistema. Identificar una reparación exige otra fuente, como las órdenes cerradas del Department of Transportation (DOT). El proyecto conserva el campo de agencia que entrega NYC311. Los dos subconjuntos que pide el Excel proceden de la misma tabla municipal, se descargan con filtros separados y conservan su procedencia. Se usa el intervalo local de creación desde el 1 de enero de 2025 incluido hasta el 1 de enero de 2026 excluido. Nueva York cambió en 2025 las etiquetas de interfaz a *Problem* y *Problem Detail*. Los identificadores de API siguen siendo `complaint_type` y `descriptor`. El portal separó el histórico de 2010–2019 y mantuvo el identificador original para los años a partir de 2020. [NYC311](https://portal.311.nyc.gov/about-nyc-311/) · [Tabla oficial y enlace asignado para ambas fuentes](https://data.cityofnewyork.us/d/erm2-nwe9) · [Cambios en el catálogo](https://www.nyc.gov/opendata/news/all-news/311-Service-Requests-Updates) · [Órdenes e inventarios del DOT](https://www.nyc.gov/html/dot/html/about/datafeeds.shtml)

## Fuente independiente y decisión de integración

La hoja *complejidad* recomienda agregar inventario vial o una fuente independiente. Elegimos el directorio de boroughs de City Planning para verificar nombres y códigos de forma reproducible. La comparación conserva los registros con distrito desconocido. El catálogo actual se usa exclusivamente como referencia territorial. El proyecto no asigna límites actuales a ubicaciones históricas.

| Alternativa oficial | Fecha, unidad y cobertura | Integración, calidad y costo | Decisión |
|---|---|---|---|
| Borough Boundaries, DCP | Versión 26C, 2026. Cinco boroughs con nombre, código y geometría sin agua | Proyección de dos campos. Nombre en mayúsculas como llave y un código único por borough. Costo bajo. | Incluir para validar cobertura y cardinalidad, sin utilizar la geometría. [DCP](https://data.cityofnewyork.us/d/gthc-hcne) |
| Street Pavement Ratings, DOT | Inspecciones de tramos de calle en los cinco distritos, con fecha de inspección y escala 1–10. El mapa consultado es posterior a 2025. | Requeriría seleccionar medición vigente en la fecha del reporte, localizar tramo e inspección y documentar cobertura. Las banquetas tienen otra unidad física. Costo alto. | Reservar para un estudio de concordancia entre inspección y reporte. [DOT](https://data.cityofnewyork.us/d/h933-akrx) |
| Street Centerline, OTI | Red de segmentos viales con rangos de direcciones y tipo de segmento, de actualización semanal. La edición consultada es de 2026. | Un cruce espacial necesita coordenadas válidas, tolerancia, versión temporal y desambiguación en intersecciones. La longitud vial sería un denominador diferente de longitud de banquetas. Costo alto. | Reservar para tasas por longitud cuando se consiga el corte 2025 y se valide el emparejamiento. [OTI](https://data.cityofnewyork.us/d/inkn-q76z) |

La consulta auxiliar de DCP selecciona `borocode,boroname`, ordena por código y guarda los cinco registros en `referencias/boroughs_dcp.csv`. El script `src/verificar_distritos.py` coteja el agregado para Tableau contra este archivo. Dos restricciones de unicidad protegen ambas llaves. Después de la unión verifica filas conservadas, suma de solicitudes y cobertura de los cinco códigos. [Consulta exacta](https://data.cityofnewyork.us/resource/gthc-hcne.csv?%24select=borocode%2Cboroname&%24order=borocode)

## Lectura de resultados

El mes describe aperturas y el detalle describe la clasificación registrada. La cobertura del 311 depende de la población expuesta, extensión vial, tránsito peatonal, acceso a los canales de atención y hábitos de reporte. Las frecuencias sin denominador de exposición permiten priorizar dónde revisar la demanda registrada. Para evaluar riesgo individual, necesidades de reparación o causalidad harían falta inspecciones, uso de la infraestructura y un diseño adicional.
