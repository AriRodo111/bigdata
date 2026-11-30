# Databricks notebook source

# MAGIC %md
# MAGIC # Condiciones de calles para caminar · NYC 2025
# MAGIC **Universidad La Salle Bajío · Tópicos de Big Data · Grupo 512 · Equipo 08**  
# MAGIC Diego Gael Tierra Fría Peralta (80858) y Ariadna Georgina Gómez Robledo (81656).
# MAGIC
# MAGIC ¿Cómo se distribuyeron las solicitudes 311 de pavimento y banquetas por mes, distrito, categoría de daño y código postal durante 2025? Una solicitud es el registro de atención de un reporte. Una concentración identifica demanda registrada por el sistema y puede orientar la revisión de zonas. El diagnóstico físico requiere inspección y denominadores de exposición.
# MAGIC
# MAGIC Se analizarán las solicitudes creadas desde el 1 de enero de 2025 hasta antes del 1 de enero de 2026, por fecha civil de Nueva York. Se recuperan dos subconjuntos del mismo origen, se comprueba su integridad, se documenta su cobertura y se calculan cuatro distribuciones reconciliadas con el total integrado.
# MAGIC
# MAGIC **Evidencia de esta copia.** Ejecutado de principio a fin en Databricks Free Edition (cómputo serverless, Spark 4.2.0) el 29 de noviembre de 2026 (ejecución `20261129T072350Z_0ef30ab7`) y repetido el 30 de noviembre de 2026 con los comentarios del código (ejecución `20261130T064400Z_d28086f7`); las salidas guardadas en este archivo son las de la segunda, con el mismo resultado. Catálogo `bigdata_equipo08`. Resultado: 0 errores, 42 comprobaciones aprobadas, 96 137 solicitudes integradas y 0 rechazadas. Las tablas Delta están en los esquemas `bronze`, `silver` y `gold`, y los CSV en el volumen `equipo08_nyc311`. Los seis CSV agregados coinciden fila por fila con una ejecución local de comprobación (Spark 4.3.0), que no sustituye a esta ejecución. Se repitió la ejecución una segunda vez: reutilizó los archivos verificados, sobrescribió solo las tablas del proyecto (3 en Bronze, 4 en Silver y 7 en Gold, sin duplicados) y repitió las 42 comprobaciones.

# COMMAND ----------

# MAGIC %md
# MAGIC ## 00 · Planteamiento del problema, objetivos y alcance
# MAGIC **Contexto.** NYC 311 es el servicio con el que la Ciudad de Nueva York recibe peticiones ciudadanas y las canaliza a la agencia competente. Cada petición queda registrada como una *solicitud de servicio* con una clave única, una fecha de creación, una clasificación («Problem» y «Problem Detail») y datos territoriales. Las solicitudes de **Street Condition** (pavimento) y **Sidewalk Condition** (banquetas) describen lo que la población reportó sobre el espacio por el que camina.
# MAGIC
# MAGIC **Pregunta.** ¿Cómo se distribuyeron las quejas por pavimento y banquetas durante 2025? La distribución se examina en el tiempo (mes), en el territorio (distrito y código postal) y por categoría de daño.
# MAGIC
# MAGIC **Justificación.** Saber *cuándo* y *dónde* llega la demanda ciudadana ayuda a quien recibe y prioriza solicitudes y a quien estudia la accesibilidad peatonal. El volumen (decenas de miles de registros en una tabla pública de varios millones) justifica un flujo reproducible de ingesta, calidad e integración en Databricks.
# MAGIC
# MAGIC **Qué *no* mide.** Una solicitud es un reporte ciudadano, no un daño físico verificado. Más quejas no prueban peor infraestructura: influyen la población, la extensión del territorio, el tránsito peatonal, el acceso al sistema, los hábitos de reporte y los folios repetidos de un mismo problema. Por eso los resultados se leen como *demanda registrada*.
# MAGIC
# MAGIC **Objetivo general.** Analizar la distribución temporal, geográfica y categórica de las solicitudes 311 de pavimento y banquetas creadas en 2025, usando Databricks, PySpark, Spark SQL y Tableau.
# MAGIC
# MAGIC **Objetivos específicos (medibles).**
# MAGIC 1. Descargar por API los dos subconjuntos de 2025 y conciliar el conteo esperado con el descargado.
# MAGIC 2. Organizar Bronze, Silver y Gold en Unity Catalog (catálogo, esquemas, volumen y tablas Delta).
# MAGIC 3. Explorar cada subconjunto: dimensiones, tipos, nulos, duplicados, fechas, categorías, distritos, ZIP y coordenadas.
# MAGIC 4. Definir y aplicar las reglas de calidad RQ-01 a RQ-11 con conteos antes y después.
# MAGIC 5. Integrar los subconjuntos con `unionByName` y validar el distrito contra una dimensión oficial.
# MAGIC 6. Calcular los indicadores con PySpark y con Spark SQL y comprobar que coinciden.
# MAGIC 7. Generar las cuatro tablas Gold y un conjunto agregado para el dashboard, y exportarlos a CSV.
# MAGIC 8. Interpretar las cuatro visualizaciones y responder la pregunta con cifras reales.
# MAGIC
# MAGIC **Alcance.** Solicitudes con fecha de creación desde el 1 de enero de 2025 (incluido) hasta el 1 de enero de 2026 (excluido), por fecha civil de Nueva York (zona `America/New_York`). El análisis es **descriptivo**: no se entrenan modelos ni se infieren causas.
# MAGIC
# MAGIC **Resultado esperado.** Cuatro cortes (mes, distrito, categoría y ZIP) que suman el mismo total integrado o documentan su denominador, y un dashboard que los comunica.

# COMMAND ----------

# MAGIC %md
# MAGIC ## 00 · Fuentes de datos
# MAGIC | Fuente | Qué es | Enlace | Filtro en origen | Formato |
# MAGIC |---|---|---|---|---|
# MAGIC | 1 · NYC 311 — **Street Condition** | Solicitudes de pavimento (baches, hundimientos, reparaciones) | [https://data.cityofnewyork.us/d/erm2-nwe9](https://data.cityofnewyork.us/d/erm2-nwe9) | `complaint_type = 'Street Condition'` | JSON (API Socrata) → JSON Lines |
# MAGIC | 2 · NYC 311 — **Sidewalk Condition** | Solicitudes de banquetas | [https://data.cityofnewyork.us/d/erm2-nwe9](https://data.cityofnewyork.us/d/erm2-nwe9) | `complaint_type = 'Sidewalk Condition'` | JSON (API Socrata) → JSON Lines |
# MAGIC | Complementaria · Borough Boundaries (DCP) | Cinco distritos con nombre y código oficial; valida la geografía | [https://data.cityofnewyork.us/d/gthc-hcne](https://data.cityofnewyork.us/d/gthc-hcne) | — (5 filas) | CSV |
# MAGIC
# MAGIC **Las fuentes 1 y 2 no son plataformas distintas.** Ambas son subconjuntos de la misma tabla oficial, *311 Service Requests from 2020 to Present* (`erm2-nwe9`), y el Excel de asignación apunta al mismo enlace. Se descargan por separado, con filtros distintos, y se conserva la procedencia de cada una. El identificador asignado coincide con el vigente: la ciudad separó el histórico 2010–2019 en otra tabla y mantuvo `erm2-nwe9` para 2020 en adelante, por lo que contiene 2025. El portal rotuló las columnas como *Problem* y *Problem Detail*, pero la API conserva los nombres `complaint_type` y `descriptor`.
# MAGIC
# MAGIC **Periodo y zona horaria.** `created_date >= 2025-01-01T00:00:00` y `< 2026-01-01T00:00:00`. El campo es una fecha civil sin zona (hora local de Nueva York); se interpreta con `America/New_York`.
# MAGIC
# MAGIC **Verificación previa al desarrollo (29/11/2026).** La API oficial devolvió 70 330 solicitudes de Street Condition y 25 807 de Sidewalk Condition para ese intervalo (primera: 2025-01-01, última: 2025-12-31). La tabla tiene 48 columnas y se actualiza a diario.
# MAGIC
# MAGIC **Fuentes evaluadas y no incorporadas** (la hoja *complejidad* sugiere agregar inventario vial o una fuente independiente):
# MAGIC - [Street Pavement Ratings, DOT](https://data.cityofnewyork.us/d/h933-akrx): califica tramos de calle, no banquetas, y requiere localizar el tramo y la fecha de inspección. Costo alto. Se reserva para un estudio de concordancia.
# MAGIC - [Centerline, OTI](https://data.cityofnewyork.us/d/inkn-q76z): red vial para calcular tasas por longitud. Requiere un cruce espacial con tolerancia y versión del corte 2025. Costo alto.
# MAGIC - **Decisión:** se incorpora solo la dimensión de distritos de DCP, que se une por una llave de uno a muchos y no multiplica filas. No se sustituye ninguna fuente asignada.
# MAGIC
# MAGIC **Categorías vecinas excluidas por diseño.** El filtro es exacto. No se incluyen `Curb Condition` ni `Root/Sewer/Sidewalk Condition`, que son tipos distintos de NYC 311.

