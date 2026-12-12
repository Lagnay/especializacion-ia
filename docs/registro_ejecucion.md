# Registro de ejecución completa

<!-- AUTO:INICIO -->

Fecha: 2026-12-11
Commit de ejecución: `298dabfd30e5d053b1f14fe851c7e4363747090d`
Pruebas: 319 aprobadas
Escenarios: 12 de 12
Modelo: simulado

| Escenario | Categoría | HTTP | Resultado | Latencia HTTP (ms) |
| --- | --- | ---: | --- | ---: |
| E01 | control | 200 | PASA | 32.41 |
| E02 | consulta | 200 | PASA | 6.21 |
| E03 | consulta | 200 | PASA | 5.59 |
| E04 | consulta | 200 | PASA | 5.20 |
| E05 | consulta | 200 | PASA | 5.44 |
| E06 | compuesta | 200 | PASA | 5.71 |
| E07 | fuera de alcance | 200 | PASA | 5.92 |
| E08 | fuera de alcance | 200 | PASA | 5.67 |
| E09 | error esperado | 422 | PASA | 2.23 |
| E10 | error esperado | 422 | PASA | 5.13 |
| E11 | representación | 200 | PASA | 5.07 |
| E12 | representación | 200 | PASA | 6.01 |

<!-- AUTO:FIN -->

## Qué se observó

La consulta compuesta conservó los dos datos del contexto. La pregunta fuera del catálogo devolvió información insuficiente y una lista de fuentes vacía.

## Qué no se probó

La recuperación parte de un catálogo local y la generación es simulada. Esta ejecución no mide la calidad de un proveedor remoto ni la búsqueda en el índice del módulo anterior.

## Siguiente paso

Trasladar los casos de entrada inválida, consulta sin evidencia y consulta compuesta a una matriz vinculada con los requisitos de la ficha.
