# Condiciones de calles para caminar · NYC 311, 2025

**Universidad La Salle Bajío · Tópicos de Big Data · Grupo 512 · Equipo 08 · Ago–Dic 2026**
Integrantes: **Diego Gael Tierra Fría Peralta** (80858) y **Ariadna Georgina Gómez Robledo** (81656). Área: movilidad peatonal.

> **Pregunta:** ¿Cómo se distribuyeron las quejas por pavimento y banquetas durante 2025?

## Qué hace el proyecto
Descarga por API las solicitudes NYC 311 de *Street Condition* y *Sidewalk Condition* creadas en 2025, las limpia e integra en Databricks (PySpark y Spark SQL, arquitectura Lakehouse con capas Bronze, Silver y Gold en Delta Lake), calcula cuatro distribuciones (mes, distrito, categoría de daño y código postal) y las exporta a un dashboard de Tableau. El análisis es **descriptivo**: mide demanda registrada (reportes), no calidad física verificada de la infraestructura.

## Resultados verificados (ejecución en Databricks, 29/11/2026)
| Dato | Valor |
|---|---|
| Solicitudes integradas (rechazadas: 0) | **96 137** (Street 70 330 · Sidewalk 25 807) |
| Mes con más solicitudes / menos | mayo (9 771) / noviembre (6 037) |
| Distrito con más solicitudes | Queens (34 335); en banquetas, Brooklyn (8 591) |
| Categoría predominante | Pothole (38 438, pavimento); Broken Sidewalk (9 988, banquetas) |
| Sin ZIP válido / sin distrito | 753 / 133 |
| Comprobaciones del notebook | 42 aprobadas, 0 errores |
| Pruebas automatizadas | 17 aprobadas |

El detalle y su evidencia están en [docs/ESTADO_PROYECTO.md](docs/ESTADO_PROYECTO.md) y [docs/Matriz_Rubrica.md](docs/Matriz_Rubrica.md).

## Arquitectura
`API Socrata (NYC Open Data)` → `JSON Lines en un volumen de Unity Catalog` → **Bronze** (originales como texto + procedencia) → **Silver** (reglas RQ-01…RQ-11, unión por nombre, dimensión de distritos DCP) → **Gold** (4 tablas + conjunto para dashboard) → `CSV` → **Tableau**. Procesamiento por lotes. Diagramas en [architecture/](architecture/) (Mermaid y SVG).

## Fuentes
- NYC 311 Service Requests (Street Condition y Sidewalk Condition): <https://data.cityofnewyork.us/d/erm2-nwe9> (mismo origen para ambos subconjuntos).
- Complementaria: Borough Boundaries, DCP: <https://data.cityofnewyork.us/d/gthc-hcne>.
- Evaluadas y no incorporadas: Street Pavement Ratings (DOT) y Centerline (OTI); motivos en el notebook, sección 00.

## Estructura
```
notebooks/   Proyecto_Final_BigData.ipynb (ejecutado en Databricks) y Proyecto_Final_Databricks.py (misma fuente)
src/         ingestion.py (extracción verificable), verificar_distritos.py
tests/       17 pruebas: ingesta, exportaciones reales y extremo a extremo con datos sintéticos
exports/     CSV agregados y validation.json exportados desde Databricks
tableau/     Dashboard_Equipo08.twbx, guía de construcción, validación y script de filtros
presentacion/ Presentacion_Final.pptx y guion de exposición
architecture/ diagramas
estudio/     guía de 60 preguntas, guía rápida, flashcards, defensa técnica (50 preguntas), simulador
docs/        estado, manual de Databricks, matriz de rúbrica, división del trabajo, manual de demostración
data/raw/    descarga original (NO se versiona; se regenera con el notebook)
```

## Requisitos
- **Databricks** (Free Edition sirve) con Unity Catalog y salida a Internet hacia `data.cityofnewyork.us`.
- **Tableau** Desktop o Desktop Public Edition 2026.2 o posterior.
- Para las pruebas locales: Python 3.12+, Java 17+ y `pip install pyspark pyarrow` (ver `requirements.txt`).

## Cómo ejecutarlo
1. **Importar:** en Databricks, *Workspace → Import*, elija `notebooks/Proyecto_Final_BigData.ipynb` (o el `.py`). Importe en su carpeta personal.
2. **Cómputo:** serverless o un clúster con Spark SQL y Delta. La sesión `spark` ya existe.
3. **Configurar:** los widgets `catalogo`, `bronze`, `silver`, `gold` e `instantanea` traen valores por defecto (`bigdata_equipo08`, etc.). El notebook crea el catálogo si su cuenta lo permite; si no, indique uno existente.
4. **Run all.** Tarda unos 5 minutos. Los CSV quedan en `/Volumes/<catálogo>/<bronze>/equipo08_nyc311/exports/<ejecución>/`.
5. **Exportar:** Catalog Explorer → volumen → carpeta de la ejecución → ⋮ → *Download file*. Para guardar el notebook con resultados use *File → Export → IPython Notebook* con «Include outputs».
6. **Tableau:** abra el dashboard publicado (`tableau/Dashboard_publicado.md`), `tableau/Dashboard_Equipo08.twbx` o siga [tableau/Guia_Tableau.md](tableau/Guia_Tableau.md) con `exports/dashboard_dataset.csv`.

Pruebas locales (no sustituyen a Databricks):
```sh
python -m unittest discover -s tests -v
```
Instrucciones completas: [docs/Manual_Databricks.md](docs/Manual_Databricks.md).

## Limitaciones
Un reporte no es un daño verificado; un problema físico puede generar varios folios; la propensión a reportar varía entre barrios; el 20,5 % de las solicitudes carece de una pareja de coordenadas válida; los atípicos se marcan, no se eliminan. El dashboard está publicado en Tableau Public (enlace en `tableau/Dashboard_publicado.md`); el libro `.twbx` no se ha abierto en Tableau Desktop.

## Referencias
[NYC Open Data 311](https://data.cityofnewyork.us/d/erm2-nwe9) · [API Socrata](https://dev.socrata.com/foundry/data.cityofnewyork.us/erm2-nwe9) · [Acerca de NYC 311](https://portal.311.nyc.gov/about-nyc-311/) · [PySpark SQL](https://spark.apache.org/docs/latest/api/python/reference/pyspark.sql/index.html) · [Volúmenes de Unity Catalog](https://docs.databricks.com/aws/en/volumes/) · [Libros empaquetados de Tableau](https://help.tableau.com/current/pro/desktop/en-us/save_savework_packagedworkbooks.htm).

## Declaración de asistencia tecnológica
*(Texto sugerido; ajústelo a la política de la universidad y confirme que describe lo que ocurrió.)* En este proyecto se usaron herramientas de inteligencia artificial generativa como apoyo para revisar, documentar, probar y depurar el código y los materiales. Los integrantes revisaron el contenido, ejecutaron el notebook en Databricks y son responsables de lo entregado.

## Seguridad
El repositorio no contiene credenciales ni datos personales. Los datos originales (`data/raw/`) se excluyen de Git y solo se publican agregados.