# COMMAND ----------

# MAGIC %md
# MAGIC ## 01 · Configuración, arquitectura y almacenamiento
# MAGIC El recorrido es API Socrata → archivos JSONL → Bronze → Silver → Gold → CSV → Tableau. El corte anual favorece un lote reproducible. Streaming sería pertinente si interesara el seguimiento continuo de cambios. El catálogo agrupa esquemas, los esquemas organizan tablas y el volumen contiene archivos. En Databricks, todas las tablas se escriben en Delta. El modo local de comprobación usa Parquet y Spark SQL.
# MAGIC
# MAGIC **Componentes y justificación.**
# MAGIC | Componente | Tecnología | Función | Entrada → salida |
# MAGIC |---|---|---|---|
# MAGIC | Origen | API Socrata de NYC Open Data | Entrega los registros filtrados y paginados | HTTPS → JSON |
# MAGIC | Ingesta | Python (`urllib`, reintentos, SHA-256) | Descarga, valida y guarda con manifiesto | API → JSON Lines en el volumen |
# MAGIC | Almacenamiento | Unity Catalog: catálogo, esquemas y **volumen** | Organiza archivos y tablas | — |
# MAGIC | Bronze | PySpark + **Delta Lake** | Datos originales como texto, más procedencia | JSONL → tabla Delta |
# MAGIC | Silver | PySpark (funciones nativas) | Limpia, normaliza, aplica reglas e integra | Bronze → tablas Delta limpias e integrada |
# MAGIC | Gold | Spark SQL + PySpark | Indicadores agregados | Silver → tablas Delta analíticas |
# MAGIC | Exportación | CSV desde el volumen | Entrega agregados a Tableau | Gold → CSV |
# MAGIC | Consumo | Tableau | Dashboard interactivo | CSV → visualizaciones |
# MAGIC
# MAGIC **Por qué Lakehouse, Batch y Medallion.** El corte anual es un conjunto cerrado, así que un lote reproducible basta (*Batch*). Delta Lake aporta transacciones y esquema sobre el almacenamiento de archivos (*Lakehouse*). Separar Bronze, Silver y Gold permite reprocesar sin volver a descargar y rastrear cada cifra hasta su origen (*Medallion*). *Streaming* sería útil solo para seguir los reportes casi en tiempo real.
# MAGIC
# MAGIC **Objetos que crea el notebook** (nombres estables; cada ejecución sobrescribe solo estas tablas del proyecto):
# MAGIC `catálogo.bronze.street_condition`, `sidewalk_condition`, `dcp_borough_reference` · `catálogo.silver.street_clean`, `sidewalk_clean`, `complaints_integrated`, `rejected_records` · `catálogo.gold.monthly_complaints`, `borough_complaints`, `damage_categories`, `zipcode_complaints`, `dashboard_dataset`, `quality_summary`, `field_profile` · volumen `catálogo.bronze.equipo08_nyc311` (originales en `raw/` y CSV en `exports/`).
# MAGIC
# MAGIC **Antes de ejecutar.** Use un catálogo propio. Por defecto el notebook crea `bigdata_equipo08` si su cuenta lo permite; si no, indique en los widgets un catálogo donde pueda crear esquemas. Los esquemas pueden coincidir. Si la API está restringida en el clúster, cargue la carpeta con su manifiesto al volumen (`raw/<instantánea>/`).

# COMMAND ----------

import os
import re
import json
import csv
import uuid
from pathlib import Path
from datetime import datetime, timezone
from pyspark.sql import SparkSession, Window, functions as F, types as T

# Bandera: en Databricks LOCAL es falso; el modo local solo sirve para las pruebas automáticas.
LOCAL = os.environ.get("EQUIPO08_LOCAL") == "1"
# Identificador único de esta ejecución (fecha UTC + sufijo aleatorio); se guarda en cada tabla.
run_id = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ") + "_" + uuid.uuid4().hex[:8]
if LOCAL:
    project = Path(os.environ["EQUIPO08_PROJECT"]).resolve()
    run_path = Path(os.environ["EQUIPO08_RUN"]).resolve() / run_id
    run_path.mkdir(parents=True)
    spark = (SparkSession.builder.appName("Equipo08_NYC311").master("local[2]")
             .config("spark.ui.enabled","false").config("spark.sql.shuffle.partitions","4")
             .config("spark.sql.warehouse.dir", str(run_path / "warehouse")).getOrCreate())
    raw_dir = project / "data/raw/nyc311_2025"
    export_dir = run_path / "exports"
else:
    # Widgets: parámetros editables desde la interfaz (catálogo y esquemas), con los valores por defecto del equipo.
    for name, default in [("catalogo","bigdata_equipo08"),("bronze","bronze"),("silver","silver"),
                          ("gold","gold"),("instantanea","nyc311_2025")]:
        dbutils.widgets.text(name,default)
    config = {key:dbutils.widgets.get(key) for key in ("catalogo","bronze","silver","gold","instantanea")}
    # Valida que los nombres sean identificadores SQL seguros antes de usarlos en sentencias.
    assert all(re.fullmatch(r"[A-Za-z_][A-Za-z0-9_]*",v) for v in config.values())
    catalog = config["catalogo"]
    # Protección: nunca se escribe en catálogos del sistema ni compartidos.
    assert catalog not in ("system", "samples", "hive_metastore", "main"), "Use un catálogo propio del equipo"
    try:
        spark.sql(f"CREATE CATALOG IF NOT EXISTS {catalog}")
    except Exception as exc:  # sin permiso para crear catálogos: se usará uno existente
        print("No se creó el catálogo (se usará el existente):", type(exc).__name__)
    spark.sql("SHOW CATALOGS").show(truncate=False)
    # Un esquema por capa del Lakehouse (Medallion) dentro del catálogo del equipo.
    for layer in ("bronze","silver","gold"):
        spark.sql(f"CREATE SCHEMA IF NOT EXISTS {catalog}.{config[layer]}")
    # El volumen de Unity Catalog guarda los archivos crudos (JSON Lines) y los CSV exportados.
    volume_name = "equipo08_nyc311"
    spark.sql(f"CREATE VOLUME IF NOT EXISTS {catalog}.{config['bronze']}.{volume_name}")
    volume = Path("/Volumes") / catalog / config["bronze"] / volume_name
    raw_dir = volume / "raw" / config["instantanea"]
    export_dir = volume / "exports" / run_id
# Las fechas se interpretan en la hora civil de Nueva York, que es la del dataset.
spark.conf.set("spark.sql.session.timeZone","America/New_York")
export_dir.mkdir(parents=True,exist_ok=False)
# Registro de comprobaciones: check() compara lo obtenido con lo esperado y detiene la ejecución si difiere.
checks = []
def check(label, actual, expected):
    checks.append(dict(test=label,actual=actual,expected=expected,passed=actual==expected))
    assert actual == expected, (label,actual,expected)

