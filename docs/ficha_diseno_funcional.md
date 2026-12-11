# Ficha de Diseño Funcional

## 1. Problema de negocio

Quien estudia o mantiene el laboratorio necesita verificar cómo funciona el código, por ejemplo, cuántos intentos permite el cliente REST antes de detenerse. Hoy debe localizar el tema en los apuntes y contrastar la explicación con el archivo correspondiente. Como estimación inicial del ejercicio, una consulta de este tipo toma unos tres minutos entre encontrar el material y comprobar el dato. La meta es que la persona pueda identificar en menos de un minuto la respuesta y el archivo que la respalda, siempre que el dato esté documentado.

## 2. Requerimientos y alcance (MVP)

### Requerimientos funcionales

- RF-01: Recibir una pregunta de texto por HTTP y devolver su estado, la respuesta, las fuentes y el identificador de consulta. Rechazar las preguntas vacías antes de llamar al modelo.
- RF-02: Responder usando el corpus técnico persistido y las instrucciones aprobadas. Mostrar la fuente que respalda el dato. Si el corpus no contiene evidencia suficiente, indicarlo sin inventar una respuesta.
- RF-03: Levantar la API y la interfaz con Docker Compose. Conservar el índice y la aprobación de las instrucciones al reiniciar la API.
- RF-04: Permitir que la persona escriba una pregunta en una interfaz mínima y vea la respuesta y sus fuentes.
- RF-05: Mostrar un resumen de los tiempos de las consultas por etapa.
- RF-06: Consultar datos privados de clientes o efectuar acciones en sistemas comerciales reales.

### Requerimientos no funcionales

- RNF-01: En un conjunto fijo de 10 preguntas que el corpus sí puede responder, al menos 9 deben devolver el dato correcto y citar una fuente que lo respalde. Comparar cada respuesta con la referencia preparada antes de la prueba.
- RNF-02: Con el servicio ya iniciado, al menos 9 de esas 10 consultas deben mostrar la respuesta y su fuente en menos de 60 segundos. Medir desde que se envía la pregunta en la interfaz hasta que se muestra el resultado.
- RNF-03: En una prueba local de 10 consultas con un marcador sintético distinto por pregunta, verificar que los registros contengan 10 identificadores de consulta distintos y 0 apariciones de esos marcadores.

### Alcance

Imprescindible: RF-01, RF-02, RF-03, RF-04.

Deseable: RF-05, si queda tiempo después de verificar el flujo completo.

Fuera de alcance: RF-06, porque el laboratorio utiliza documentación propia y datos de prueba.

### Presupuesto del alcance

Para comprobar el alcance del laboratorio, se usó un escenario de referencia de 24 horas totales. Se reservaron 7,2 horas (30 %) para pruebas, documentación y ensayo de la defensa, y 4,8 horas (20 %) para imprevistos. Quedaron 12 horas para construcción.

Al aplicar el factor de novedad de 1,5 a la API, la interfaz y la composición con Docker, los cuatro requisitos imprescindibles sumaron 11 horas. El escenario cubre las capas de API, RAG y contenedor. La hora restante no alcanza para RF-05, que requiere 1,5 horas, por lo que se mantiene como deseable.

Las 24 horas son un supuesto del ejercicio. Antes de fijar el plan por hitos, se puede volver a ejecutar el presupuesto con la disponibilidad efectiva.

## 3. Arquitectura de la solución

Diagrama: docs/diagrama_arquitectura.png

- Modelo: Gemini (API) convierte la pregunta en un vector y genera la respuesta con el contexto recuperado. La API del laboratorio recibe `GEMINI_API_KEY` como variable de entorno.
- Vector store: Chroma guarda el índice en un volumen y devuelve los fragmentos más cercanos al vector de la pregunta junto con sus fuentes.
- Orquestación: Orquestación RAG consulta la aprobación del prompt en LangGraph + SQLite, recupera y filtra los fragmentos, y valida las referencias de la respuesta.
- Exposición: FastAPI valida la pregunta y devuelve la respuesta y las fuentes en JSON para que la Interfaz Mínima las muestre.
- Empaquetado: Docker Compose levanta la Interfaz Mínima y FastAPI como dos servicios. El servicio de FastAPI monta el índice de Chroma y el estado de aprobación de SQLite en almacenamiento persistente.

