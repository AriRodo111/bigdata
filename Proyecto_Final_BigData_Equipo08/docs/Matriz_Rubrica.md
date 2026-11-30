# Matriz de trazabilidad con la rúbrica oficial

**Fuente:** *Entregables y Rúbrica Proyecto 3er Parcial Tópicos de Big Data.pdf* (5 páginas, leído completo). **Fecha:** 29/11/2026.
**Estados:** ✅ cumplido y verificado · 🟦 implementado, pendiente de ejecutar · 🟨 parcial · ⬜ pendiente · 🟥 bloqueado · 👤 requiere evaluación humana.
Es una estimación de cobertura documental y técnica, **no una calificación**. «Verificado en Databricks» significa que se ejecutó el notebook en Databricks y se revisó su salida.
Responsables **propuestos** (ver [Division_Trabajo_y_Commits.md](Division_Trabajo_y_Commits.md)): D = Diego, A = Ariadna.

## Notebook en Databricks (60 puntos)
| ID | Criterio | Pts | Evidencia y ubicación | Prueba | Estado | Resp. | Pendiente |
|---|---|--:|---|---|---|---|---|
| N1 | Planteamiento | 3 | Notebook, sección «00 · Planteamiento» (contexto, pregunta, justificación, objetivos medibles, alcance) | Lectura del notebook; objetivos alineados con lo implementado | ✅ | D+A | — |
| N2 | Fuentes | 3 | Sección «00 · Fuentes» (tabla con enlaces, formato, periodo, zona horaria, fuentes evaluadas) | 9 URL con respuesta válida; API: 70 330 y 25 807 el 29/11/2026 | ✅ | D | — |
| N3 | Ingesta | 5 | Secciones 02–03; `src/ingestion.py`; manifiesto | Databricks: esperado = descargado (70 330 / 25 807), fechas 2025-01-01 a 2025-12-31; salida a Internet funcionó | ✅ | D | — |
| N4 | Arquitectura y almacenamiento | 6 | Sección 01; catálogo `bigdata_equipo08`, esquemas `bronze/silver/gold`, volumen `equipo08_nyc311`, 14 tablas Delta | Salida de la celda de configuración; Catalog Explorer (3 tablas Bronze y el volumen vistos) | ✅ | D | — |
| N5 | Exploración | 5 | Sección 04: perfil por campo, resumen por subconjunto (dimensiones, claves, duplicados, fechas, ZIP, distritos, coordenadas) | Salidas en el notebook ejecutado | ✅ | D | — |
| N6 | Reglas de limpieza | 3 | Sección 05 (tabla RQ-01…RQ-11) y sección «06 · Valores atípicos» (valla de Tukey) | Conteos antes/después en `quality_summary.csv` | ✅ | D | — |
| N7 | Limpieza y transformación | 5 | Sección 05 (código con funciones nativas de PySpark) | Prueba sintética extremo a extremo: RQ-01, 03, 04, 09 y 11 detectadas; Databricks: 0 rechazos y 96 137 aceptadas | ✅ | D | — |
| N8 | Integración | 6 | Sección 06: `unionByName` de los subconjuntos y `LEFT JOIN` con DCP (muchos a uno) | `check`: esquemas iguales, cardinalidad del JOIN, claves únicas, aceptadas + rechazadas = originales | ✅ | A | — |
| N9 | Procesamiento PySpark y SQL | 8 | Secciones 07–08: agrupaciones, ventanas, `DENSE_RANK`, porcentajes, meses en cero | `check` «SQL y PySpark por mes» = 0 diferencias; porcentajes por tipo suman 100 | ✅ | A | — |
| N10 | Preparación para Tableau | 5 | Secciones 08–09; 4 tablas Gold + `dashboard_dataset`; CSV en `exports/` | Totales de cada CSV = total integrado; UTF-8, encabezados y ZIP como texto (`tests/test_exports.py`) | ✅ | A | — |
| N11 | Documentación | 5 | Celdas Markdown por etapa, diccionario de datos, comentarios en código | Estructura verificada (28 celdas, 12 de código) | 👤 | D+A | Revisar claridad |
| N12 | Calidad y funcionamiento del código | 4 | Notebook ejecutado sin errores; 17 pruebas; tablas idempotentes | Databricks: 12 celdas de código ejecutadas, 0 errores (11 con salida almacenada); segunda ejecución sin duplicar tablas (3/4/7) y con las mismas 42 comprobaciones | ✅ / 👤 | D+A | — |
| N13 | Conclusiones | 2 | Sección 10 (cuatro visualizaciones, conclusión general/técnica/urbana, limitaciones) | Cifras generadas desde los CSV de Gold | ✅ | D+A | Personalizar reflexión |

