# Ejecutar el análisis del equipo 08

## En el workspace

1. Inicie sesión en el workspace institucional o gratuito que ya utilice y abra **Workspace → Import**. Seleccione `notebooks/Proyecto_Final_BigData.ipynb`. La alternativa `Proyecto_Final_Databricks.py` contiene el mismo código. Importe solo una versión.
2. Seleccione un cómputo autorizado con Python, Spark SQL, Delta Lake y acceso a volúmenes de Unity Catalog. La sesión `spark` ya existe. Use un catálogo autorizado para el curso. Si un administrador ya proporcionó el catálogo `bigdata_equipo08`, puede conservar el valor inicial. Para otro catálogo cambie el widget `catalogo` antes de procesar datos. Los widgets aparecen al ejecutar la primera celda de configuración. Si esa primera ejecución falla por el catálogo, cambie los valores y vuelva a ejecutarla.
3. Introduzca nombres de esquemas exclusivos del proyecto en los widgets `bronze`, `silver` y `gold`. Si dispone de un solo esquema de trabajo, repita su nombre en los tres. Se necesita USE CATALOG, USE SCHEMA, creación o acceso de escritura al volumen, y CREATE TABLE. Si el esquema aún no existe, también necesita permiso para crearlo. El notebook muestra los catálogos visibles y crea las estructuras en el destino elegido.
4. Pulse **Run all**. La unidad 02 descarga ambos subconjuntos mediante HTTPS. Para trabajar sin salida a Internet, copie previamente el contenido de `data/raw/nyc311_2025` (incluido `manifest.json`) a `/Volumes/<catálogo>/<esquema_bronze>/equipo08_nyc311/raw/nyc311_2025/`. Al reusar una descarga comprueba cada hash. Si la extracción está incompleta, conserve esa carpeta y seleccione otro nombre en `instantanea`.
5. Observe los conteos Bronze de la sección 03, la exploración y las reglas (04–05), los rechazos en 06, los atípicos, la equivalencia SQL/PySpark en 07 y las sumas Gold en 08. Las tablas Delta tienen **nombre estable** (`catálogo.bronze.street_condition`, `catálogo.silver.complaints_integrated`, `catálogo.gold.monthly_complaints`, etc.). Repetir la ejecución reemplaza solo esas tablas del proyecto. En la sesión también existen las vistas temporales `e08_silver_complaints_integrated` y `e08_gold_*`.
6. En Catalog Explorer localice el volumen `equipo08_nyc311` del esquema Bronze. Dentro de `exports/<ejecución>/` descargue los CSV y `validation.json`. Un directorio sin este último archivo indica salida incompleta. Abra `dashboard_dataset.csv` en Tableau como única fuente de las cuatro vistas. ZIP es texto y mes es fecha.
7. Para la evaluación guarde una copia del notebook con las salidas reales de esa sesión. Anote la versión de Runtime, nombre de catálogo/esquemas usados y conteos del manifiesto. Compare `validation.json` de esa sesión con la evidencia local. Una nueva descarga puede cambiar por actualizaciones de NYC 311.

La reejecución reutiliza los originales completos (verifica cada SHA-256) y sobrescribe únicamente las tablas del proyecto. Cada ejecución crea su propia carpeta `exports/<ejecución>/`, de modo que los CSV anteriores quedan disponibles. Use la corrida cuyo directorio contenga `validation.json`.

## Resultado de la ejecución verificada (29/11/2026)

- Cómputo: Databricks Free Edition, serverless, Spark 4.2.0. Workspace → Import (fuera de la Git folder) → **Run all**: 12 celdas de código, 0 errores, unos 5 minutos.
- La salida a Internet hacia `data.cityofnewyork.us` **funcionó** desde el cómputo.
- Se creó el catálogo `bigdata_equipo08` con los esquemas `bronze`, `silver`, `gold`, el volumen `equipo08_nyc311` y 14 tablas Delta.
- Ingesta: 70 330 Street y 25 807 Sidewalk, iguales al conteo esperado de la API. 96 137 solicitudes integradas, 0 rechazadas, 42 comprobaciones aprobadas.
- Los CSV de `exports/` se descargaron del volumen (Catalog Explorer → volumen → `exports/<ejecución>/` → ⋮ → *Download file*).
- Los commits desde Databricks guardan el notebook **sin resultados** si el administrador no habilita *Allow repos to export IPYNB output* y el archivo `.databricks/commit_outputs`. Para conservar las salidas use *File → Export → IPython Notebook* con «Include outputs».

## Comprobación local con Spark

En el Mac se utilizó el entorno de la materia con PySpark 4.3.0 y Java 21. Desde Terminal, sitúese en la carpeta del proyecto. El siguiente ejemplo requiere el entorno de la materia, espacio para archivos Parquet temporales y permiso para que Spark abra sockets locales.

```sh
export EQUIPO08_PROJECT="$PWD"
export EQUIPO08_RUN="$PWD/.runs"
export EQUIPO08_LOCAL=1
export SPARK_LOCAL_IP=127.0.0.1
"$HOME/Desktop/BigData/.venv/bin/python" notebooks/Proyecto_Final_Databricks.py
```

En otro equipo use un intérprete con PySpark y Java compatibles. Localmente se crean archivos Parquet y vistas temporales. El último mensaje indica dónde quedaron las exportaciones. Para volver a verificar una instantánea, ejecute `python3 src/ingestion.py data/raw/nyc311_2025`. Para descargar una nueva, indique una carpeta vacía diferente. No combine páginas de distintas instantáneas. Una descarga parcial, un error HTTPS o un hash distinto detienen el proceso. Las páginas de prueba están aisladas en directorios temporales creados por las pruebas unitarias.