## 4. Criterios de aceptación

- CA-01 (RF-01): Enviar `POST /consultas` con el campo `pregunta` y el texto del caso R01 en modo simulado. La API debe devolver HTTP 200 y un JSON con los campos `estado`, `respuesta`, `fuentes` y `trace_id`. La respuesta y el identificador deben tener contenido.
- CA-02 (RF-01): Enviar `POST /consultas` con `pregunta` igual a tres espacios. La API debe devolver HTTP 422 y el contador de llamadas al flujo de consulta debe quedar en 0.
- CA-03 (RF-02): Con el índice disponible y el prompt aprobado, consultar R01. La respuesta debe indicar que el cliente REST permite hasta tres intentos y citar el fragmento de `src/cliente.py` que respalda ese dato.
- CA-04 (RF-02): Consultar R12, «¿Cuál es el número de teléfono del soporte de esta tienda?». La API debe devolver HTTP 200 con los mismos campos que en CA-01, estado `sin_evidencia`, respuesta de información insuficiente y 0 fuentes citadas. La respuesta no debe incluir un número de teléfono.
- CA-05 (RF-02): Consultar R01 sin una aprobación vigente para el prompt. La API debe devolver HTTP 503 y el contador de llamadas al modelo debe quedar en 0.
- CA-06 (RF-03): Levantar los dos servicios con `docker compose up` en modo simulado y consultar R01. Reiniciar el servicio de la API y repetir la consulta. Comparar ambos registros: deben mostrar la misma huella del prompt y la misma colección. La segunda consulta debe registrar el índice como `reutilizado` y volver a citar `src/cliente.py`.
- CA-07 (RF-04): Enviar R01 desde la Interfaz Mínima. La pantalla debe mostrar «tres intentos» o «3 intentos» y la fuente `src/cliente.py`.
- CA-08 (RNF-01): Ejecutar en modo real los 10 casos R01 a R10 de `src/casos_recuperacion.py`, con el dato y el fragmento de respaldo esperados anotados antes de la prueba. Al menos 9 respuestas deben acertar el dato y citar un fragmento que lo respalde.
- CA-09 (RNF-02): Con ambos servicios iniciados, ejecutar los mismos 10 casos desde la Interfaz Mínima y medir desde el envío hasta que aparezcan la respuesta y la fuente. Al menos 9 consultas deben completar ese recorrido en menos de 60 segundos.
- CA-10 (RNF-03): Enviar 10 consultas en modo simulado, cada una con un marcador distinto entre `MARCADOR-01` y `MARCADOR-10`. Revisar los logs de la corrida y comprobar que haya 10 valores distintos de `trace_id` y 0 apariciones de los marcadores.

## 5. Plan de construcción por hitos

Horas disponibles: 24 h

Margen de imprevistos: 4,8 h

- H1 (3 h): Implementar el endpoint de consulta en FastAPI y probar el contrato HTTP con el modo simulado. Cubre: RF-01. Se comprueba con: CA-01, CA-02.
- H2 (2 h): Conectar el endpoint al flujo RAG y comprobar el uso del índice persistido y del prompt aprobado. Cubre: RF-02. Se comprueba con: CA-03, CA-04, CA-05.
- H3 (2,25 h): Construir la Interfaz Mínima que envía consultas y muestra las fuentes. Cubre: RF-04. Se comprueba con: CA-07.
- H4 (3,75 h): Levantar la interfaz y la API con Docker Compose y comprobar la persistencia al reiniciar la API. Cubre: RF-03. Se comprueba con: CA-06.
- H5 (7,2 h): Ejecutar el conjunto de 10 consultas, revisar los logs, documentar el arranque y ensayar la defensa. Cubre: RNF-01, RNF-02, RNF-03. Se comprueba con: CA-08, CA-09, CA-10.

El plan usa el escenario de referencia del Bloque 33. Asigna 11 h a construcción y 7,2 h a pruebas, documentación y defensa. De las 19,2 h utilizables después del margen, queda 1 h disponible.
