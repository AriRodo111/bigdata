# Estado del proyecto · Equipo 08 (Grupo 512)

**Última actualización:** 30/11/2026 · **Fase actual:** lista para entregar (notebook ejecutado y con comentarios, dashboard publicado, presentación revisada en PowerPoint, repositorio publicado) · **Pendiente:** pregunta 53 de la guía y ensayo de la exposición.

## Ruta y contexto
- **Proyecto (carpeta exclusiva en el repositorio):** `/Users/ariadnagomez/Desktop/BigData/Proyecto_Final_BigData_Equipo08/`
- **Repositorio académico:** `/Users/ariadnagomez/Desktop/BigData` (rama `main`). La carpeta del proyecto **no está registrada en Git**: los commits los hacen los integrantes.
- **Origen del avance previo:** `~/Documents/Codex/2026-11-27/files-mentioned-by-the-user-prompt/outputs/Proyecto_Final_Equipo08/` (copia de trabajo hecha con otra herramienta; se **copió** y no se modificó el original).
- **Equipo (confirmado en el Excel, hoja `equipos`, fila 8):** Gómez Robledo Ariadna Georgina (81656) y Tierra Fría Peralta Diego Gael (80858). Área: Movilidad peatonal. Proyecto: *Condiciones de calles para caminar*. Pregunta: ¿Cómo se distribuyeron las quejas por pavimento y banquetas durante 2025?
- **Documentos oficiales leídos (en `~/Downloads`):** `Asignación_temas_512_fuentes_2025.xlsx` (hojas `equipos` y `complejidad`), `Entregables y Rúbrica Proyecto 3er Parcial Tópicos de Big Data.pdf` (5 páginas) y `Guía de Preguntas 3er parcial Topicos Big Data.pdf` (7 páginas, ver «Guía de preguntas»).

## Diagnóstico inicial (lo que ya existía)
| Elemento | Estado encontrado |
|---|---|
| Notebook | Lógica completa y validada **solo con Spark local** (96 137 solicitudes). Nunca se ejecutó en Databricks. Documentación escueta. |
| Tableau | `.twbx` con XML válido (XSD 2026.2) y datos del Spark local. **Nunca abierto en Tableau** (no está instalado). |
| Presentación | `.pptx` de 16 diapositivas, 4 gráficas nativas, notas en todas. Cifras = Spark local. |
| Estudio | Guía de 60 preguntas, guía rápida, 60 flashcards, defensa (42 preguntas), ejercicios y glosario, simulador HTML. |
| Pruebas | 2 pruebas de ingesta. |

## Cambios hechos en esta sesión
1. Copia del proyecto al repositorio y reubicación de `data/exports/` → `exports/` (la regla `**/data/` del `.gitignore` raíz impediría versionar los CSV agregados). `data/raw/` queda fuera de Git a propósito.
2. Notebook reconstruido con `build_nb.py` (el generador no se entrega; el resultado sí): planteamiento y objetivos, tabla de fuentes con enlaces verificados, arquitectura, diccionario de datos con descripciones oficiales, tabla de reglas RQ-01…RQ-11, exploración por subconjunto, límites de atípicos (Tukey), preparación para Tableau, interpretación y conclusiones con cifras tomadas de Gold. Código: tablas con **nombre estable y `overwrite`** (idempotente) en vez de sufijo por ejecución; creación del catálogo si no existe y protección contra catálogos del sistema; auxiliar `show()`.
3. Pruebas: 17 en total (`tests/`): ingesta, **exportaciones reales** y **extremo a extremo con datos sintéticos**. Resultado: 17 aprobadas.
4. Guía de preguntas: texto original recuperado del flujo del PDF (ver abajo).

## Verificaciones con evidencia
| Verificación | Resultado | Cómo se comprobó |
|---|---|---|
| Dataset vigente | `erm2-nwe9` «311 Service Requests from 2020 to Present», 48 columnas, actualizado el 29/11/2026 | API de metadatos de NYC Open Data |
| Conteos de origen (2025) | Street Condition **70 330**; Sidewalk Condition **25 807** (primera 2025-01-01, última 2025-12-31) | API Socrata, `$select=count(*)` con el filtro del notebook |
| Concordancia con avance previo | Idéntica a la extracción local previa | Comparación con `evidence/validation/spark.json` |
| Enlaces citados | 9 URL con respuesta 200 / metadatos válidos | `curl` y API de metadatos (28/11–29/11/2026) |
| **Notebook en Databricks** | **Run all sin errores** (serverless, Spark 4.2.0, ejecución `20261129T072350Z_0ef30ab7`): 70 330 y 25 807 descargadas = esperadas; 96 137 integradas, 0 rechazadas; 42 comprobaciones; 14 tablas Delta | Ejecución real + `exports/validation.json` |
| **Repetibilidad** | 2.ª ejecución: reutilizó la descarga, mismas 42 comprobaciones, tablas 3/4/7 sin duplicar | Segunda ejecución + Catalog Explorer |
| Databricks = local | Los 6 CSV agregados coinciden fila por fila con Spark local; difiere solo el conteo aproximado de atípicos por duración | `diff` de CSV ordenados |
| Salida a Internet del cómputo | Funciona hacia `data.cityofnewyork.us` | Descarga real en la ejecución |
| Notebook nuevo en Spark local | 42 comprobaciones aprobadas | Ejecución local del `.py` (comprobación; **no** sustituye a Databricks) |
| Pruebas automatizadas | 17 de 17 aprobadas, también contra las exportaciones de Databricks | `python -m unittest discover -s tests` |
| Simulador | Carga en Chrome real, 60 reactivos | Chrome headless, `--dump-dom` |