## Presentación (20 puntos)
| ID | Criterio | Pts | Evidencia | Estado | Resp. | Pendiente |
|---|---|--:|---|---|---|---|
| P1 | Planteamiento | 3 | Diapositivas 1–3 | 🟦👤 | D | Ensayo |
| P2 | Arquitectura | 3 | Diapositiva 4 (ya nombra Unity Catalog y Delta) y `architecture/` | 🟦👤 | D | Ensayo |
| P3 | Metodología | 2 | Diapositivas 5–8 (ingesta con conciliación real, calidad, integración, PySpark/SQL) | 🟦👤 | D+A | Ensayo |
| P4 | Interpretación de cuatro visualizaciones | 3 | Diapositivas 9–12 (gráficas nativas; datos = exportación de Databricks) | 🟦👤 | A | Ensayo |
| P5 | Conclusiones | 2 | Diapositivas 14–15 | 🟦👤 | A | Ensayo |
| P6 | Calidad de la presentación | 2 | 16 diapositivas 16:9, notas en todas | 👤 | D+A | Ensayo y PDF de respaldo (revisión visual hecha en PowerPoint el 29/11/2026) |
| P7 | Dominio individual | 5 | Guía de 60 preguntas, defensa (50), simulador | 👤 | D y A | **Lo evalúa la profesora; no se otorga** |

## Dashboard en Tableau y repositorio (20 puntos)
| ID | Criterio | Pts | Evidencia | Estado | Resp. | Pendiente |
|---|---|--:|---|---|---|---|
| T1 | Visualización 1 · evolución mensual | 3 | Dashboard publicado en Tableau Public (`tableau/Dashboard_publicado.md`); valores = Databricks | ✅ | A | — |
| T2 | Visualización 2 · top distritos | 3 | Dashboard publicado en Tableau Public (`tableau/Dashboard_publicado.md`); valores = Databricks | ✅ | A | — |
| T3 | Visualización 3 · categorías de daño | 3 | Dashboard publicado en Tableau Public (`tableau/Dashboard_publicado.md`); valores = Databricks | ✅ | A | — |
| T4 | Visualización 4 · comparación por ZIP | 3 | Dashboard publicado en Tableau Public (`tableau/Dashboard_publicado.md`); valores = Databricks | ✅ | A | — |
| T5 | Integración del dashboard | 2 | Un dashboard publicado con las cuatro vistas e indicadores | ✅ | A | — |
| T6 | Diseño y comunicación | 2 | Paleta, títulos y etiquetas en español, leyendas (30/11/2026) | ✅👤 | A | Valoración de la profesora |
| T7 | Interactividad | 2 | Filtros de tipo, mes, distrito y categoría; clic en distrito; probados en pantalla | ✅ | A | — |
| T8 | Cumplimiento del objetivo | 2 | Indicadores y cuatro cortes responden la pregunta | ✅👤 | A+D | Valoración de la profesora |
| T9 | Repositorio y carpeta exclusiva | — | Repositorio en GitHub, carpeta `Proyecto_Final_BigData_Equipo08/` (enlace en el README del proyecto y en la entrega) | ✅ | D+A | Entregar el enlace |

**Actualización (29/11/2026):** se construyó y **publicó un dashboard en Tableau Public web** con los datos de Databricks (ver `tableau/Dashboard_publicado.md`): cuatro vistas, título con integrantes y fuente, filtro por tipo y acción por distrito, verificados en pantalla contra los totales de Databricks. Incluye tabla de indicadores, paleta de la guía y filtros por tipo, mes, distrito y categoría (verificados los de tipo y mes). Sigue 🟨 porque no se ejecutaron todos los casos T01–T10 y el libro `.twbx` no se abrió en Tableau Desktop.

**Por qué 🟨 en el libro `.twbx`:** el libro es XML válido según el esquema oficial 2026.2 y su fuente es el CSV exportado de Databricks (SHA-256 `2d05cf24…03c0`), pero **no se abrió en Tableau** (no está instalado). Las cifras esperadas de cada filtro están en `tableau/Validacion_Dashboard.md` y las reproduce `tableau/validar_filtros.py`.

## Consistencia entre entregables
Mismo proyecto, integrantes, matrículas, periodo 2025, fuentes y cifras (96 137; 70 330 / 25 807; mayo 9 771; Queens 34 335; Pothole 38 438; 753 sin ZIP; 133 sin distrito) en notebook, presentación (diapositivas 6, 9–12 y 15), Tableau y README. Las gráficas de la presentación se generan desde los mismos agregados.
