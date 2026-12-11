# Verificación del despliegue

Modalidad: verificación técnica en una copia aislada.

Repositorio revisado: `especializacion-ia`, laboratorio del curso.

Fecha: 2026-12-11

Procedimiento: `README.md` y los verificadores del Bloque 38.

## Resultado por criterio

- VC-1 (clon limpio): PASA - se construyeron las imágenes de la API y de la interfaz en una copia nueva, sin `.env`, entorno virtual, índice vectorial ni estados locales del repositorio de trabajo.
- VC-2 (configuración documentada): PASA - `.env.example` contiene los puertos de la API y la interfaz y deja la credencial vacía. El README explica los tres valores.
- VC-3 (arranque con un comando): PASA - `docker compose up -d --build --wait` construyó y levantó ambos servicios con la configuración de ejemplo.
- VC-4 (servicios sanos y alcanzables): PASA - ambos servicios quedaron `healthy`. La API respondió en el puerto 8000 y la interfaz en el 8080. La pregunta de ensayo mostró los tres intentos y la fuente `src/cliente.py`.
- VC-5 (comportamiento verificable): PASA - `verificar_stack.py` completó 7 de 7 comprobaciones. La API pasó los 10 casos HTTP del Bloque 36.
- VC-6 (secretos y apagado): PASA - `buscar_secretos.py` completó 5 de 5 comprobaciones. El apagado retiró los contenedores y la red del proyecto de prueba.

## Hallazgos

- Hallazgo 1 (VC-2): el archivo de ejemplo anterior incluía un marcador en el campo de la credencial y no explicaba los puertos de Compose.
  Decisión: aceptado - se dejó vacía la credencial, se agregaron los dos puertos y se documentó la configuración en el README.

- Hallazgo 2 (VC-3): las interrupciones de acceso a PyPI pueden detener la instalación durante la construcción.
  Decisión: aceptado - el README indica cómo repetir la construcción. Para este ensayo se ofrecieron los paquetes fijados desde una caché local mediante un archivo Compose adicional y temporal, aplicado solo a la construcción.
