# Dashboard publicado en Tableau Public (web)

**Enlace público:** <https://public.tableau.com/app/profile/ariadna.gomez4328/viz/AnalisisdemovilidadpeatonalNYC2025-Equipo08/Dashboard1>
**Publicado:** 29/11/2026 desde la creación web de Tableau Public, en el perfil de Ariadna Gómez. **Fuente:** `exports/dashboard_dataset.csv` (exportado de Databricks, ejecución `20261129T072350Z_0ef30ab7`), cargado como extracto.

## Qué contiene (versión final del 29/11/2026)
| Elemento | Detalle |
|---|---|
| Título | «Análisis de movilidad peatonal — NYC 2025» en tres líneas (título, integrantes y grupo, fuente y periodo con la aclaración «reportes ciudadanos, no daños verificados»). **Actualizado el 30/11/2026** |
| Etiquetas | **En español (30/11/2026):** ejes «Solicitudes», «Mes», «Distrito», «Código postal»; filtros «Tipo de solicitud», «Mes», «Distrito», «Categoría de daño»; hojas «Evolución mensual», «Top distritos», «Categorías de daño», «Comparación por código postal». Los valores de datos (Street Condition, Sidewalk Condition, nombres de categorías de NYC 311) se dejan en inglés porque son los de la fuente |
| Indicadores | Tabla con pavimento, banquetas y **total general** (96.137), que se actualiza con los filtros |
| 1 · Evolución mensual | Líneas por tipo, 12 meses |
| 2 · Top distritos | Barras apiladas por tipo, ordenadas de mayor a menor |
| 3 · Categorías de daño | Barras horizontales apiladas por tipo, ordenadas |
| 4 · Comparación por ZIP | Barras horizontales por ZIP (texto), sin el grupo NULL (753 solicitudes sin ZIP válido) |
| Colores | **Street azul, Sidewalk naranja** en todas las hojas (paleta de la guía) |
| Filtros | Tarjetas de **tipo, mes, distrito y categoría de daño**, aplicadas a todas las hojas |
| Acción | Seleccionar una barra de «Top distritos» filtra las demás vistas |

## Qué se verificó en pantalla (29/11/2026)
- Total de la vista **96.137**; con el filtro de ZIP, **95.384** (igual que Databricks).
- Valores mensuales (7.051, 7.035, 9.125, 8.983, 9.771…), distritos (Queens 8.354 banquetas y 25.981 pavimento) y ranking de ZIP (10314 primero) coinciden con Databricks.
- **Filtro de tipo:** sin «Street Condition» desaparece la serie y los rankings pasan a solo banquetas; «(Todo)» restablece.
- **Filtro de mes (vista pública):** sin enero el total pasa a **89.086** = 96.137 − 7.051; pavimento 64.856 = 70.330 − 5.474 y banquetas 24.230 = 25.807 − 1.577. Todas las hojas se actualizan.
- **Selección de barra (vista pública):** al elegir el segmento de Queens (Street), categorías y ZIP se reducen a Queens.
- Capturas reales en `evidence/tableau/`.

## Límites (sin ocultar nada)
- Este dashboard se armó aparte en la web; **no es el `.twbx`** (ese sigue sin abrirse en Tableau Desktop).
- Los colores son los de la paleta de Tableau más cercanos a la guía, no los códigos hexadecimales exactos.
- Las tarjetas de filtro quedan en una columna derecha larga (el título ya se acortó el 30/11/2026); el diseño se puede pulir. Los nombres de distrito del eje se cortan un poco (QUEENS, BROOKL…) por el ancho de la hoja.
- **No se ejecutaron todos los casos T01–T10** de `Instalacion_y_Pruebas_Tableau.md`; sí se probaron los filtros de tipo y de mes, la selección de barra y los totales. Distrito + categoría sí se probó el 29/11/2026 (Queens + Pothole = 16.241, solo Street; captura `evidence/tableau/05_queens_pothole_16241.jpg`).
- Seleccionar un segmento de barra filtra por distrito **y** por tipo.
- Está **publicado de forma pública**; para retirarlo: perfil de Tableau Public → el libro → «Eliminar».
