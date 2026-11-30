# Instalar Tableau y probar el dashboard (hoja de trabajo)

Objetivo: abrir `Dashboard_Equipo08.twbx` en Tableau real, comprobar que sus cifras coinciden con Databricks y dejar evidencia. Hasta que esto se haga, el dashboard está **parcial** en la matriz de rúbrica. Esta hoja complementa a `Guia_Tableau.md` (que explica cómo se construyó cada hoja y trae el protocolo T01–T10).

## 1. Instalar (lo haces tú: requiere tu licencia y, probablemente, tu contraseña de administrador)
Tu Mac: Apple Silicon (arm64), macOS 15.5.

| Paso | Dónde | Qué hacer | Cómo sabes que quedó |
|---|---|---|---|
| 1 | Chrome → <https://www.tableau.com/products/public/download> | Descarga **Tableau Public** (la edición de escritorio, gratuita). Elige la versión para Mac | Se baja un `.dmg` a Descargas |
| 2 | Finder | Abre el `.dmg` y haz doble clic en el instalador `.pkg` (así lo indica la guía oficial de instalación) | El instalador termina sin errores |
| 3 | Launchpad | Abre **Tableau Public** y acepta la licencia | Aparece la pantalla de inicio |

Qué sé y qué no (lo consulté el 29/11/2026):
- **Confirmado en la documentación oficial** ([FAQ](https://help.tableau.com/current/pro/desktop/en-gb/public_faq.htm), [guía de instalación](https://help.tableau.com/current/desktopdeploy/en-us/desktop_deploy_download_and_install.htm)): la edición Public es gratuita, existe para Mac, no requiere activación, puede **guardar libros localmente** y limita cada libro a 15 millones de filas (el nuestro tiene 19 949).
- **No pude verificar:** si la descarga pide crear cuenta, el precio exacto, las versiones de macOS compatibles ni el soporte de Apple Silicon (la página de descarga bloqueó mi consulta). Si el instalador no abre, revisa los requisitos en <https://www.tableau.com/en-gb/products/techspecs>.
- El libro se escribió con el esquema de la versión **2026.2**. Si tu Tableau es anterior, puede no abrirlo: en ese caso instala la versión más reciente.
- Tableau Public **no admite conexiones en vivo**: si al abrir pregunta por crear un extracto del CSV, acéptalo.

Si la descarga o el instalador te piden algo que no entiendes, no lo aceptes y dímelo.

## 2. Abrir el libro
1. En Tableau: **Archivo → Abrir** y elige `Proyecto_Final_BigData_Equipo08/tableau/Dashboard_Equipo08.twbx`.
2. Abre la pestaña del dashboard «Análisis de movilidad peatonal — NYC 2025» con los cuatro filtros en «Todos».
3. **Resultado esperado:** total general **96 137** (70 330 pavimento + 25 807 banquetas) en la tabla de indicadores y cuatro gráficas visibles.
4. Si falla al abrir, anota el mensaje exacto y la versión de Tableau; no sigas con las pruebas.

## 3. Pruebas y valores esperados
Valores calculados con `python3 tableau/validar_filtros.py exports/dashboard_dataset.csv` (datos de Databricks). Marca lo que observes.

| Caso | Filtro | Total | Pavimento | Banquetas | Distritos | Total postal | ¿Coincide? |
|---|---|--:|--:|--:|--:|--:|---|
| T01 | Todos | 96 137 | 70 330 | 25 807 | 5 | 95 384 | ☐ |
| T02 | Mes = abril 2025 | 8 983 | 6 659 | 2 324 | 5 | 8 904 | ☐ |
| T03 | Distrito = Queens | 34 335 | 25 981 | 8 354 | 1 | 33 972 | ☐ |
| T04 | Tipo = Street Condition | 70 330 | 70 330 | 0 | 5 | 69 581 | ☐ |
| T05 | Tipo = Sidewalk Condition | 25 807 | 0 | 25 807 | 5 | 25 803 | ☐ |
| T06 | Categoría = Pothole | 38 438 | 38 438 | 0 | 5 | 37 699 | ☐ |
| T06b | Abril + Queens + Street + Pothole | 1 587 | 1 587 | 0 | 1 | 1 552 | ☐ |
| T07 | Enero + Bronx + Sidewalk + «Blocked - ATM» | 0 | 0 | 0 | 0 | 0 | ☐ (hojas vacías) |
| T08 | Quitar filtros / acción | vuelve a T01 | | | | | ☐ |
| T09 | Abrir un ZIP: barras postales + sin ZIP = total filtrado (753 sin ZIP en T01) | | | | | | ☐ |
| T10 | Cerrar y abrir el `.twbx` de nuevo | cuatro hojas legibles y fuente incluida | | | | | ☐ |

Además comprueba a ojo, hoja por hoja:
- **Evolución mensual:** 12 meses en las dos series; máximo total en mayo (9 771), mínimo en noviembre (6 037).
- **Top de distritos:** orden descendente; Queens primero (34 335), «SIN DISTRITO» solo con 133.
- **Categorías:** Pothole (38 438) y Broken Sidewalk (9 988) a la cabeza.
- **ZIP:** son barras, el ZIP se ve como texto de cinco dígitos (por ejemplo 10314, no 10 314).
- Colores: Street azul y Sidewalk naranja en todas las hojas; leyendas y títulos legibles.

## 4. Si algo no coincide
| Síntoma | Causa más probable | Qué hacer |
|---|---|---|
| Total distinto de 96 137 | Hay un filtro activo o la fuente apunta a otro CSV | Quita filtros; revisa **Datos → fuente** y que use `dashboard_dataset.csv` |
| Totales duplicados | Se agregó un COUNT extra o se usó una unión | La medida debe ser `SUM(complaint_count)` (ver Guía) |
| ZIP con coma o sin ceros | Tableau lo tipó como número | Cambia el tipo del campo a **Cadena** |
| Un mes desaparece al filtrar | Es normal si el filtro lo excluye | Quita el filtro y compara con el CSV |
| No abre el `.twbx` | Versión de Tableau anterior a 2026.2 | Actualiza Tableau |

## 5. Dejar evidencia
Anota: versión de Tableau, fecha, qué casos coincidieron y capturas reales de pantalla de T01, T03 y T07 (guárdalas en `evidence/tableau/`). Después dime los resultados y actualizo `Validacion_Dashboard.md` y la matriz de rúbrica (T1–T8). **No marques como verificado nada que no hayas visto en pantalla.**
