# Limitaciones conocidas

| ID | Limitación | Origen | Riesgo | Efecto | Decisión |
| --- | --- | --- | --- | --- | --- |
| LIM-01 | La fundamentación exige texto literal | Sondas A-02, A-03 y A-05 | R-01 | Una paráfrasis cierta puede quedar fuera | Mantener la salida extractiva del ensayo |
| LIM-02 | El catálogo cubre solo los temas de ensayo | Escenarios E07 y E08 | R-04 | Una consulta fuera de alcance recibe una abstención | Informar que falta evidencia y dejar las fuentes vacías |
| LIM-03 | El catálogo se actualiza manualmente | Matriz de riesgos del Módulo 3 | R-06 | Un texto autorizado puede quedar desactualizado si cambia su archivo fuente | Contrastar las fuentes en cada actualización |
| LIM-04 | La API solo admite documentos del catálogo | Sonda A-04 | R-02 | Una fuente externa se descarta aunque tenga un dato útil | Revisar procedencia y contenido antes de incorporar nuevas fuentes |
| LIM-05 | La normalización no comprende sinónimos | Prueba de paráfrasis en `tests/parciales/test_decisiones.py` | R-07 | Una pregunta equivalente puede abstenerse | Declarar el límite y evaluar recuperación semántica antes de ampliar el alcance |
