# Registro de pruebas HTTP

Fecha de ejecución (UTC): 2026-12-11

Servicio: API FastAPI del laboratorio, con respuestas simuladas.

Resultado: 10 de 10 casos cumplidos.

| Caso | Descripción | Petición | HTTP esperado | HTTP obtenido | Resultado |
| --- | --- | --- | ---: | ---: | --- |
| V-01 | API disponible | `GET /salud` | 200 | 200 | PASA |
| V-02 | R01 devuelve el dato y su fuente de ensayo | `POST /consultas` | 200 | 200 | PASA |
| V-03 | R12 devuelve una abstención | `POST /consultas` | 200 | 200 | PASA |
| I-01 | Falta el campo pregunta | `POST /consultas` | 422 | 422 | PASA |
| I-02 | Pregunta de solo espacios | `POST /consultas` | 422 | 422 | PASA |
| I-03 | Pregunta numérica | `POST /consultas` | 422 | 422 | PASA |
| I-04 | Pregunta de 501 caracteres | `POST /consultas` | 422 | 422 | PASA |
| I-05 | JSON incompleto | `POST /consultas` | 422 | 422 | PASA |
| I-06 | Método GET en la ruta de consulta | `GET /consultas` | 405 | 405 | PASA |
| I-07 | Ruta inexistente | `GET /ruta-inexistente` | 404 | 404 | PASA |
