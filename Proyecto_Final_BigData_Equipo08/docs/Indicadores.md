# Indicadores, unidad y denominadores

Cada fila de Silver integrada corresponde a una clave de solicitud distinta. La fuente de las métricas es la misma tabla Silver, año de creación 2025, tipos Street Condition y Sidewalk Condition. Todos los cálculos son frecuencias descriptivas.

| Indicador y campos | Cálculo, unidad y granularidad | Lectura y cobertura |
|---|---|---|
| Solicitudes (`complaint_id`) | Conteo de registros tras garantizar claves únicas, en solicitudes | Total del alcance. Dos claves pueden describir un mismo daño. |
| Evolución (`month_start, complaint_type`) | Conteo por mes y tipo; 24 combinaciones, incluido cero | Comparación temporal por fecha de creación local. Promedio mensual = suma de la serie / 12. |
| Variación (`previous, complaint_count`) | Conteo actual menos anterior; porcentaje = 100 × diferencia / anterior | Por tipo con meses consecutivos. Enero y bases cero carecen de cambio porcentual. |
| Distrito (`borough, complaint_type`) | Conteo y porcentaje del total de cada tipo; rango denso descendente | Incluye SIN DISTRITO. El ranking describe reportes recibidos. |
| Daño (`damage_category, complaint_type`) | Conteo, rango denso y porcentaje dentro de cada tipo | Incluye SIN CATEGORÍA si falta descriptor. Mantiene distinciones oficiales. |
| Código postal (`zipcode, complaint_type`) | Conteo, rango y porcentaje dentro de los ZIP válidos del tipo | Un ZIP válido tiene cinco dígitos; filtrar por formato no certifica ubicación real. |
| Cobertura (`borough, zipcode`) | Conteo distinto de ZIP no nulos y de distritos identificados | Métrica no aditiva. El total de distritos debe recalcularse tras filtros. |
| Cubo Tableau | Suma de `complaint_count` por combinación de mes, distrito, ZIP, tipo y daño | Agregación aditiva. Recalcular participación sobre la selección visible. Conservar filas sin ZIP para vistas no postales. |

Gold `quality_summary` informa conteos absolutos antes y después de limpiar. En reglas opcionales, «después» es el número de solicitudes conservadas con la señal o el valor ausente. Los conteos de problemas pueden superponerse; las causas de rechazo se registran por primera causa.
