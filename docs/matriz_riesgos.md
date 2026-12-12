# Matriz de riesgos del Gate 2

Complemento posterior a la evaluación del Gate 2. R01 a R05 proceden del registro del Bloque 32. R06 documenta el riesgo de que una cita válida no respalde el dato de la respuesta. Es un riesgo posible, no un incidente observado.

Probabilidad (P) e impacto (I) son estimaciones cualitativas de 1 a 5. Puntaje = P × I. Las categorías son bajo (1 a 3), medio (4 a 8), alto (9 a 14) y crítico (15 a 25). La tabla identifica controles y límites del laboratorio. Los puntajes no son mediciones de riesgo residual.

| ID | Riesgo | P | I | Puntaje y nivel | Control vigente y límite | Supervisión o comprobación |
|---|---|---:|---:|---|---|---|
| R01 | Responder con un resumen desactualizado del código. | 3 | 3 | 9 · Alto | La huella identifica el corpus indexado. No detecta cambios en el código citado si el resumen no se actualiza. | Comparar los resúmenes con los archivos fuente antes de actualizar el corpus y volver a indexarlo. |
| R02 | Usar instrucciones modificadas sin revisión. | 3 | 3 | 9 · Alto | El servicio comprueba la aprobación asociada a la huella del prompt. El control se aplica al servicio integrado. | Revisar el texto y sus diferencias antes de aprobar la versión. |
| R03 | Obedecer instrucciones incluidas en un documento recuperado. | 2 | 3 | 6 · Medio | El flujo filtra patrones y separa las instrucciones del contexto. El filtro tiene cobertura limitada. | Revisar la procedencia y el contenido de los nuevos documentos antes de incorporarlos. |
| R04 | Guardar datos personales al reutilizar registros detallados con consultas reales. | 2 | 3 | 6 · Medio | El log instrumentado guarda metadatos seleccionados. El registro histórico del Bloque 28 sí conserva texto de las consultas de prueba. | Usar datos ficticios para las pruebas con texto crudo y revisar los campos antes de compartir registros. |
| R05 | Interrumpir una evaluación al superar la cuota. | 4 | 2 | 8 · Medio | La evaluación del Bloque 30 guardó resultados por caso y permitió reanudar tras la interrupción. El límite observado es específico de esa corrida. | Revisar el error y los casos pendientes antes de reanudar el lote. |
| R06 | Presentar una afirmación que no está respaldada por el fragmento citado. | 3 | 3 | 9 · Alto | El servicio comprueba que los números de las citas correspondan al contexto recuperado. Esta comprobación no evalúa si el texto del fragmento sostiene la afirmación. | Antes de aceptar un cambio de prompt o de corpus, revisar las afirmaciones y sus citas en un conjunto fijo de preguntas. Si un fragmento no respalda el dato, registrar el fallo y repetir la comprobación tras corregirlo. |

Para R06, P=3 porque la aplicación valida la referencia pero deja la relación entre afirmación y evidencia al modelo. I=3 porque una respuesta aparentemente respaldada puede inducir al usuario a aplicar mal un procedimiento del laboratorio. La revisión semántica indicada es un control propuesto para cambios futuros, no una validación automática implementada.

La [evidencia del Bloque 32](modulo_02/unidad_2_7/bloque_32/VERSIONADO_SUPERVISION_Y_RIESGOS.md) conserva la matriz original de cinco riesgos. El [informe del Gate 2](modulo_02/unidad_2_8/bloque_s1/GATE2_INTEGRACION_Y_ORQUESTACION.md) conserva el alcance de la entrega original.

<!-- MATRIZ-MODULO-3 -->
## Matriz de riesgos del Módulo 3

Huella SHA-256: `e69716ca6209ed8ffc7edc10f679b6e959242355442f3df758d3c135ec247031`

Las estimaciones usan probabilidad e impacto de 1 a 5. El puntaje es su producto.

| ID | Riesgo | P × I inicial | Mitigación | Evidencia de pytest | Estado | P × I residual | Seguimiento |
| --- | --- | --- | --- | --- | --- | --- | --- |
| R-06 | Conservar un dato desactualizado en el catálogo | 3 × 4 = 12 | Contrastar manualmente texto y archivo fuente antes de versionar | `tests/parciales/test_recuperar.py::test_contrato_recuperar_devuelve_fragmentos` | aceptado | 3 × 4 = 12 | LIM-03. Quien mantiene el laboratorio contrasta las fuentes en cada actualización. La prueba comprueba referencia, sin evaluar actualidad. |
| R-07 | Abstenerse ante una paráfrasis de una consulta conocida | 3 × 2 = 6 | Declarar el límite del catálogo en la documentación | `tests/parciales/test_decisiones.py::test_limite_una_parafrasis_sin_variante_registrada_se_abstiene` | aceptado | 3 × 2 = 6 | LIM-05. Revisar ejemplos equivalentes antes de evaluar recuperación semántica. |
| R-01 | Publicar una afirmación sin respaldo | 3 × 4 = 12 | Exigir coincidencia literal de todos los textos con el contexto | `tests/parciales/test_seguridad.py::test_contrato_respuesta_sin_respaldo_no_publica_citas` | verificado | 1 × 4 = 4 | LIM-01. Revisar el contrato si cambia la generación. |
| R-02 | Incorporar contenido de una fuente ajena | 3 × 4 = 12 | Aceptar únicamente los pares de fuente y texto del catálogo | `tests/parciales/test_seguridad.py::test_rechaza_fuente_no_autorizada_aunque_el_texto_sea_conocido` | verificado | 1 × 4 = 4 | LIM-04. Revisar la procedencia al importar documentos. |
| R-03 | Procesar solicitudes inválidas | 3 × 3 = 9 | Validar antes de llamar a la cadena y responder HTTP 422 | `tests/test_api.py::test_caso_api[I-02]` | verificado | 1 × 3 = 3 | Repetir los casos inválidos al cambiar el contrato HTTP. |
| R-04 | Presentar información sin datos del tema | 3 × 3 = 9 | Abstenerse cuando el contexto está vacío | `tests/parciales/test_formatear.py::test_formatear_sin_contexto_no_cita` | verificado | 1 × 3 = 3 | LIM-02. Revisar las consultas fuera de alcance. |
| R-05 | Asociar una cita con una fuente incorrecta | 3 × 3 = 9 | Numerar por orden de aparición de las fuentes validadas | `tests/parciales/test_formatear.py::test_contrato_formatear_devuelve_estado_texto_y_fuentes` | verificado | 1 × 3 = 3 | Repetir la prueba antes de cambiar la numeración. |
