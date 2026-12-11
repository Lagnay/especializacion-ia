# Revisión del alcance

Fecha: 2026-12-11

Modalidad: revisión técnica en un entorno aislado.

La ficha del laboratorio se revisó en una copia temporal con un entorno virtual nuevo, según la alternativa indicada por el instructor.

- Hallazgo 1 (criterios de aceptación): CA-04 describía la abstención, pero faltaba indicar qué estado y qué forma debía devolver la API para una pregunta sin evidencia.
  Decisión: aceptado. CA-04 ahora exige HTTP 200, los mismos campos que CA-01, estado `sin_evidencia` y una lista vacía de fuentes.

- Hallazgo 2 (plan y evidencia): CA-06 pedía comprobar la persistencia tras el reinicio, pero una respuesta igual podía obtenerse tras reconstruir el índice.
  Decisión: aceptado. CA-06 ahora exige comparar la huella del prompt y la colección en ambos registros y observar que la segunda consulta informe un índice reutilizado.

## Acierto

El alcance define cuatro requisitos imprescindibles y sostiene tres comprobaciones distintas para las consultas: respuesta correcta, tiempo de respuesta y ausencia de los marcadores sintéticos en los registros.

## Comprobación

El ensayo usa solo la ficha, el diagrama y los cuatro scripts de verificación en una copia temporal. El entorno virtual se crea sin paquetes externos. Se ejecutan `python -B verificar_ficha.py`, `python -B resumen_ficha.py` y `python -B verificar_ficha_completa.py` desde la raíz de la copia. Los criterios de ejecución del RAG y de Docker corresponden a los hitos de construcción.

Los tres comandos terminaron correctamente en la copia. Se comprobó un PNG de 1383 × 528 píxeles y una ficha con 10 criterios y 5 hitos. Todos los requisitos imprescindibles y no funcionales tienen criterio. Los hitos cubren todos los criterios y suman 18,2 de las 19,2 horas utilizables.