def store(layer, name, frame):
    """Publica un DataFrame como tabla de su capa (Bronze/Silver/Gold) y lo registra como vista temporal."""
    if LOCAL:
        folder = str(run_path / layer / name)
        frame.write.mode("errorifexists").parquet(folder)
        loaded = spark.read.parquet(folder)
    else:
        # Nombre estable: repetir la ejecución reemplaza SOLO estas tablas del proyecto (idempotente).
        qualified = f"{catalog}.{config[layer]}.{name}"
        (frame.write.format("delta").mode("overwrite").option("overwriteSchema", "true").saveAsTable(qualified))
        loaded = spark.table(qualified)
        print(qualified)
    loaded.createOrReplaceTempView(f"e08_{layer}_{name}")
    return loaded

def show(frame, n=20, title=None):
    """Muestra un DataFrame: display() en Databricks y show() en la comprobación local."""
    if title:
        print(title)
    if LOCAL:
        frame.show(n, truncate=False)
    else:
        display(frame.limit(n))

# COMMAND ----------

# MAGIC %md
# MAGIC ## 02 · Extracción verificable
# MAGIC El portal llama actualmente a las columnas «Problem» y «Problem Detail». Sus nombres de API permanecen complaint_type y descriptor. Seleccionamos once campos y excluimos direcciones. La API devuelve originales proyectados en dos series ordenadas por unique_key. El manifiesto conserva filtro, conteos antes y después, fechas observadas, páginas y SHA-256. Un cambio interno en el origen que preserve el conteo todavía es posible. Para una comparación exacta reutilice los archivos de la misma instantánea.

# COMMAND ----------

"""Extracción pública NYC 311. Una instantánea nueva por directorio de ejecución."""
import argparse
import hashlib
import json
import time
from datetime import datetime, timezone
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode
from urllib.request import Request, urlopen

# Identificador del dataset 311 en NYC Open Data y endpoint de la API Socrata.
DATASET = "erm2-nwe9"
ENDPOINT = f"https://data.cityofnewyork.us/resource/{DATASET}.json"
# Solo se piden las columnas necesarias para el análisis (proyección en origen).
FIELDS = "unique_key,created_date,closed_date,complaint_type,descriptor,borough,incident_zip,status,latitude,longitude,agency".split(",")
# Dos subconjuntos del mismo origen: Street Condition (pavimento) y Sidewalk Condition (banquetas).
TYPES = {"street": "Street Condition", "sidewalk": "Sidewalk Condition"}


# fetch: una consulta a la API con hasta 5 intentos y espera exponencial; solo reintenta errores temporales.
def fetch(params):
    url = ENDPOINT + "?" + urlencode(params)
    for attempt in range(5):
        try:
            req = Request(url, headers={"User-Agent": "BigData-Equipo08/1.0"})
            with urlopen(req, timeout=100) as response:
                result = json.load(response)
            if not isinstance(result, list):
                raise ValueError(f"Respuesta inesperada en {url}")
            return result
        except (OSError, TimeoutError, URLError) as exc:
            if isinstance(exc, HTTPError) and exc.code not in (408, 429, 500, 502, 503, 504):
                raise
            if attempt == 4:
                raise
            print(f"Reintento {attempt+1}: {exc}", flush=True)
            time.sleep(2 ** (attempt+1))


