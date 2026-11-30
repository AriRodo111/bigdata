# Evidencias

| Carpeta | Qué es | Cómo se obtuvo |
|---|---|---|
| `databricks/` | **Ejecución real en Databricks** (29/11/2026): `validation_ejecucion_…json` (42 comprobaciones, `engine: Databricks / Delta`) y capturas reales de pantalla (ingesta con conteo esperado = descargado; volumen con los CSV exportados). El notebook con salidas está en `notebooks/` y los CSV en `exports/`. | Run all en el workspace; descarga desde Catalog Explorer |
| `validation/` | Comprobaciones **locales** hechas antes con Spark local (27–28/11/2026): 96 137 solicitudes, 42 comprobaciones. Son históricas y **no sustituyen** a Databricks. | Ejecución local del script |
| `tableau/` | Vacía hasta que se pruebe el libro en Tableau (ver `tableau/Instalacion_y_Pruebas_Tableau.md`). | — |

Las capturas son imágenes reales de la sesión; no se editaron.
