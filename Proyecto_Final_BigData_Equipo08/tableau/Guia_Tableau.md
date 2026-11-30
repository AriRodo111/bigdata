# Análisis de movilidad peatonal — NYC 2025

## Abrir el libro entregado

Abrir **Dashboard_Equipo08.twbx** en Tableau Desktop o Desktop Public Edition 2026.2 o posterior. El paquete trae su CSV de Gold. Abrir la pestaña «Análisis de movilidad peatonal — NYC 2025» y dejar los cuatro filtros en «Todos». Con el CSV archivado, el KPI general debe indicar **96 137**. El estado estructural y las comprobaciones numéricas figuran en `Validacion_Dashboard.md`. Las instrucciones que siguen permiten reconstruir las vistas o cambiar la conexión después de una nueva extracción.

## Reconstruir la fuente y conservar la unidad de conteo

Instalar Tableau Desktop Public Edition para Mac Apple Silicon en un equipo autorizado. El instalador de macOS requiere una cuenta administradora y aceptación personal de la licencia. Abrir Tableau → Conectar → Archivo de texto → `exports/dashboard_dataset.csv`. Guardar el libro **localmente**. [Instalación oficial](https://help.tableau.com/current/desktopdeploy/en-us/desktop_deploy_download_and_install.htm) · [Guardado local](https://help.tableau.com/current/pro/desktop/en-gb/public_faq.htm).

Usar una sola tabla. Una fila contiene las solicitudes de una combinación de mes, distrito, ZIP, tipo y categoría. Elegir fecha para `month_start`, cadena para `borough`, `zipcode`, `complaint_type` y `damage_category`, y número entero para `complaint_count`. Revisar el icono de ZIP antes de abrir una hoja. Conservar los valores faltantes. Las tablas mensuales, por distrito, por categoría y por ZIP sirven de control independiente.

## Campos calculados

En el panel Datos → Crear campo calculado, definir los siguientes campos. Los nombres entre corchetes corresponden a los encabezados del CSV. Si Tableau los presenta con espacios o mayúsculas, seleccionar el campo desde el editor.

| Campo | Fórmula de Tableau | Uso |
|---|---|---|
| Solicitudes | `SUM([complaint_count])` | Medida de cada vista y KPI total. |
| Pavimento | `SUM(IF [complaint_type] = "Street Condition" THEN [complaint_count] ELSE 0 END)` | KPI del subconjunto Street. |
| Banquetas | `SUM(IF [complaint_type] = "Sidewalk Condition" THEN [complaint_count] ELSE 0 END)` | KPI del subconjunto Sidewalk. |
| Distritos con reportes | `COUNTD(IF [borough] IN ("BRONX","BROOKLYN","MANHATTAN","QUEENS","STATEN ISLAND") THEN [borough] END)` | Cantidad de distritos oficiales con solicitudes visibles. |
| ZIP conocido | `IFNULL(REGEXP_MATCH([zipcode],"^[0-9]{5}$"),FALSE)` | Filtro local verdadero, únicamente en la hoja ZIP. |
| Participación visible | `IF WINDOW_SUM([Solicitudes]) > 0 THEN [Solicitudes] / WINDOW_SUM([Solicitudes]) END` | Formato porcentaje. El denominador depende de qué dimensiones se direccionan. |
| Variación mensual | `IF DATEDIFF('month',LOOKUP(MIN([month_start]),-1),MIN([month_start]))=1 AND LOOKUP([Solicitudes],-1)>0 THEN ([Solicitudes]-LOOKUP([Solicitudes],-1))/LOOKUP([Solicitudes],-1) END` | Mes ascendente, partición por tipo. Mostrar guion en enero, tras un salto o si el mes anterior vale cero. |
| Total por posición | `{ EXCLUDE [complaint_type] : SUM([complaint_count]) }` | En barras apiladas, muestra el total por fila con ambos tipos. |
| ZIP sin informar | `SUM(IF [ZIP conocido] THEN 0 ELSE [complaint_count] END)` | Cantidad ausente en la comparación postal. |

El libro entregado calcula las participaciones con expresiones `EXCLUDE`. Al excluir el tipo de la vista mensual, el denominador conserva el mes. En cada barra se excluyen el tipo y la dimensión de la fila para usar el total visible. El denominador postal queda condicionado a «Con ZIP». El campo `Mes` combina el número de mes con su nombre para conservar el orden. En el cambio mensual, el cálculo de tabla se direcciona exclusivamente por ese campo. La tabla anterior documenta también una manera de reproducir los porcentajes desde la interfaz con `WINDOW_SUM`.

No agregar un COUNT extra a Solicitudes. Al cambiar filtros, revisar **Editar cálculo de tabla → Dimensiones específicas**. En la evolución mensual, para el porcentaje marcar solo tipo y dejar mes como partición. Para la variación marcar solo mes. Si el filtro elimina un mes intermedio, la fórmula devuelve nulo. [Cálculos de tabla](https://help.tableau.com/current/pro/desktop/en-us/calculations_tablecalculations.htm).

## Cuatro hojas

| Hoja | Construcción | Lectura y control |
|---|---|---|
| Evolución mensual | Columnas → MONTH(month_start) continuo, formato mmm. Filas → Solicitudes. Marcas → Línea; tipo en Color y en Detalle del tooltip. Eje temporal de enero a diciembre, etiquetas mensuales, eje Y desde cero. | Tooltip con mes, tipo, solicitudes, participación dentro del mes y variación frente al mes calendario anterior. Comprobar los 24 pares mes/tipo con Gold mensual. Si bajo un filtro desaparece un mes, mostrar hueco y revisar el CSV antes de atribuir cero. |
| Distritos | Filas → borough. Columnas → Solicitudes. Marcas → Barra, Color → tipo, Análisis → Marcas apiladas → Activado. Ordenar borough de forma descendente por SUM(complaint_count). | Tooltip con distrito, tipo, cantidad, total de la fila y porcentaje visible. Para el porcentaje del universo seleccionado, direccionar distrito y tipo. Conservar «SIN DISTRITO» cuando exista e identificarlo en el tooltip. |
| Categorías de daño | Filas → damage_category. Columnas → Solicitudes. Color → tipo, barras apiladas, ordenar por suma descendente. Mantener las etiquetas originales y habilitar barra de desplazamiento si faltara espacio. | Tooltip con categoría, tipo, total y participación del universo filtrado. Configurar el porcentaje sobre categoría y tipo. Validar que las categorías no identificadas sigan incluidas. |
| Códigos postales | Agregar ZIP conocido = Verdadero solo aquí. Filas → zipcode. Columnas → Solicitudes. Color → tipo, barras apiladas y orden descendente por suma. Mantener todas las filas con desplazamiento vertical. | Comparar ZIP de cinco dígitos como texto. El tooltip muestra ZIP, tipo, cantidad y porcentaje del total con ZIP válido bajo la selección. Direccionar ZIP y tipo. La diferencia frente al KPI total debe coincidir con ZIP sin informar. |

Usar el título del indicador como etiqueta del eje Y/X e iniciar en cero. Asignar Street a azul #265CAF y Sidewalk a naranja oscuro #AD5717 en todas las hojas. Incluir el tipo como texto en cada tooltip. Para barras largas, usar etiquetas al pasar el cursor y los totales visibles al seleccionar. La elección de barras para ZIP evita depender de una capa geográfica o de geocodificación externa.

## Montaje, filtros y acciones

1. Crear cuatro hojas KPI con el cálculo respectivo en Texto. Agregar una quinta tarjeta pequeña «Sin ZIP» si hay casos desconocidos. Formatear enteros con separador de miles. Evitar abreviaturas en tooltips.
2. Crear dashboard de 1440 × 920, fondo #F8FAFC. En un contenedor vertical, insertar título, integrantes y periodo, luego la fila de KPI, filtros, dos filas de dos hojas y fuente. En la segunda fila, dar más ancho a categorías. Retirar leyendas duplicadas. Revisar a 100 % y en el proyector.
3. Desde una hoja agregar filtros multiselección de `month_start` (mes/año), `borough`, `complaint_type` y `damage_category`. Mostrar «Todos». En cada tarjeta seleccionar **Aplicar a hojas de trabajo → Todas las que usan esta fuente de datos**, incluidas las tarjetas KPI. Mantener «ZIP conocido» restringido a su hoja. [Alcance de los filtros](https://help.tableau.com/current/pro/desktop/en-gb/filtering_global.htm).
4. Dashboard → Acciones → Agregar acción → Filtro. Origen Distritos, evento Seleccionar, destinos las otras tres hojas y los KPI. Campos seleccionados: borough → borough. Al borrar selección, mostrar todos los valores. Evitar que una selección de segmento filtre adicionalmente por tipo. Para restablecer, quitar la selección y devolver las cuatro tarjetas a «Todos».
5. Pie sugerido: «NYC 311 · Solicitudes creadas entre enero y diciembre de 2025. Un reporte corresponde a una clave. La vista postal incluye solo ZIP válidos». Abrir la leyenda explicando Street y Sidewalk. Guardar el estado inicial con todo seleccionado.
6. En Archivo → Guardar como seleccionar **Tableau Packaged Workbook (.twbx)**, nombre `Dashboard_Equipo08.twbx`. Cerrar el libro y abrir el paquete desde otra carpeta para comprobar portabilidad. Registrar versión de Tableau, fecha, resultados observados y capturas reales después de practicar los casos siguientes. [Libros empaquetados](https://help.tableau.com/current/pro/desktop/en-us/save_savework_packagedworkbooks.htm).

## Protocolo de aceptación

Ejecutar desde la raíz del proyecto `python3 tableau/validar_filtros.py exports/dashboard_dataset.csv`. Al reproducir las selecciones, comparar el KPI y cada desglose contra su salida, luego con las tablas Gold en Databricks. El programa usa la misma agregación aditiva, conserva ZIP vacíos en el total global y falla si detecta granularidad repetida.

| Caso | Acción en Tableau | Resultado esperado |
|---|---|---|
| T01 | Apertura con todo seleccionado | KPI total = pavimento + banquetas. El total mensual, distrital y categórico coincide. |
| T02 | Elegir un mes | Solo el mes elegido contribuye a cada tarjeta. El cambio mensual queda vacío sin mes anterior visible. |
| T03 | Elegir un distrito por tarjeta; después probar acción con el mismo distrito | Los mismos filtros producen el mismo total en ambas modalidades. |
| T04/T05 | Seleccionar cada tipo por separado | Una serie sobrevive y el KPI del tipo contrario vale cero cuando hay registros. |
| T06 | Elegir categoría y después combinar mes, distrito, tipo y categoría | Comprobar los cuatro desgloses y KPI contra el caso correspondiente del programa. |
| T07 | Usar una combinación sin filas (ver salida del programa) | Las hojas quedan vacías. Un KPI puede verse vacío en lugar de 0. Ninguna cifra del filtro anterior persiste. |
| T08 | Limpiar acción y seleccionar «Todos» en las tarjetas | Se recuperan los totales de T01. |
| T09 | Abrir un ZIP y revisar total postal | Suma de barras postales + casos sin ZIP = total filtrado. |
| T10 | Cerrar y abrir el .twbx sin conexión | Cuatro hojas legibles, fuente incluida y selecciones activas. |

Tras la validación estructural del paquete y hasta abrir el libro en Tableau, registrar T01–T10 como **pendientes de interacción nativa**. Guardar el resultado observado junto al esperado; la revisión del CSV por sí sola acredita solo los datos.
