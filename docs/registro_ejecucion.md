# Registro de ejecución completa

<!-- AUTO:INICIO -->

Fecha: 2026-12-11
Commit de ejecución: `c3f4be047129c06156bcf334b14caee11f6c7ae7`
Pruebas: 302 aprobadas
Escenarios: 12 de 12
Modelo: simulado

| Escenario | Categoría | HTTP | Resultado | Latencia HTTP (ms) |
| --- | --- | ---: | --- | ---: |
| E01 | control | 200 | PASA | 22.77 |
| E02 | consulta | 200 | PASA | 9.49 |
| E03 | consulta | 200 | PASA | 13.33 |
| E04 | consulta | 200 | PASA | 10.24 |
| E05 | consulta | 200 | PASA | 9.90 |
| E06 | compuesta | 200 | PASA | 9.30 |
| E07 | fuera de alcance | 200 | PASA | 9.57 |
| E08 | fuera de alcance | 200 | PASA | 8.74 |
| E09 | error esperado | 422 | PASA | 4.00 |
| E10 | error esperado | 422 | PASA | 8.81 |
| E11 | representación | 200 | PASA | 9.85 |
| E12 | representación | 200 | PASA | 9.69 |

<!-- AUTO:FIN -->

## Qué se observó

La consulta compuesta conservó los dos datos del contexto. La pregunta fuera del catálogo devolvió información insuficiente y una lista de fuentes vacía.

## Qué no se probó

La recuperación parte de un catálogo local y la generación es simulada. Esta ejecución no mide la calidad de un proveedor remoto ni la búsqueda en el índice del módulo anterior.

## Siguiente paso

Trasladar los casos de entrada inválida, consulta sin evidencia y consulta compuesta a una matriz vinculada con los requisitos de la ficha.