# digest: huella SHA-256 de cada archivo para detectar alteraciones al reutilizar la descarga.
def digest(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest() if hasattr(hashlib, "file_digest") else hashlib.sha256(stream.read()).hexdigest()


# extract: descarga por páginas, valida cada fila y escribe un manifiesto con conteos esperados y descargados.
def extract(directory, page_size=12000):
    if not 1 <= page_size <= 50000:
        raise ValueError("page_size debe estar entre 1 y 50000")
    root = Path(directory)
    root.mkdir(parents=True, exist_ok=True)
    manifest = root / "manifest.json"
    # Si ya existe una descarga completa, se reutiliza tras verificar que sus archivos no cambiaron.
    if manifest.is_file():
        previous = json.loads(manifest.read_text())
        if previous["status"] == "complete":
            for subset in previous["subsets"]:
                for page in subset["files"]:
                    assert digest(root / page["name"]) == page["sha256"], page["name"]
            return previous
    if any(root.iterdir()):
        raise ValueError(f"Directorio ocupado o incompleto. Conserve la evidencia y use otro: {root}")
    record = dict(dataset=DATASET, url=ENDPOINT, fields=FIELDS,
                  extracted_at=datetime.now(timezone.utc).isoformat(), status="running", subsets=[])
    try:
        for source, kind in TYPES.items():
            # Filtro en origen: solo solicitudes creadas en 2025 y del tipo de cada subconjunto.
            where = f"created_date >= '2025-01-01T00:00:00' AND created_date < '2026-01-01T00:00:00' AND complaint_type='{kind}'"
            def expected():
                return int(fetch({"$where": where, "$select": "count(*) as total"})[0]["total"])
            # Conteo esperado según la API; después se compara con lo descargado.
            count = expected()
            assert count > 0, kind
            subset = dict(source=source, complaint_type=kind, where=where, expected=count, downloaded=0,
                          files=[], date_min=None, date_max=None, format="JSON Lines, UTF-8")
            record["subsets"].append(subset)
            seen = set()
            # Paginación: lotes ordenados por unique_key para que el recorrido sea estable y sin repetidos.
            for offset in range(0, count, page_size):
                rows = fetch({"$select": ",".join(FIELDS), "$where": where, "$limit": page_size,
                              "$offset": offset, "$order": "unique_key ASC"})
                assert len(rows) == min(page_size,count-offset), (kind,offset,len(rows))
                for row in rows:
                    key, date = row.get("unique_key"), row.get("created_date", "")
                    assert key and key not in seen and date.startswith("2025-") and row["complaint_type"] == kind
                    seen.add(key)
                    subset["date_min"] = min(subset["date_min"] or date, date)
                    subset["date_max"] = max(subset["date_max"] or date, date)
                path = root / f"{source}_{offset:08d}.jsonl"
                with path.open("x", encoding="utf-8") as stream:
                    for row in rows:
                        stream.write(json.dumps(row, ensure_ascii=False, separators=(",", ":"))+"\n")
                subset["files"].append(dict(name=path.name, bytes=path.stat().st_size, sha256=digest(path), rows=len(rows)))
                subset["downloaded"] += len(rows)
                print(f"{source} {subset['downloaded']}/{count}",flush=True)
                time.sleep(.2)
            subset["expected_after"] = expected()
            # Si el origen cambió durante la descarga, la ejecución falla en lugar de integrar datos inconsistentes.
            assert count == subset["expected_after"] == subset["downloaded"], "El origen cambió durante la extracción"
        record["status"] = "complete"
    except BaseException as exc:
        record.update(status="incomplete", error=repr(exc))
        raise
    finally:
        manifest.write_text(json.dumps(record, ensure_ascii=False, indent=2),encoding="utf-8")
    return record

# COMMAND ----------

# Ejecuta la ingesta y muestra por subconjunto: esperado, descargado y rango de fechas.
manifest = extract(raw_dir)
print([(s["source"],s["expected"],s["downloaded"],s["date_min"],s["date_max"]) for s in manifest["subsets"]])

# COMMAND ----------

# MAGIC %md
# MAGIC ## 03 · Bronze y procedencia
# MAGIC Leemos todos los campos originales como texto para conservar representaciones y ZIP. La lectura por página adjunta el archivo de origen sin depender de funciones de metadatos específicas de un proveedor. Cada tabla representa una fuente lógica.

# COMMAND ----------

# Bronze conserva todo como texto, tal como llega de la API; los tipos se aplican en Silver.
schema = T.StructType([T.StructField(name,T.StringType(),True) for name in FIELDS])
bronze = {}
# Un DataFrame y una tabla Delta Bronze por subconjunto, con archivo de origen y marca de carga.
for s in manifest["subsets"]:
    pages = [str(raw_dir / page["name"]) for page in s["files"]]
    # Columnas de metadatos del lector de ficheros (Spark y Databricks).
    batch = (spark.read.schema(schema).json(pages)
             .select("*", F.col("_metadata.file_name").alias("source_file"))
             .withColumn("source_dataset", F.lit(s["source"]))
             .withColumn("ingestion_timestamp", F.lit(manifest["extracted_at"]).cast("timestamp"))
             .withColumn("run_id", F.lit(run_id)))
    bronze[s["source"]] = store("bronze",s["source"]+"_condition",batch)
    # Control: las filas leídas en Bronze deben igualar las descargadas.
    check("Bronze "+s["source"],bronze[s["source"]].count(),s["downloaded"])
# Unión por nombre de columna de los dos subconjuntos para explorarlos juntos.
raw = bronze["street"].unionByName(bronze["sidewalk"])
raw.printSchema()

# COMMAND ----------

# MAGIC %md
# MAGIC ## 04 · Exploración de los datos
# MAGIC Antes de definir reglas se observa cada subconjunto: dimensiones, tipos (todo entra como texto para no perder ceros ni formatos), claves distintas y repetidas, duplicados exactos, fechas, categorías, distritos, códigos postales y coordenadas. La primera tabla es un perfil por campo; la segunda resume las anomalías que las reglas de la sección siguiente atienden.

# COMMAND ----------

# Perfil de cada campo: filas, valores distintos, nulos, vacíos y un ejemplo.
dictionary_parts = []
for source,frame in bronze.items():
    agg = [F.count("*").alias("total")]
    for field in FIELDS:
        value = F.col(field)
        agg.extend([F.count(value).alias(field+"_present"),F.countDistinct(value).alias(field+"_distinct"),
                    F.sum((F.trim(value)=="").cast("int")).alias(field+"_empty"), F.min(value).alias(field+"_example")])
    # Un solo recorrido del DataFrame calcula todas las métricas (más eficiente que una consulta por campo).
    stats = frame.agg(*agg).first().asDict()
    for field in FIELDS:
        nulls = stats["total"]-stats[field+"_present"]
        dictionary_parts.append((source,field,stats["total"],stats[field+"_distinct"],nulls,
                                 stats[field+"_empty"] or 0,100.0*nulls/stats["total"],stats[field+"_example"]))
    # Categorías de daño más frecuentes y estadística de latitud por subconjunto.
    show(frame.groupBy("descriptor").count().orderBy(F.desc("count")), 8, f"Detalles más frecuentes · {source}")
    show(frame.selectExpr("try_cast(latitude as double) AS latitude").describe(), 5, f"Estadísticas de latitud · {source}")
dictionary = spark.createDataFrame(dictionary_parts, "source string, field string, rows long, distinct_values long, nulls long, blanks long, null_pct double, example string")
show(dictionary.orderBy("source", "field"), 30, "Perfil por campo")

# COMMAND ----------

# Resumen de anomalías por subconjunto (lectura de Bronze; no se modifica nada).
official = ["BRONX", "BROOKLYN", "MANHATTAN", "QUEENS", "STATEN ISLAND"]
summary = []
for source, frame in bronze.items():
    total = frame.count()
    s = frame.agg(
        F.countDistinct("unique_key").alias("keys"),
        F.min("created_date").alias("first"), F.max("created_date").alias("last"),
        F.sum((~F.col("created_date").startswith("2025-")).cast("int")).alias("outside"),
        F.sum(F.col("incident_zip").isNull().cast("int")).alias("zip_null"),
        F.sum((F.col("incident_zip").isNotNull() & ~F.col("incident_zip").rlike(r"^[0-9]{5}$")).cast("int")).alias("zip_bad"),
        F.sum((F.col("borough").isNull() | ~F.upper(F.trim("borough")).isin(official)).cast("int")).alias("boro_bad"),
        F.sum((F.col("latitude").isNull() | F.col("longitude").isNull()).cast("int")).alias("coords_null"),
    ).first()
    # Duplicados exactos: filas idénticas en todos los campos.
    exact_dups = total - frame.select(*FIELDS).distinct().count()
    summary.append((source, total, len(FIELDS), int(s["keys"]), total - int(s["keys"]), exact_dups, s["first"], s["last"],
                    int(s["outside"] or 0), int(s["zip_null"]), int(s["zip_bad"]), int(s["boro_bad"]), int(s["coords_null"])))
# Tabla resumen por subconjunto: claves repetidas, fechas fuera de 2025, ZIP, distritos y coordenadas.
exploration = spark.createDataFrame(summary,
    "source string, rows long, fields int, distinct_keys long, repeated_keys long, exact_duplicates long, "
    "first_created string, last_created string, outside_2025 long, zip_missing long, zip_malformed long, "
    "borough_unknown long, coordinates_missing long")
show(exploration, 5, "Resumen por subconjunto")
show(raw.groupBy("source_dataset", "borough").count().orderBy("source_dataset", F.desc("count")), 20, "Solicitudes por distrito original")

# COMMAND ----------

# MAGIC %md
# MAGIC ## 04 · Diccionario de datos
# MAGIC Descripciones tomadas de los metadatos oficiales de la tabla (API de NYC Open Data). Los nombres normalizados son los de las tablas Silver.
# MAGIC | Campo original | Nombre normalizado | Tipo original → final | Significado | Transformación | Uso analítico |
# MAGIC |---|---|---|---|---|---|
# MAGIC | `unique_key` | `complaint_id` | texto → texto | Identificador único de la solicitud | `trim`; debe ser numérico (RQ-01) | Unidad de conteo; detecta duplicados |
# MAGIC | `created_date` | `created_at`, `report_year`, `report_month`, `month_start` | texto → timestamp | Fecha de creación de la solicitud | `try_cast`; se exige 2025 (RQ-02, RQ-03) | Eje mensual |
# MAGIC | `closed_date` | `closed_at` | texto → timestamp | Fecha de cierre por la agencia | `try_cast`; cierre anterior a creación se marca (RQ-10) | Control de calidad |
# MAGIC | `complaint_type` | `complaint_type` | texto → texto | «Problem»: tema de la solicitud | Debe coincidir con la fuente (RQ-04) | Tipo: Street o Sidewalk |
# MAGIC | `descriptor` | `damage_category` | texto → texto | «Problem Detail»: detalle del problema | `trim`; vacío → «SIN CATEGORÍA» (RQ-07) | Categoría de daño |
# MAGIC | `borough` | `borough` | texto → texto | Distrito, dado por quien reporta y confirmado por geovalidación | `upper/trim`; fuera de los 5 → «SIN DISTRITO» (RQ-05) | Ranking de distritos |
# MAGIC | `incident_zip` | `zipcode` | texto → texto | Código postal del incidente (geovalidado) | Cinco dígitos o nulo; **siempre texto** (RQ-06) | Comparación por ZIP |
# MAGIC | `latitude`, `longitude` | `latitude`, `longitude`, `coordinates_valid` | texto → double | Coordenadas del incidente | `try_cast`; fuera de la envolvente de NYC → nulas (RQ-08) | Control; no se usa en las 4 vistas |
# MAGIC | `status` | `status` | texto → texto | Estado de la solicitud | `trim` | Contexto |
# MAGIC | `agency` | `agency` | texto → texto | Sigla de la agencia que responde | Sin cambios | Contexto |
# MAGIC | — | `source_dataset`, `source_file`, `ingestion_timestamp`, `run_id` | — | Procedencia de cada fila | Se agregan en Bronze | Trazabilidad |
# MAGIC
# MAGIC Se excluyen a propósito direcciones, calles y nombres, porque no hacen falta para las cuatro vistas.

# COMMAND ----------

# MAGIC %md
# MAGIC ## 05 · Reglas de limpieza (definidas antes de limpiar)
# MAGIC Una regla describe el problema, la condición, la acción y su justificación. **No se descartan filas solo por tener nulos**: una solicitud sin ZIP sigue contando en el análisis mensual y solo sale del ranking por ZIP. Dos solicitudes distintas en la misma dirección o fecha **no** son duplicados.
# MAGIC | Regla | Campo | Problema | Condición válida | Acción | Justificación | Prioridad |
# MAGIC |---|---|---|---|---|---|---|
# MAGIC | RQ-01 | `unique_key` | Clave ausente o no numérica | Entero positivo | Cuarentena | Sin clave no hay unidad de conteo | Alta |
# MAGIC | RQ-02 | `created_date` | Fecha no interpretable | Timestamp válido | Cuarentena | El mes es el eje principal | Alta |
# MAGIC | RQ-03 | `created_date` | Fuera del periodo | Año 2025 | Cuarentena | El análisis es de 2025 | Alta |
# MAGIC | RQ-04 | `complaint_type` | Tipo distinto al de la fuente | Igual al tipo del subconjunto | Cuarentena | Mantiene la separación Street/Sidewalk | Alta |
# MAGIC | RQ-05 | `borough` | Distrito ausente o ajeno a los cinco | Bronx, Brooklyn, Manhattan, Queens, Staten Island | Etiqueta «SIN DISTRITO» | No se inventa ubicación | Media |
# MAGIC | RQ-06 | `incident_zip` | ZIP ausente o mal formado | Cinco dígitos | ZIP nulo; sale solo del ranking ZIP | Se conserva la solicitud para otros cortes | Media |
# MAGIC | RQ-07 | `descriptor` | Detalle ausente | Texto no vacío | Etiqueta «SIN CATEGORÍA» | No se reemplaza por una categoría real | Media |
# MAGIC | RQ-08 | `latitude`, `longitude` | Pareja incompleta o fuera de NYC | Latitud 40,45–40,95 y longitud −74,30 a −73,65 | Coordenadas nulas; la fila se conserva | Detecta errores gruesos, no pertenencia al polígono | Baja |
# MAGIC | RQ-09 | `unique_key` | Copias exactas o claves repetidas | Una fila por clave | Se retiene un representante estable | No se deduplica por similitud entre ubicaciones | Alta |
# MAGIC | RQ-10 | `closed_date`, duración, conteo diario | Cierre anterior a creación; valores extremos | Cierre ≥ creación; límite de Tukey (Q3 + 1,5·RIC) | **Se marcan, no se eliminan** | Un extremo puede ser comportamiento real | Media |
# MAGIC | RQ-11 | `unique_key` | Misma clave en las dos fuentes | Clave exclusiva de una fuente | Cuarentena de ambas | Evita decidir al azar a qué tipo pertenece | Alta |
# MAGIC
# MAGIC Cada fila rechazada conserva su causa en `silver.rejected_records`, de modo que **aceptadas + rechazadas = originales**.

# COMMAND ----------

# Los cinco distritos oficiales de NYC: cualquier otro valor se etiqueta SIN DISTRITO.
boroughs = ["BRONX","BROOKLYN","MANHATTAN","QUEENS","STATEN ISLAND"]
# Tipos y normalización: try_cast evita errores con valores mal formados (quedan nulos).
base = (raw.withColumn("complaint_id",F.trim("unique_key"))
        .withColumn("created_at",F.expr("try_cast(created_date as timestamp)"))
        .withColumn("closed_at",F.expr("try_cast(closed_date as timestamp)"))
        .withColumn("zip_text",F.trim("incident_zip"))
        .withColumn("district",F.upper(F.trim("borough")))
        .withColumn("lat",F.expr("try_cast(latitude as double)"))
        .withColumn("lon",F.expr("try_cast(longitude as double)")))
# RQ-11: claves que aparecen en ambos subconjuntos (no deben existir).
cross_keys = (base.groupBy("complaint_id").agg(F.countDistinct("source_dataset").alias("source_count"))
              .filter("source_count > 1").select("complaint_id","source_count"))
# Un registro por clave en la derecha evita multiplicación.
base = base.join(cross_keys,"complaint_id","left")
# RQ-08: coordenadas dentro del rectángulo geográfico de NYC.
valid_coord = F.coalesce(F.col("lat").between(40.45,40.95) & F.col("lon").between(-74.30,-73.65),F.lit(False))
# RQ-06: ZIP válido = exactamente cinco dígitos.
valid_zip = F.coalesce(F.col("zip_text").rlike(r"^[0-9]{5}$"),F.lit(False))
# RQ-04: el tipo de cada fila debe corresponder al subconjunto del que viene.
expected_type = F.when(F.col("source_dataset")=="street","Street Condition").otherwise("Sidewalk Condition")
# Primera causa de rechazo por fila: RQ-01 clave, RQ-02 fecha, RQ-03 año, RQ-04 tipo, RQ-11 clave cruzada.
reason = (F.when(~F.coalesce(F.col("complaint_id").rlike(r"^[0-9]+$"),F.lit(False)),"RQ-01")
          .when(F.col("created_at").isNull(),"RQ-02").when(F.year("created_at")!=2025,"RQ-03")
          .when(~F.col("complaint_type").eqNullSafe(expected_type),"RQ-04")
          .when(F.col("source_count").isNotNull(),"RQ-11"))
# Orden estable entre conflictos; empates de contenido idéntico producen el mismo resultado analítico.
# Representación estable de la fila para desempatar duplicados de forma reproducible.
identity = F.to_json(F.struct(*FIELDS),options={"ignoreNullFields":"false"})
# RQ-09: entre filas con la misma clave se conserva una (la primera en orden estable).
w = Window.partitionBy("complaint_id").orderBy(F.col("essential_error").asc_nulls_first(),identity,"source_file")
# Columnas derivadas: distrito, categoría, coordenadas válidas, duración negativa y mes de creación.
clean = (base.withColumn("essential_error",reason).withColumn("position",F.row_number().over(w))
         .withColumn("rejection_reason",F.coalesce("essential_error",F.when(F.col("position")>1,"RQ-09")))
         .withColumn("zipcode",F.when(valid_zip,F.col("zip_text")))
         .withColumn("borough",F.when(F.col("district").isin(boroughs),F.col("district")).otherwise("SIN DISTRITO"))
         .withColumn("damage_category",F.when(F.length(F.trim("descriptor"))>0,F.trim("descriptor")).otherwise("SIN CATEGORÍA"))
         .withColumn("coordinates_valid",valid_coord)
         .withColumn("latitude",F.when(F.col("coordinates_valid"),F.col("lat")))
         .withColumn("longitude",F.when(F.col("coordinates_valid"),F.col("lon")))
         .withColumn("negative_duration",F.coalesce(F.col("closed_at")<F.col("created_at"),F.lit(False)))
         .withColumn("report_year",F.year("created_at")).withColumn("report_month",F.month("created_at"))
         .withColumn("month_start",F.to_date(F.date_trunc("month","created_at"))))
if LOCAL:
    clean = clean.cache()
# Cuarentena: las filas rechazadas se guardan con su causa; no se borran.
rejections = store("silver","rejected_records",clean.filter("rejection_reason IS NOT NULL"))

# COMMAND ----------

# MAGIC %md
# MAGIC ## 06 · Silver e integración
# MAGIC Publicamos tablas por fuente y después las apilamos con `unionByName`. **Se usa una unión vertical y no un JOIN** porque los dos subconjuntos tienen la misma granularidad (una fila por solicitud) y las mismas columnas; no existe una llave que los relacione y forzarla duplicaría o perdería registros. La dimensión independiente [Borough Boundaries de NYC Planning](https://data.cityofnewyork.us/d/gthc-hcne) aporta los cinco pares nombre/código de distrito (su instantánea y SHA-256 se verifican en la celda). Ese sí es un `LEFT JOIN` de muchos a uno, que permite auditar correspondencias sin perder distritos desconocidos. La conciliación exige claves únicas globales y que aceptadas más rechazadas igualen Bronze.

# COMMAND ----------

# Columnas finales de Silver.
columns = "complaint_id created_at closed_at report_year report_month month_start complaint_type damage_category borough zipcode status latitude longitude agency source_dataset ingestion_timestamp source_file coordinates_valid negative_duration".split()
# Silver acepta solo las filas sin motivo de rechazo, en una tabla por subconjunto.
accepted = clean.filter("rejection_reason IS NULL").select(*columns)
street = store("silver","street_clean",accepted.filter("source_dataset='street'"))
sidewalk = store("silver","sidewalk_clean",accepted.filter("source_dataset='sidewalk'"))
check("Esquema de unión", street.dtypes,sidewalk.dtypes)
# Dimensión de DCP de cinco filas. Copia literal de la extracción oficial para ejecución offline.
import io, hashlib
# Dimensión de referencia de distritos (DCP): 5 filas, copia literal con su huella SHA-256.
dimension_bytes = b'"borocode","boroname"\n"1","Manhattan"\n"2","Bronx"\n"3","Brooklyn"\n"4","Queens"\n"5","Staten Island"\n'
check("SHA-256 dimensión DCP",hashlib.sha256(dimension_bytes).hexdigest(),'be8415760c605c6f1dbda7aa419525579321f018c3d5d9012cd03e22e1f1808e')
dimension_records = list(csv.DictReader(io.StringIO(dimension_bytes.decode("utf-8"))))
dcp = spark.createDataFrame([(r["borocode"],r["boroname"]) for r in dimension_records],
                            "borocode string, boroname string")
dcp = store("bronze","dcp_borough_reference",dcp)
dim = dcp.select(F.upper(F.trim("boroname")).alias("borough"),"borocode")
check("Dimensión oficial tamaño",dim.count(),5)
check("Dimensión oficial nombres únicos",dim.select("borough").distinct().count(),5)
check("Dimensión oficial códigos únicos",dim.select("borocode").distinct().count(),5)
# Integración: apilar por nombre de columna (misma granularidad) y completar con el código oficial del distrito (LEFT JOIN muchos a uno).
union = street.unionByName(sidewalk)
integrated = store("silver","complaints_integrated",union.join(F.broadcast(dim),"borough","left"))
# El JOIN no debe multiplicar ni perder filas.
check("Cardinalidad LEFT JOIN DCP",integrated.count(),union.count())
check("Cobertura distritos identificados DCP",integrated.filter("borough<>'SIN DISTRITO' AND borocode IS NULL").count(),0)
print("Sin correspondencia DCP:",integrated.filter("borocode IS NULL").count())
n = integrated.count()
raw_n = sum(s["downloaded"] for s in manifest["subsets"])
check("Claves únicas",integrated.select("complaint_id").distinct().count(),n)
# Conciliación: filas integradas + rechazadas = filas descargadas.
check("Conciliación de registros",n+rejections.count(),raw_n)
check("Periodo 2025",integrated.filter("report_year != 2025 OR report_year IS NULL").count(),0)
check("ZIP válido o nulo",integrated.filter("zipcode IS NOT NULL AND NOT zipcode RLIKE '^[0-9]{5}$'").count(),0)
# Métricas de calidad por regla: problemas antes y después de aplicarla.
quality_metrics = []
def metric(rule, problem, before, after, action):
    quality_metrics.append((rule,problem,int(before),int(after),action))
for rule,description in [("RQ-01","Clave inválida"),("RQ-02","Fecha inválida"),("RQ-03","Fuera del periodo"),
                         ("RQ-04","Tipo inesperado"),("RQ-11","Registros con clave cruzada")]:
    metric(rule,description,rejections.filter(F.col("essential_error")==rule).count(),0,"Cuarentena por primera causa")
for rule,label,expr,action in [("RQ-05","Distrito sin identificar","borough='SIN DISTRITO'","Etiqueta visible"),
                              ("RQ-06","ZIP inválido o ausente","zipcode IS NULL","Exclusión solo del ranking ZIP"),
                              ("RQ-07","Detalle sin identificar","damage_category='SIN CATEGORÍA'","Etiqueta visible"),
                              ("RQ-08","Pareja de coordenadas inválida","NOT coordinates_valid","Coordenadas nulas"),
                              ("RQ-10","Cierre anterior a creación","negative_duration","Indicador de revisión")]:
    metric(rule,label,clean.filter(expr).count(),integrated.filter(expr).count(),action)
metric("RQ-09","Copias exactas excedentes",raw_n-raw.select(*FIELDS).distinct().count(),0,"Una fila por clave")
metric("RQ-09","Claves con varias filas",raw.groupBy("unique_key").count().filter("count>1").count(),0,"Representante estable o cuarentena")
quality = spark.createDataFrame(quality_metrics,"rule string, issue string, before long, after long, action string")
if LOCAL:
    clean.unpersist()

# COMMAND ----------

# MAGIC %md
# MAGIC ## 06 · Valores atípicos: límites y tratamiento
# MAGIC Un valor poco frecuente no es necesariamente un error. Para las variables que se analizan se calculan cuartiles y la **valla de Tukey** (Q3 + 1,5 veces el rango intercuartílico). Se aplican a dos variables: las horas hasta el cierre de cada solicitud y el número de solicitudes por día. Los valores sobre la valla **se marcan y se cuentan, pero no se eliminan**: un día con muchas solicitudes es demanda real registrada y no un error de captura; explicar su causa requeriría información adicional. Los errores de calidad evidentes (fechas fuera de 2025, cierres anteriores a la creación, coordenadas fuera de NYC) sí tienen reglas propias.

# COMMAND ----------

def tukey(frame, column):
    """Cuartiles aproximados, P95, P99 y valla de Tukey (Q3 + 1.5 * RIC)."""
    quantiles = frame.approxQuantile(column, [0.25, 0.5, 0.75, 0.95, 0.99], 0.001)
    if len(quantiles) < 5:  # subconjunto sin observaciones: no hay límites que calcular
        return (None,) * 6
    q1, q2, q3, p95, p99 = quantiles
    return q1, q2, q3, p95, p99, q3 + 1.5 * (q3 - q1)

# Valores atípicos: límites de Tukey para horas hasta el cierre y solicitudes por día; solo se marcan, no se eliminan.
kinds_list = ("Street Condition", "Sidewalk Condition")
# Variable 1: horas entre creación y cierre (solo casos cerrados y sin duración negativa).
hours = (integrated.filter("closed_at IS NOT NULL AND NOT negative_duration")
         .select("complaint_type", ((F.col("closed_at").cast("double") - F.col("created_at").cast("double")) / 3600.0).alias("value")))
# Variable 2: solicitudes por día y tipo.
daily = integrated.groupBy("complaint_type", F.to_date("created_at").alias("day")).agg(F.count("*").alias("value"))
outlier_rows = []
# Para cada variable y tipo: cuartiles, valla de Tukey y cuántos valores la superan.
for variable, source_frame in (("horas hasta el cierre", hours), ("solicitudes por día", daily)):
    for kind in kinds_list:
        sub = source_frame.filter(F.col("complaint_type") == kind)
        q1, q2, q3, p95, p99, fence = tukey(sub, "value")
        flagged = sub.filter(F.col("value") > fence).count() if fence is not None else 0
        outlier_rows.append((kind, variable, *[None if v is None else float(v) for v in (q1, q2, q3, p95, p99, fence)],
                             flagged, sub.count()))
outliers = spark.createDataFrame(outlier_rows,
    "complaint_type string, variable string, q1 double, mediana double, q3 double, p95 double, p99 double, "
    "valla_tukey double, marcados long, observaciones long")
show(outliers, 10, "Límites de valores atípicos (se marcan, no se eliminan)")
show(daily.orderBy(F.desc("value")), 6, "Días con más solicitudes")
# Los resultados se agregan a la tabla de calidad (RQ-10) sin eliminar ninguna fila.
for r in outliers.collect():
    metric("RQ-10", f"{r['variable']} sobre la valla de Tukey · {r['complaint_type']}", r["marcados"], r["marcados"], "Marca informativa; no se elimina")
quality = spark.createDataFrame(quality_metrics, "rule string, issue string, before long, after long, action string")
show(quality.orderBy("rule", "issue"), 30, "Reglas de calidad: antes y después")

# COMMAND ----------

# MAGIC %md
# MAGIC ## 07 · PySpark y Spark SQL para análisis mensual
# MAGIC La tabla mensual incorpora el producto cartesiano de los 12 meses y los dos tipos (24 combinaciones), incluso si alguna queda en cero. Las ventanas comparan cada mes con su precedente en la misma serie. Diferencias porcentuales con base cero o sin antecedente quedan nulas. Una consulta SQL independiente comprueba el recuento de PySpark por mes y tipo.

# COMMAND ----------

# PySpark: conteo de solicitudes por mes y tipo.
monthly_group = integrated.groupBy("month_start","complaint_type").agg(F.count("*").alias("complaint_count"))
# Los 12 meses y los 2 tipos se generan aparte para que un mes sin datos aparezca con 0.
months = spark.sql("SELECT explode(sequence(DATE '2025-01-01',DATE '2025-12-01',INTERVAL 1 MONTH)) AS month_start")
kinds = spark.sql("SELECT * FROM VALUES ('Street Condition'),('Sidewalk Condition') AS t(complaint_type)")
# Ventana por tipo ordenada por mes: sirve para calcular el cambio contra el mes anterior.
month_w = Window.partitionBy("complaint_type").orderBy("month_start")
# Tabla mensual completa con cambio absoluto y porcentual (lag).
monthly = (months.crossJoin(kinds).join(monthly_group,["month_start","complaint_type"],"left").fillna(0,["complaint_count"])
           .withColumn("report_year",F.year("month_start")).withColumn("report_month",F.month("month_start"))
           .withColumn("previous",F.lag("complaint_count").over(month_w))
           .withColumn("change",F.col("complaint_count")-F.col("previous"))
           .withColumn("change_pct",F.when(F.col("previous")>0,100*F.col("change")/F.col("previous"))))
# Spark SQL: la misma agregación escrita en SQL.
sql_months = spark.sql("""SELECT month_start, complaint_type, COUNT(*) AS complaint_count
                          FROM e08_silver_complaints_integrated GROUP BY month_start, complaint_type""")
# Control: ambos caminos deben dar exactamente el mismo resultado.
check("SQL y PySpark por mes",monthly_group.exceptAll(sql_months).count()+sql_months.exceptAll(monthly_group).count(),0)
monthly.groupBy("complaint_type").agg(F.min("complaint_count"),F.max("complaint_count"),F.avg("complaint_count")).show()

# COMMAND ----------

# MAGIC %md
# MAGIC ## 08 · Gold e indicadores por distrito, daño y ZIP
# MAGIC Los porcentajes de cada ranking se calculan dentro de su tipo. El ranking de ZIP excluye faltantes y usa como base las solicitudes con ZIP válido. Las categorías oficiales mantienen su texto. La fuente para Tableau agrega una medida aditiva en una fila por combinación mes–distrito–ZIP–tipo–categoría; al cambiar filtros Tableau debe recalcular sus propios porcentajes.

# COMMAND ----------

# ranked: conteo por tipo y dimensión, porcentaje dentro del tipo (SUM OVER) y posición (DENSE_RANK).
def ranked(dim,where="TRUE"):
    return spark.sql(f"""WITH counts AS (
        SELECT complaint_type, {dim}, COUNT(*) AS complaint_count FROM e08_silver_complaints_integrated
        WHERE {where} GROUP BY complaint_type,{dim})
        SELECT *, 100.0*complaint_count / SUM(complaint_count) OVER(PARTITION BY complaint_type) AS share_pct,
        DENSE_RANK() OVER(PARTITION BY complaint_type ORDER BY complaint_count DESC) AS ranking
        FROM counts""")
# Tabla Gold para Tableau: una fila por combinación de mes, distrito, ZIP, tipo y categoría.
dashboard = (integrated.groupBy("month_start","borough","zipcode","complaint_type","damage_category")
             .agg(F.count("*").alias("complaint_count")))
# Las siete tablas Gold: cuatro distribuciones, conjunto del dashboard, calidad y perfil de campos.
gold = {"monthly_complaints":monthly,"borough_complaints":ranked("borough"),
        "damage_categories":ranked("damage_category"),"zipcode_complaints":ranked("zipcode","zipcode IS NOT NULL"),
        "dashboard_dataset":dashboard,"quality_summary":quality,"field_profile":dictionary}
# Cada tabla se guarda como Delta en el esquema gold.
for name,frame in list(gold.items()):
    gold[name] = store("gold",name,frame)
# El ranking por ZIP solo incluye solicitudes con ZIP válido, por eso su total es menor.
zip_n = integrated.filter("zipcode IS NOT NULL").count()
# Control: cada tabla Gold suma el total integrado (la de ZIP, el total con ZIP válido).
for name in ["monthly_complaints","borough_complaints","damage_categories","zipcode_complaints","dashboard_dataset"]:
    total = gold[name].agg(F.sum("complaint_count")).first()[0]
    check("Gold "+name,total,zip_n if name=="zipcode_complaints" else n)
check("Meses y tipos",gold["monthly_complaints"].count(),24)
# Control: los porcentajes de cada tipo suman 100.
for name in ["borough_complaints","damage_categories","zipcode_complaints"]:
    bad = gold[name].groupBy("complaint_type").agg(F.sum("share_pct").alias("pct")).filter("ABS(pct-100)>0.00001")
    check("Porcentajes "+name,bad.count(),0)
# Consulta SQL de resumen: solicitudes, ZIP distintos y distritos por tipo.
spark.sql("""SELECT complaint_type, COUNT(*) AS solicitudes, COUNT(DISTINCT zipcode) AS codigos,
    COUNT(DISTINCT CASE WHEN borough <> 'SIN DISTRITO' THEN borough END) AS distritos
    FROM e08_silver_complaints_integrated GROUP BY complaint_type ORDER BY solicitudes DESC""").show()
for name, order in (("monthly_complaints", ["month_start", "complaint_type"]), ("borough_complaints", ["complaint_type", "ranking"]),
                    ("damage_categories", ["complaint_type", "ranking"])):
    show(gold[name].orderBy(*order), 40, f"Gold · {name}")
show(gold["zipcode_complaints"].orderBy(F.desc("complaint_count")), 15, "Gold · zipcode_complaints (mayores)")

# COMMAND ----------

# MAGIC %md
# MAGIC ## 09 · Preparación para Tableau
# MAGIC Tableau no procesa los datos: solo los muestra. Por eso la fuente de las cuatro vistas es `dashboard_dataset`, un agregado aditivo con una fila por combinación **mes–distrito–ZIP–tipo–categoría** y una medida (`complaint_count`). Con una sola tabla, los filtros de mes, distrito, tipo y categoría se aplican a todas las hojas sin uniones que dupliquen solicitudes. Las otras cuatro tablas Gold sirven como control independiente: sus totales deben coincidir con el de este conjunto.
# MAGIC
# MAGIC | Vista | Tabla Gold de control | Campos |
# MAGIC |---|---|---|
# MAGIC | 1 · Evolución mensual | `monthly_complaints` | `month_start`, `complaint_type`, `complaint_count` |
# MAGIC | 2 · Top de distritos | `borough_complaints` | `borough`, `complaint_type`, `complaint_count`, `share_pct`, `ranking` |
# MAGIC | 3 · Categorías de daño | `damage_categories` | `damage_category`, `complaint_type`, `complaint_count`, `share_pct` |
# MAGIC | 4 · Comparación por ZIP | `zipcode_complaints` | `zipcode` (texto), `complaint_type`, `complaint_count`, `share_pct` |

# COMMAND ----------

# MAGIC %md
# MAGIC ## 09 · Exportación y verificación
# MAGIC Se exportan únicamente agregados. Spark escribe directorios con archivos part; la consola del controlador copia la única parte de cada agregado pequeño a su nombre estable. Se relee cada CSV con el esquema de Gold y se verifican encabezados, número de filas y suma de solicitudes. El archivo de validación se crea al acabar todos los controles.

# COMMAND ----------

# Exportación a CSV: un archivo por tabla Gold, con encabezado y UTF-8, en el volumen.
import shutil
for name, frame in gold.items():
    tmp = export_dir / ("partes_"+name)
    frame.orderBy(*frame.columns[:2]).coalesce(1).write.option("header",True).option("encoding","UTF-8").csv(str(tmp))
    # Spark escribe una carpeta con partes; se toma la única parte y se renombra.
    part, = tmp.glob("part-*.csv")
    target = export_dir / (name+".csv")
    shutil.copyfile(part,target)
    with target.open(encoding="utf-8") as stream:
        check("Encabezados "+name,next(csv.reader(stream)),frame.columns)
    # Verificación: se vuelve a leer el CSV y se comparan encabezados, filas y totales.
    restored = spark.read.schema(frame.schema).option("header",True).csv(str(target))
    check("Filas CSV "+name,restored.count(),frame.count())
    if "complaint_count" in frame.columns:
        check("Total CSV "+name,restored.agg(F.sum("complaint_count")).first()[0],
              zip_n if name=="zipcode_complaints" else n)
    shutil.rmtree(tmp)
# Constancia de validación (validation.json) con todas las comprobaciones.
receipt = {"engine":"Spark local / Parquet" if LOCAL else "Databricks / Delta", "spark":spark.version,
           "run_id":run_id,"rows":n,"raw":raw_n,"rejected":raw_n-n,"verified_at":datetime.now(timezone.utc).isoformat(),
           "checks":checks,"export_dir":str(export_dir)}
(export_dir/"validation.json").write_text(json.dumps(receipt,ensure_ascii=False,indent=2,default=str),encoding="utf-8")
print(f"{len(checks)} comprobaciones aprobadas. CSV disponibles en {export_dir}")

# COMMAND ----------

# MAGIC %md
# MAGIC ## 10 · Interpretación, conclusiones y limitaciones
# MAGIC *Cifras de la extracción comprobada en esta ejecución; una nueva descarga puede variar si NYC 311 actualiza registros.* Se leen como **demanda registrada** (reportes), no como calidad física de la infraestructura.
# MAGIC
# MAGIC **Resultado general.** Durante 2025 se registraron **96 137** solicitudes: **70 330** de pavimento (73,2 %) y **25 807** de banquetas (26,8 %). No se rechazó ninguna: aceptadas + rechazadas = 96 137.
# MAGIC
# MAGIC **Visualización 1 · Evolución mensual.** El total mensual alcanzó su máximo en **mayo** (9 771) y su mínimo en **noviembre** (6 037); de enero a mayo subió 38,6 %. El pavimento tuvo su máximo en mayo (7 449) y su mínimo en noviembre (4 049). Las banquetas tuvieron su máximo en **septiembre** (2 588) y su mínimo en febrero (1 412); es decir, las dos series no coinciden: la de banquetas crece hacia el final del verano mientras la de pavimento ya baja. No se atribuye el patrón al clima ni a otros factores sin evidencia adicional.
# MAGIC
# MAGIC **Visualización 2 · Top de distritos.** Queens concentró más solicitudes (34 335), seguido de Brooklyn (26 967) y Manhattan (16 499). En pavimento, Queens encabeza con 25 981 (36,9 %); en banquetas, Brooklyn con 8 591 (33,3 %) y Queens es segundo con 8 354. Es un ranking de **reportes**: no corrige por población, superficie ni longitud vial. 133 solicitudes quedaron sin distrito identificable.
# MAGIC
# MAGIC **Visualización 3 · Categorías de daño.** Pavimento: Pothole 38 438 (54,7 %); Cave-in 9 647 (13,7 %); Defective Hardware 5 490 (7,8 %). Banquetas: Broken Sidewalk 9 988 (38,7 %); Sidewalk Violation 9 427 (36,5 %); Blocked - Construction 3 406 (13,2 %). El campo es el detalle oficial (`descriptor`) y mezcla daños físicos (bache, hundimiento, banqueta rota) con situaciones de otro tipo (obstrucción por obra); por eso no se fusionan categorías.
# MAGIC
# MAGIC **Visualización 4 · Comparación por código postal.** Se representan 218 ZIP válidos con 95 384 solicitudes; 753 (0,8 %) no tienen ZIP válido y salen solo de este corte. Los cinco ZIP con más solicitudes son 10314 (1 467), 11385 (1 350), 11101 (1 315), 11215 (1 308), 10312 (1 303); los diez primeros suman 12,7 % del total con ZIP. Se usan barras comparativas y no un mapa, porque el ZIP es el código informado y no se inventan coordenadas ni límites.
# MAGIC
# MAGIC **Conclusión general.** Las solicitudes de pavimento fueron 2,7 veces las de banquetas, se concentraron en Queens y Brooklyn y tuvieron su pico en mayo; las de banquetas se repartieron de forma más pareja entre Brooklyn y Queens y llegaron a su máximo en septiembre. **Conclusión técnica.** Un flujo Batch con Medallion sobre Delta permitió descargar, conciliar (0 rechazos), limpiar, integrar y agregar 96 137 solicitudes de forma reproducible, con PySpark y Spark SQL coincidiendo en cada comprobación. **Conclusión urbana.** La demanda registrada orienta dónde y cuándo revisar la atención al espacio peatonal, pero para evaluar el estado físico hacen falta inspecciones y denominadores de exposición.
# MAGIC
# MAGIC **Limitaciones.** (1) Reportes ≠ daños verificados. (2) Un mismo problema físico puede generar varios folios. (3) La propensión a reportar y el acceso al sistema varían entre barrios. (4) 19 718 solicitudes (20,5 %) no tienen una pareja de coordenadas válida, por lo que no se hace análisis espacial fino. (5) 8 solicitudes tienen un cierre anterior a su creación y se marcaron sin eliminarse. (6) Los extremos de la valla de Tukey se informan, no se descartan.
# MAGIC
# MAGIC **Reflexión individual.**
# MAGIC
# MAGIC **Ariadna.** Una de las cosas que más me dejó este proyecto fue entender la importancia de que otra persona pueda revisar cómo llegamos a un resultado. En Databricks, separar los registros originales, los datos limpios y los resúmenes nos permitió seguir el recorrido de la información hasta Tableau. Por ejemplo, si alguien tiene dudas sobre una cifra del dashboard, podemos volver a los registros y explicar cómo se calculó. Como estudiante de Ingeniería en Sistemas, esto cambió mi forma de ver la documentación: ahora la considero parte del desarrollo porque permite que otra persona entienda nuestras decisiones y pueda continuar el trabajo.
# MAGIC
# MAGIC **Diego.** En este proyecto aprendí cómo los datos pueden ayudarnos a entender un problema cotidiano como el estado de las calles y banquetas. Al analizar 96 137 reportes de Nueva York en Databricks y visualizarlos en Tableau, me llamó la atención que Queens tuvo más reportes en total, mientras que Brooklyn tuvo más reportes sobre banquetas. Eso me hizo ver que, al separar los datos por tipo de problema, aparecen diferencias que se pierden en el total. También entendí que un mismo bache puede generar varios reportes y que en algunos barrios la gente puede reportar con más frecuencia. Por eso, si continuara el proyecto, compararía las quejas con inspecciones de la ciudad para saber si las zonas con más reportes también presentan más daños.
# MAGIC
# MAGIC **Referencias.** [NYC Open Data · 311 desde 2020](https://data.cityofnewyork.us/d/erm2-nwe9) · [API y esquema (Socrata)](https://dev.socrata.com/foundry/data.cityofnewyork.us/erm2-nwe9) · [Acerca de NYC 311](https://portal.311.nyc.gov/about-nyc-311/) · [Borough Boundaries, DCP](https://data.cityofnewyork.us/d/gthc-hcne) · [Street Pavement Ratings, DOT](https://data.cityofnewyork.us/d/h933-akrx) · [Centerline, OTI](https://data.cityofnewyork.us/d/inkn-q76z) · [PySpark SQL](https://spark.apache.org/docs/latest/api/python/reference/pyspark.sql/index.html) · [Volúmenes de Unity Catalog](https://docs.databricks.com/aws/en/volumes/) · [Libros empaquetados de Tableau](https://help.tableau.com/current/pro/desktop/en-us/save_savework_packagedworkbooks.htm).
