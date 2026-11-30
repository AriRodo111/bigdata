# Manual de demostración y entrega

Orden oficial: **presentación → demostración del notebook en Databricks → demostración del dashboard en Tableau → evaluación oral**. Los tiempos por versión (5, 10, 15 y 20 min) y quién dice qué están en [presentacion/Guion_Exposicion.md](../presentacion/Guion_Exposicion.md). Este manual cubre lo que se abre, qué se ejecuta y cómo se comprueba antes de entrar.

## Lista de comprobaciones previas (hacerla el día anterior y 30 min antes)
| # | Comprobación | Cómo | Si falla |
|---|---|---|---|
| 1 | Databricks abre con la cuenta del equipo | `https://dbc-79c937c4-cfbd.cloud.databricks.com` → «Workspace» visible | Iniciar sesión; la sesión caduca |
| 2 | El notebook está importado y **ejecutado** | Abrir `Proyecto_Final_BigData`; las celdas muestran resultados | *Run all* (≈ 3–5 min; reutiliza la descarga verificada) |
| 3 | Cómputo serverless conectado | Botón «Serverless» en la barra del notebook | Reconectar y volver a ejecutar |
| 4 | Tablas y volumen existen | Catalog → `bigdata_equipo08` → `bronze` (3), `silver` (4), `gold` (7), volumen `equipo08_nyc311` | Re-ejecutar el notebook |
| 5 | Conteos esperados | 96 137 integradas; 70 330 Street; 25 807 Sidewalk; 42 comprobaciones | Revisar si NYC 311 actualizó registros (los conteos pueden cambiar) |
| 6 | Tableau abre el libro | `tableau/Dashboard_Equipo08.twbx`; total general = 96 137 con filtros en «Todos» | Plan B (abajo) |
| 7 | Filtros funcionan | Mes, distrito, tipo, categoría; selección de una barra; restablecer | Ver `tableau/Guia_Tableau.md` |
| 8 | Presentación abre sin cortes de texto | `presentacion/Presentacion_Final.pptx` en el proyector | Ajustar tamaño de fuente |
| 9 | Repositorio listo | Carpeta `Proyecto_Final_BigData_Equipo08/` publicada y enlace a mano | Los integrantes publican |

## Demostración del notebook (qué abrir y qué mostrar)
No conviene esperar una ejecución completa delante de la profesora. Dejen el notebook **ya ejecutado** y recorran sus resultados; si piden ejecutar algo, hagan *Run all* sobre la sesión viva o una celda concreta.
| Paso | Sección | Qué mostrar | Resultado esperado |
|---|---|---|---|
| 1 | 00 | Planteamiento, objetivos y tabla de fuentes con enlaces | — |
| 2 | 01 | Catálogo, esquemas, volumen; nombres de las 14 tablas | `bigdata_equipo08.bronze/silver/gold…` |
| 3 | 02 | Manifiesto: esperado = descargado, fechas 2025 | 70 330 / 25 807 |
| 4 | 04 | Resumen por subconjunto: 0 duplicados, 0 claves repetidas, ZIP y coordenadas faltantes | `zip_missing` 749 / 4 |
| 5 | 05–06 | Reglas RQ y conciliación aceptadas + rechazadas = originales | 96 137 + 0 |
| 6 | 06 | Atípicos (Tukey): se marcan, no se eliminan | tabla `valla_tukey` |
| 7 | 07 | PySpark vs SQL: diferencia 0 | check «SQL y PySpark por mes» |
| 8 | 08 | Rankings Gold y totales | suman 96 137 (ZIP: 95 384) |
| 9 | 09 | CSV exportados; Catalog Explorer → volumen → `exports/` | 7 CSV + `validation.json` |
| 10 | 10 | Interpretación de las cuatro visualizaciones | cifras = Gold |

## Demostración del dashboard
1. Abrir el dashboard (enlace en `tableau/Dashboard_publicado.md`) o el libro con todos los filtros en «Todos»: total 96 137 (70 330 + 25 807).
2. Filtrar **Distrito = Queens**: el total baja a 34 335 y el ranking de categorías se actualiza.
3. Elegir un tipo (Street) y un mes (abril): 6 659 Street en abril.
4. Mostrar la combinación sin resultados y **restablecer**.
5. Interpretar las cuatro gráficas con los números de la sección 10 del notebook.
Valores de cada caso de prueba: `tableau/Validacion_Dashboard.md`.

## Plan alternativo si falla Internet o Databricks
**No sustituye la demostración exigida**; sirve para no quedarse sin nada que mostrar.
- Notebook exportado **con resultados**: `notebooks/Proyecto_Final_BigData.ipynb` (ábralo en VS Code o Jupyter; es el que se ejecutó en Databricks el 29/11/2026).
- Evidencia: `exports/validation.json` y los CSV de `exports/`.
- Libro de Tableau con su CSV empaquetado: funciona sin conexión.
- Presentación, simulador (`estudio/Simulador_Examen.html`) y guía: locales.
Digan con claridad que es una copia de una ejecución previa, no una ejecución en vivo.

## Entrega
1. Presentación (`.pptx`) y, si lo piden, PDF.
2. Notebook ejecutado y acceso al workspace para la demostración.
3. Dashboard (`.twbx`) y el enlace al repositorio con la **carpeta exclusiva**.
4. Cada integrante llega sabiendo explicar **todo** el proyecto y con las dos respuestas orales practicadas (`estudio/`).
