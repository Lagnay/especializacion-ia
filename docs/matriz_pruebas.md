# Matriz de pruebas

Fecha: 2026-12-11
Huella SHA-256: `89d895a25a72225033318bfd31615be5759ac71c941b30a8d77e55f40564006b`

| Caso | Requisito | Tipo | Escenario | HTTP esperado | HTTP obtenido | Resultado | Hallazgo |
| --- | --- | --- | --- | ---: | ---: | --- | --- |
| E11 | RF-01, RF-02, RF-04 | válido | Pregunta conocida en mayúsculas mediante la interfaz | 200 | 200 | PASA | — |
| E09 | RF-01 | inválido | Cuerpo sin el campo pregunta | 422 | 422 | PASA | — |
| M03 | RF-01, RF-02 | borde | Pregunta de 500 caracteres sin evidencia | 200 | 200 | PASA | — |
| M04 | RF-01 | borde | Pregunta de 501 caracteres | 422 | 422 | PASA | — |
| E01 | RF-03, RF-04 | válido | Consulta de control entre los dos servicios | 200 | 200 | PASA | — |

El caso de RF-03 verifica la comunicación de los contenedores. La persistencia del índice y la aprobación pertenecen al flujo RAG del módulo anterior.
