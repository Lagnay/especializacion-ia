# Pruebas parciales del servicio

La cadena usa el catálogo de preguntas del laboratorio y fragmentos de ensayo. Las pruebas se ejecutan sin Docker, credenciales ni llamadas de red.

| Componente | Entrada | Salida | Doble | Archivo | Defecto introducido | Detectado |
| --- | --- | --- | --- | --- | --- | --- |
| recuperar | Pregunta | Tupla de fragmentos | Catálogo de ensayo | `tests/parciales/test_recuperar.py` | Devolver contexto vacío para todas las preguntas | Sí |
| contexto | Fragmentos | Tupla validada y sin duplicados | Fragmentos escritos en la prueba | `tests/parciales/test_contexto.py` | Conservar todos los duplicados | Sí |
| generar | Contexto | Tupla de textos | Fragmentos escritos en la prueba | `tests/parciales/test_generar.py` | Invertir el orden de los textos | Sí |
| formatear | Contexto y textos | Estado, respuesta y fuentes | Textos y fragmentos de ensayo | `tests/parciales/test_formatear.py` | Numerar todas las citas con cero | Sí |

`python -B verificar_parciales.py` comprueba el plan y ejecuta las pruebas. `python -B verificar_defectos.py` cambia un detalle por componente en una copia distinta y confirma que la prueba correspondiente falla.
