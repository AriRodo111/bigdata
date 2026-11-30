# División del trabajo y plan de commits (propuesta, nada se ha ejecutado)

> **Esto es una propuesta.** No se ha hecho ningún commit ni push, y nada aquí cuenta como contribución ya realizada. Ajusten responsables y mensajes a lo que **realmente** hizo cada quien: un commit debe describir trabajo que esa persona revisó, comprende y puede explicar.

## Reparto propuesto
| Área | Diego | Ariadna | Revisa |
|---|---|---|---|
| Problemática, objetivos, fuentes | Principal | Revisión | Ambos |
| Arquitectura y almacenamiento (catálogo, esquemas, volumen, Delta) | Principal | Revisión | Ambos |
| Ingesta (`src/ingestion.py`, secciones 02–03) | Principal | Revisión | Ambos |
| Exploración, reglas y limpieza (secciones 04–05) | Principal | Revisión | Ambos |
| Silver e integración (sección 06) | Revisión | Principal | Ambos |
| PySpark y SQL, Gold (secciones 07–08) | Revisión | Principal | Ambos |
| Exportaciones y Tableau (sección 09, `exports/`, `tableau/`) | Revisión | Principal | Ambos |
| Pruebas | `test_pipeline_sintetico.py`, `test_ingestion.py` | `test_exports.py` | Ambos |
| Presentación y conclusiones | Mitad | Mitad | Ambos |
| Estudio y defensa | Ambos estudian **todo** el proyecto | | |

Regla de la profesora: todos deben conocer y comprender la totalidad de la solución. El reparto es de redacción y revisión, no de conocimiento.

## Estado del repositorio que deben conocer antes de hacer commits
- La carpeta `Proyecto_Final_BigData_Equipo08/` está **sin registrar** (`??` en `git status`).
- Hay cambios **ajenos al proyecto** ya preparados (*staged*) en el repositorio raíz: borrados de carpetas `data/` de prácticas anteriores y un cambio en `.gitignore`. Además existe `Data_Center_Electrica/` sin registrar. **No usen `git add .` ni `git commit -a`.**
- Para commitear solo lo de cada paso, usen rutas explícitas: `git add <rutas>` y `git commit -m "mensaje" -- <rutas>` (así no se arrastra lo que otro dejó preparado).
- `data/raw/` queda fuera de Git por la regla `**/data/` del `.gitignore` raíz; es lo esperado (se regenera con el notebook). `exports/` sí se versiona.

## Secuencia de commits sugerida
Revisen con `git status` y `git diff --stat -- <rutas>` antes de cada uno.

**Diego**
| # | Mensaje | Rutas |
|---|---|---|
| 1 | `chore: organizar la estructura del proyecto final` | `README.md`, `requirements.txt`, `.gitignore`, `architecture/`, `referencias/` |
| 2 | `docs: documentar problemática, fuentes y alcance` | `docs/Fuentes_y_alcance.md`, `docs/Manual_Databricks.md` |
| 3 | `feat: ingesta verificable de NYC 311 y pruebas` | `src/ingestion.py`, `tests/test_ingestion.py`, `tests/test_pipeline_sintetico.py` |
| 4 | `feat: notebook de Databricks ejecutado (Bronze, Silver, Gold)` | `notebooks/` |

**Ariadna**
| # | Mensaje | Rutas |
|---|---|---|
| 5 | `feat: exportar agregados de Databricks para Tableau` | `exports/`, `tests/test_exports.py`, `src/verificar_distritos.py` |
| 6 | `feat: dashboard interactivo de Tableau` | `tableau/` (**solo después de abrirlo y probarlo en Tableau**) |
| 7 | `docs: indicadores, resultados y matriz de rúbrica` | `docs/Indicadores.md`, `docs/Matriz_Rubrica.md`, `docs/Division_Trabajo_y_Commits.md`, `docs/ESTADO_PROYECTO.md`, `docs/Diagnostico_academico.md` |

**Compartidos**
| # | Mensaje | Rutas |
|---|---|---|
| 8 | `docs: presentación y guion de exposición` | `presentacion/` |
| 9 | `docs: material de estudio y defensa técnica` | `estudio/` |
| 10 | `docs: evidencias del proyecto` | `evidence/databricks/`, `evidence/tableau/` |

**Opcional, no lo pide la rúbrica** (decidan si lo incluyen; ver `auditoria_final/16_Rubrica_Falta_y_Sobra.md`): `estudio/`, `auditoria_final/`, `docs/Diagnostico_academico.md`, `evidence/validation/` y el `.twbx`.

Ejemplo (reemplacen la ruta):
```sh
git add Proyecto_Final_BigData_Equipo08/src Proyecto_Final_BigData_Equipo08/tests/test_ingestion.py
git commit -m "feat: ingesta verificable de NYC 311 y pruebas" -- Proyecto_Final_BigData_Equipo08/src Proyecto_Final_BigData_Equipo08/tests/test_ingestion.py
```

## Cómo registrar cada quien lo suyo
1. **Cada integrante hace sus commits desde su propia computadora con su propia identidad de Git** (`git config user.name` y `user.email`). No cambien el autor de nadie.
2. Pasen la carpeta a la otra computadora (zip, AirDrop o una rama compartida) y cada quien agrega **solo sus rutas**.
3. Antes de commitear, revisen y entiendan su parte: `git diff`, abran el archivo, ejecuten `python -m unittest discover -s tests -v` y expliquen en voz alta qué hace cada bloque.
4. Para publicar, usen una rama (por ejemplo `equipo08-proyecto-final`) y un pull request si prefieren revisarse mutuamente. La entrega es el **enlace al repositorio con la carpeta exclusiva**; esa publicación la hacen ustedes.

## Qué falta antes de commitear
- Abrir el `.twbx` en Tableau Desktop y probar los casos T01–T10 (`tableau/Guia_Tableau.md`). Si no lo hacen, el commit 6 debe decir que el libro **no se abrió** y que el dashboard verificado es el publicado en Tableau Public (`tableau/Dashboard_publicado.md`). Prueba en seco hecha el 29/11/2026: `git add -n Proyecto_Final_BigData_Equipo08` incluiría 83 archivos, ninguno de `data/raw/`.
- Llenar la declaración de asistencia tecnológica del README según la política de la universidad.
