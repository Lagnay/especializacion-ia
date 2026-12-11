# Bitácora de ajustes

La línea de base cumplió 10 de 12 escenarios por HTTP a través de la interfaz. La corrida del conjunto tomó 0,297 s en el entorno local con dos procesos Uvicorn.

| Iteración | Qué falló | Palanca | Cambio | Antes | Después | Decisión |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | E11, consulta de reintentos en mayúsculas | Recuperación | Aplicar `casefold()` a la pregunta y al catálogo | 10 de 12 | 11 de 12 | conservar |
| 2 | E12, consulta de memoria sin signos de interrogación | Recuperación | Quitar los signos exteriores y los espacios de los extremos antes de comparar | 11 de 12 | 12 de 12 | conservar |

La segunda corrida tomó 0,337 s y la última 0,307 s. Son tiempos locales de ensayo, con servicios ya iniciados y generación simulada.