## Guía de preguntas (hallazgo)
El PDF original **está truncado** (61 440 bytes, sin `%%EOF`) y sus fuentes incrustadas tienen anchos en cero. Los lectores comunes pierden caracteres repetidos (por ejemplo «10,000» → «10,0», «500» → «50», «511» → «51», «VII» → «VI», `[[` → `[`, `==` → `=`). Se decodificó el flujo de contenido sin deduplicar: se recuperaron **59 de 60** enunciados con su texto completo y se comparó automáticamente con la recuperación previa (coinciden las 59; las diferencias son solo saltos de línea).
- **Pregunta 2** original: 250/10,000 = 0.025; 20,000 × 0.025 = **500**.
- **Preguntas 44 (fórmula), 49 (final) y 52 (final):** usan una fuente matemática sin mapa Unicode. Su texto se conserva de la lectura alternativa; en 44 se comprobó la aritmética y la estructura de glifos (d = √((5−2)²+(7−3)²) = √25 = 5).
- **Pregunta 53:** el **enunciado y los coeficientes son irrecuperables** del archivo disponible (la respuesta oficial sí se lee: «Positiva muy fuerte; negativa fuerte; lineal prácticamente nula; negativa perfecta, respectivamente»). **No se inventaron coeficientes.** Acción manual: obtener otra copia del PDF (el prompt menciona una versión «(1)» que no está en este Mac).

## Estado de cada entregable
| Entregable | Estado | Qué falta |
|---|---|---|
| Notebook Databricks (60 %) | **Ejecutado y verificado en Databricks** (dos corridas) | Que los integrantes lo revisen y comprendan; personalizar la reflexión |
| Dashboard Tableau + repositorio (20 %) | **Publicado en Tableau Public** (cuatro vistas, indicadores, filtros, etiquetas en español; actualizado el 30/11/2026) y repositorio publicado en GitHub | El `.twbx` no se abrió en Tableau Desktop (no lo pide la rúbrica) |
| Presentación (20 %) | **Revisada en PowerPoint (16 diapositivas)**, con diagrama de arquitectura y objetivos; cifras = Databricks | Ensayo y PDF de respaldo; el dominio individual lo evalúa la profesora |
| Guía, simulador y defensa | Implementados (defensa ampliada a 50 preguntas) | Otra copia del PDF para la pregunta 53 |
| Documentación | README, manual, matriz de rúbrica, división y commits, manual de demostración | Revisión humana |

## Decisiones
- **Fuentes:** el filtro es exacto (`complaint_type = 'Street Condition'` / `'Sidewalk Condition'`). Se excluyen `Curb Condition` y `Root/Sewer/Sidewalk Condition`.
- **Integración:** `unionByName` (misma granularidad); JOIN solo con la dimensión de distritos de DCP (muchos a uno, no multiplica filas).
- **Fuente complementaria:** DCP Borough Boundaries (incluida). Street Pavement Ratings (DOT) y Centerline (OTI) evaluadas y no incorporadas (costo alto, otra unidad física).
- **Atípicos:** se marcan con la valla de Tukey y **no se eliminan**.
- **Unidad de conteo:** la solicitud (`unique_key`). Resultados = demanda registrada, no daño verificado.

## Pendientes
1. **PDF de la guía** truncado: conseguir otra copia completa (pregunta 53). No se inventaron los coeficientes.
2. **Tableau Desktop** (opcional, no lo pide la rúbrica): el `.twbx` no se abrió ahí; el dashboard verificado es el publicado en Tableau Public.
3. **Publicación en GitHub:** hecha el 30/11/2026 en `main`; cualquier cambio posterior requiere commit y push.
4. **Commits desde Databricks** guardan el notebook sin resultados; para conservar salidas, exportar con *Include outputs* (así se hizo con la copia ejecutada el 30/11/2026).
5. El workspace de Databricks usa la sesión de Ariadna; la sesión caduca y hay que iniciar sesión de nuevo antes de la demostración. La copia para exponer es `Proyecto_Final_BigData 2026-11-30 06:43:17`.

## Próxima acción
Ensayar con `docs/Manual_Demostracion.md` (iniciar sesión en Databricks y abrir la copia ejecutada), conseguir el PDF completo de la guía para la pregunta 53 y entregar presentación, enlace del repositorio, enlace del dashboard y acceso al notebook.

## Reglas de trabajo acordadas
Sin commits, pushes, cambios de historial ni publicaciones por parte de la herramienta. Lo hecho en la Mac se hace en la Mac; nada en el equipo con Windows. No usar Remote Control.
