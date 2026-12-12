# Laboratorio de integración con IA

Repositorio de práctica de la Especialización en Desarrollo con
IA Generativa. Incluye un cliente Python para Gemini con validación,
manejo de errores, reintentos y estimación de costos; un pipeline
de procesamiento y comparación léxica de texto; pruebas unitarias
y ejercicios de aprendizaje.

Incluye una cadena de tres etapas con LangChain para
analizar reclamos, preparar un plan interno y generar un borrador
de respuesta sujeto a revisión. E incorpora un flujo que clasifica
mensajes y selecciona tratamientos para preguntas, quejas,
sugerencias y entradas sin una categoría reconocida.

También incluye agentes que consultan stock y estados de pedidos
ficticios mediante herramientas, con una implementación que incorpora
argumentos estructurados y memoria de conversación por sesión.

El [servicio RAG del Gate 2](#servicio-rag-integrado-gate-2) integra
recuperación documental, respuestas con fuentes, medición de consumo
y tiempos, logging y uso de instrucciones aprobadas previamente.

## Requisitos

- Git y acceso a Internet para obtener el repositorio y sus dependencias.
- Python instalado. Entorno comprobado: Windows con Python 3.14.7. La compatibilidad con otros sistemas y versiones está pendiente de comprobación.
- Para el Bloque 38, un motor Docker con Compose activo. Comprueba con `docker compose version`. La API y la interfaz usan de forma predeterminada los puertos locales 8000 y 8080.

## Instalación en Windows — PowerShell

Requiere Git y Python instalados. Entorno comprobado:
Windows con Python 3.14.7.

Los siguientes comandos crean una carpeta de trabajo dentro
del perfil del usuario. La carpeta de destino del clon
`especializacion-ia` no debe existir previamente.
Si se elige otro nombre, debe utilizarse también al entrar
en ella.

```powershell
if (Get-Command deactivate -ErrorAction SilentlyContinue) {
    deactivate
}

New-Item -ItemType Directory -Path "$env:USERPROFILE\proyectos-ia" -Force
Set-Location -LiteralPath "$env:USERPROFILE\proyectos-ia"

git clone https://github.com/Lagnay/especializacion-ia.git especializacion-ia
Set-Location -LiteralPath ".\especializacion-ia"

python --version
python -m venv venv

Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope Process
.\venv\Scripts\Activate.ps1

python -m pip install -r requirements-dev.txt
```

La política de ejecución se configura solamente para esta
sesión de PowerShell. Al abrir otra terminal puede ser
necesario repetir ese comando antes de activar el entorno.

Continúa con [Servicio RAG integrado (Gate 2)](#servicio-rag-integrado-gate-2).
El ensayo simulado no necesita credencial. Para consultas reales, completa
primero [Configuración de Gemini](#configuración-de-gemini).

## Instalación en macOS / Linux / WSL

Procedimiento de referencia, pendiente de comprobación.
Requiere Git y Python 3 con soporte para entornos virtuales.

El entorno verificado utiliza Python 3.14.7 en Windows;
no se garantiza compatibilidad con cualquier versión
de Python ni se ha comprobado esta instalación en otros sistemas.

En WSL, trabajar dentro del sistema de archivos de Linux
y crear un entorno propio, separado del de Windows.

La carpeta de destino `especializacion-ia` no debe existir.
Si se elige otro nombre al clonar, utilizarlo también al entrar.

```bash
if command -v deactivate >/dev/null 2>&1; then
    deactivate
fi

mkdir -p "$HOME/proyectos-ia"
cd "$HOME/proyectos-ia"

git clone https://github.com/Lagnay/especializacion-ia.git especializacion-ia
cd especializacion-ia

python3 --version
python3 -m venv venv
source venv/bin/activate

python -m pip install -r requirements-dev.txt
```

Continúa con [Servicio RAG integrado (Gate 2)](#servicio-rag-integrado-gate-2).
El ensayo simulado no necesita credencial. Para consultas reales, completa
primero [Configuración de Gemini](#configuración-de-gemini).
Los comandos que comienzan con `python` en las secciones
siguientes se ejecutan con este entorno virtual activo.

## Configuración de Gemini

Las consultas reales requieren una credencial propia de Gemini API. Las pruebas y el modo simulado funcionan sin ella.

Desde la raíz del repositorio, crear `.env` a partir de
la plantilla, únicamente si todavía no existe.

En Windows — PowerShell:

```powershell
if (-not (Test-Path -LiteralPath ".env")) {
    Copy-Item -LiteralPath ".env.example" -Destination ".env"
}
```

En macOS / Linux / WSL, si `.env` todavía no existe:

```bash
if [ ! -e .env ]; then
    cp .env.example .env
fi
```

Abrir `.env` con un editor y reemplazar el valor ficticio
de `GEMINI_API_KEY` por la credencial propia. Guardar el archivo.

En Windows puede abrirse con `notepad .env`. Si el comando
de Visual Studio Code está disponible, también puede
utilizarse `code .env`.

La credencial real permanece únicamente en la configuración
local. `.env.example` conserva un valor ficticio.

## Servicio RAG integrado (Gate 2)

Desde la raíz del repositorio, con las dependencias instaladas:

```powershell
python -m src.cli_servicio_rag
```

Muestra la preparación sin realizar consultas ni escribir estados.

En una instalación nueva, revisa el prompt y registra tu decisión:

```powershell
python -m src.cli_servicio_rag --aprobar-prompt
```

La aprobación se conserva en SQLite y se reutiliza en las consultas.
Puedes consultar su estado con `--ver-prompt`. Para una propuesta nueva,
utiliza otro identificador mediante `--solicitud` y selecciónalo también
al consultar.

Para ejecutar el ensayo local sin credencial:

```powershell
python -m src.cli_servicio_rag --simular
```

Utiliza una pregunta fija, embeddings locales y respuesta preparada.
Crea o reutiliza un índice simulado separado; no evalúa calidad semántica.

Para consultas reales, configura `GEMINI_API_KEY` en `.env`.
La indexación explícita genera los embeddings pendientes:

```powershell
python -m src.indexar_corpus --ejecutar
python -m src.cli_servicio_rag --ejecutar --pregunta "¿Cuántos intentos permite el cliente REST?" --k 3
```

El servicio utiliza el prompt aprobado, filtra el contexto y comprueba
las referencias. Muestra respuesta, fuentes, consumo, tiempos y costo
de generación de referencia, que no incluye embeddings ni acredita
un cargo real.

Los índices y estados locales están excluidos de Git. Las consultas
añaden eventos a `docs/modulo_02/unidad_2_8/bloque_s1/trazas_servicio.jsonl`.
Para otros ensayos puedes elegir otro archivo mediante `--registro`.

Autochequeos locales del Gate:

```powershell
python -m pytest tests/test_gate2.py -v
```

Consulta el [informe de integración y evidencias](docs/modulo_02/unidad_2_8/bloque_s1/GATE2_INTEGRACION_Y_ORQUESTACION.md)
y el [ensayo de instalación limpia](docs/modulo_02/unidad_2_8/bloque_s1/ENSAYO_INSTALACION_LIMPIA.md).

## API en Docker (Bloque 37)

Desde la raíz del repositorio, con el motor Docker activo:

```bash
docker build -t laboratorio-api:0.1 .
docker run --rm -p 127.0.0.1:8000:8000 laboratorio-api:0.1
```

La API de ensayo responde en `http://127.0.0.1:8000/salud` y publica su documentación en `http://127.0.0.1:8000/docs`. Las respuestas son simuladas y no requieren una clave de Gemini.

Desde el entorno de desarrollo, comprueba la receta y vuelve a lanzar la imagen para probarla:

```bash
python -B verificar_dockerfile.py
python -B verificar_imagen.py laboratorio-api:0.1
```

La imagen instala solo las dependencias de ejecución de la API desde `requirements.txt`. El archivo `requirements-dev.txt` añade las dependencias de pruebas y las prácticas de los módulos anteriores.

## Configuración

Para la composición del Bloque 38, los valores de ejemplo están en `.env.example`. Arranca con los valores predeterminados o, si quieres cambiar alguno, copia el ejemplo a `.env` cuando ese archivo todavía no exista. En Linux o WSL usa `cp -n .env.example .env`. En PowerShell usa `if (-not (Test-Path .env)) { Copy-Item .env.example .env }`.

- `API_PORT` (configuración) es el puerto de la API en tu equipo. El valor predeterminado es 8000.
- `INTERFAZ_PORT` (configuración) es el puerto de la interfaz en tu equipo. El valor predeterminado es 8080.
- `GEMINI_API_KEY` (secreto) es la credencial de los ejercicios con Gemini del Módulo 2. Déjala vacía para el ensayo con Compose.

`.env` queda fuera de Git y de los contextos de construcción. Compose fija `API_URL` (configuración) a `http://api:8000` para la comunicación interna. Cambiar el puerto publicado de la API no requiere cambiar esa dirección.

Docker usa Python 3.14.4 en ambas imágenes. El entorno de desarrollo del laboratorio se verificó con Python 3.14.7 en Windows.

## Cómo arrancar

Desde la raíz del repositorio:

```bash
docker compose up -d --build --wait
```

Con los puertos predeterminados, la interfaz queda en `http://127.0.0.1:8080` y la documentación de la API en `http://127.0.0.1:8000/docs`. La API también expone `http://127.0.0.1:8000/salud`. La interfaz espera la comprobación de salud de la API antes de arrancar.

## Cómo comprobar que funciona

Ejecuta `docker compose ps`. Los servicios `api` e `interfaz` deben mostrar `healthy`. Abre la interfaz, envía la pregunta de ejemplo sobre los intentos del cliente REST y comprueba que muestre «hasta tres intentos» y la fuente `src/cliente.py`.

Con el entorno de `requirements-dev.txt` activo, puedes ejecutar las comprobaciones por separado:

```bash
python -B verificar_dockerfile.py
python -B verificar_dockerfile.py interfaz/Dockerfile
python -B buscar_secretos.py
python -B verificar_entrega.py
```

Los dos Dockerfiles deben pasar 7 de 7 reglas. La comprobación de secretos debe pasar 5 de 5 y la de entrega, 7 de 7. Para probar el arranque, los diez casos HTTP y el apagado en un proyecto de prueba, detén primero la composición anterior para liberar los puertos y ejecuta `python -B verificar_stack.py`. Este verificador usa `.env.example`, espera 7 de 7 comprobaciones y retira sus propios contenedores y red al finalizar.

Los resultados de la revisión del despliegue están en `docs/verificacion_cruzada.md`.

## Cómo detener

```bash
docker compose down
```

`docker compose ps -a` debe quedar sin contenedores del proyecto.

## Problemas frecuentes

- **Puerto en uso.** Detén el proceso que lo ocupa o asigna un valor libre a `API_PORT` o `INTERFAZ_PORT` en `.env`.
- **La interfaz devuelve HTTP 502.** Comprueba el estado y los registros con `docker compose ps` y `docker compose logs api interfaz`. La interfaz accede a la API por el nombre del servicio.
- **Falla la descarga durante la construcción.** Comprueba el acceso de Docker a Docker Hub y PyPI y vuelve a ejecutar `docker compose build`.

## Pruebas

Con el entorno de desarrollo activo, ejecuta las pruebas locales y comprueba sus contratos:

```bash
python -B -m pytest -q
python -B verificar_parciales.py
python -B verificar_defectos.py
python -B verificar_mitigaciones.py
python -B verificar_riesgos.py
python -B verificar_readme.py
```

Con ambos servicios del laboratorio levantados puedes ejecutar las comprobaciones HTTP:

```bash
python -B verificar_ejecucion.py
python -B ejecutar_matriz.py
python -B verificar_matriz.py
```

Con los puertos libres, `python -B probar_en_frio.py .` prepara un clon temporal del commit local, comprueba los archivos y el README, ejecuta las pruebas y levanta la composición en ese clon.

## Decisiones técnicas

- **D-01.** FastAPI publica el contrato HTTP y la validación. La cadena se mantiene en `servicio/cadena.py` y se prueba por componente.
- **D-02.** Compose inicia la interfaz después de la API y conecta los dos servicios por una red interna.
- **D-03.** El catálogo de ensayo y la generación simulada permiten repetir las pruebas con los mismos datos.
- **D-04.** La cadena verifica el respaldo literal de los extractos antes de construir las citas.
- **D-05.** La referencia de la API se genera desde OpenAPI y ejemplos ejecutados.

[Decisiones de arquitectura](docs/decisiones.md) · [Referencia de la API](docs/api.md)

## Limitaciones conocidas

- **LIM-01 y LIM-04.** La cadena solo admite textos literales de fuentes revisadas.
- **LIM-02 y LIM-05.** El catálogo de ensayo tiene cobertura acotada. Las preguntas fuera de alcance y las paráfrasis sin variante registrada reciben una abstención.
- **LIM-03.** La actualización de los textos autorizados requiere contrastarlos con sus archivos fuente.

El despliegue con Compose usa generación simulada. Consulta la documentación del Gate 2 para la búsqueda vectorial y la supervisión del prompt. [Limitaciones y riesgos asociados](docs/limitaciones.md)

## Uso

Esta sección conserva la práctica inicial de conexión con Gemini.
El ejecutable integrado del Gate 2 se describe en la sección anterior.

Desde la raíz del repositorio, con el entorno virtual activo
y la credencial configurada en `.env`, ejecutar:

```powershell
python -m src.main
```

El programa envía la pregunta de ejemplo definida en `src/main.py`
y muestra el texto generado, el consumo de tokens y una estimación
a tarifas de pago. Esta estimación no representa necesariamente
un cargo: depende del nivel de servicio utilizado.

Las funciones reutilizables se encuentran en `src/consumir_gemini.py`.
La respuesta y su consumo pueden variar entre ejecuciones.

### Cliente modular con reintentos

Para ejecutar el cliente que clasifica errores y reintenta
ante fallos considerados temporales:

```powershell
python -m src.cliente
```

Realiza una consulta real a Gemini y muestra el texto generado.
Permite hasta tres intentos, con esperas exponenciales y una
pequeña variación aleatoria (jitter), limitadas a 30 segundos
por pausa. Los errores de entrada y los estados
HTTP 401 y 403 se comunican sin reintentar.

Cada respuesta recibida con datos de consumo permite calcular
y mostrar un costo de referencia, acumulado durante el proceso
actual. El acumulado se reinicia al ejecutar nuevamente el
programa. Se utilizan tarifas de referencia del laboratorio
fechadas el 16-10-2026; el importe no representa necesariamente
un cargo real.

Para utilizarlo desde otro módulo:

```python
from src.cliente import consultar_modelo

respuesta = consultar_modelo("¿Cuál es la capital de Chile?")
```
Para comprobar el cliente con respuestas simuladas, desde
la raíz del repositorio y con el entorno virtual activo:

```powershell
python -m tests.comprobar_cliente
```

Esta comprobación verifica éxito inmediato, recuperación,
agotamiento de intentos, estados HTTP 401 y 403 y rechazo
de preguntas inválidas. Muestra el resultado de cada escenario
y la cantidad de peticiones realizadas, sin conectarse a Gemini.

### Cadena de reclamos con LangChain

Desde la raíz del repositorio, con el entorno virtual activo,
las dependencias instaladas y la credencial configurada:

```powershell
python -m src.cadena_reclamos
```

Utiliza el mensaje ficticio definido en el módulo y realiza tres
consultas a `gemini-3.5-flash-lite`: análisis, planificación y redacción.
Muestra únicamente el borrador final en la terminal.

`construir_cadena(modelo)` devuelve la cadena sin ejecutarla.
La entrada es un diccionario con la clave `mensaje`; la salida
es texto. El mensaje original se conserva mediante
`RunnablePassthrough.assign` para utilizarlo también en la redacción.

El ejemplo configura un timeout de 30 segundos por solicitud
y desactiva los reintentos automáticos. Esta cadena no utiliza
los reintentos ni el registro de costos de `src/cliente.py`.

No envía mensajes ni registra reclamos en un sistema de atención.
El resultado requiere revisión humana: puede omitir detalles
o introducir afirmaciones y compromisos sin respaldo.
Las respuestas pueden variar.

La ejecución y su revisión están documentadas en el índice
de documentación y evidencias.

### Atención de mensajes con enrutamiento condicional

Desde la raíz del repositorio, con el entorno virtual activo,
las dependencias instaladas y la credencial configurada:

```powershell
python -m src.enrutamiento
```

Ejecuta cuatro mensajes ficticios mediante el modelo
`gemini-3.5-flash-lite`. Clasifica cada mensaje, normaliza la etiqueta
y selecciona un tratamiento para pregunta, queja o sugerencia.
Las etiquetas restantes utilizan una ruta fija de aclaración.

La ruta de quejas reutiliza `src/cadena_reclamos.py`.

El programa muestra el mensaje, la categoría esperada,
la etiqueta normalizada, su coincidencia y la respuesta.
La categoría esperada no se envía al modelo.

`construir_flujo_atencion(modelo)` recibe el modelo y devuelve
el flujo sin ejecutarlo. El flujo acepta un diccionario con
la clave `mensaje` y devuelve `mensaje`, `categoria` y `respuesta`.
`categoria` conserva la etiqueta normalizada, incluso si no es
reconocida.

Para ejecutarlo con protección general se utiliza
`procesar_mensaje_seguro(flujo, mensaje)`. La ruta de quejas tiene
un respaldo propio con `with_fallbacks`: registra el fallo y devuelve
un mensaje fijo, conservando la categoría `queja`.

Si una excepción llega al manejador general, este registra
el error y su traceback, y devuelve las mismas tres claves,
con `categoria: None` y una respuesta controlada.
La ruta desconocida atiende etiquetas no reconocidas;
no sustituye al manejo de excepciones.

Los registros se muestran en la consola; no se guardan en un archivo.
La validación de la credencial y la construcción del modelo ocurren
antes de la ejecución protegida.

Una ejecución exitosa requiere dos invocaciones al modelo para
una pregunta o sugerencia, cuatro para una queja y una para
una entrada enviada a la ruta desconocida. Los cuatro casos
prevén nueve invocaciones si reciben las categorías esperadas.

Configura un timeout de 30 segundos por solicitud y desactiva
los reintentos automáticos. No incorpora el registro de costos
ni los reintentos de `src/cliente.py`.

Muestra borradores en la terminal, sin enviar mensajes ni ejecutar
gestiones de atención. Las respuestas pueden variar y requieren
revisión humana. Una respuesta incorrecta sin excepción no activa
automáticamente el respaldo.

La ejecución, las pruebas y sus límites están disponibles en el índice
de documentación y evidencias.

### Agente con herramientas

Desde la raíz del repositorio, con el entorno virtual activo,
las dependencias instaladas y la credencial configurada:

```powershell
python -m src.agente_con_herramientas
```

Ejecuta cuatro casos: stock, pedido, una consulta combinada y un saludo.
Para ejecutar solamente uno:

```powershell
python -m src.agente_con_herramientas pedido
```

También se aceptan `stock`, `combinado` y `saludo`.
Estos comandos consultan Gemini y consumen cuota.

El agente elige entre dos herramientas con datos locales ficticios.
Muestra herramientas utilizadas, argumentos, observaciones y respuesta
final. No modifica inventario ni realiza gestiones sobre pedidos.

La construcción reutilizable está en `src/agente_con_herramientas.py`
y las herramientas en `src/herramientas_tienda.py`.
La verificación manual y sus límites están disponibles en el índice
de documentación y evidencias.

### Agente con memoria de conversación

Desde la raíz del repositorio, con el entorno virtual activo
y las dependencias instaladas:

```powershell
python -m src.agente_con_memoria
```

Muestra el modo de preparación y no realiza consultas.

Con la credencial configurada, para ejecutar la demostración:

```powershell
python -m src.agente_con_memoria --ejecutar
```

Realiza dos turnos en una conversación y uno en otra independiente.
Muestra herramientas, argumentos, observaciones, respuestas y mensajes
guardados. Consulta Gemini y consume cuota.

La construcción reutilizable está en `src/agente_con_memoria.py`.
La herramienta de pedidos con argumentos validados mediante Pydantic
está en `src/herramientas_pedidos.py`; también se reutiliza
la herramienta de stock.

Utiliza `create_agent`, `InMemorySaver` y conversaciones identificadas
mediante `thread_id`. El estado se conserva durante la ejecución
del proceso y no se guarda entre reinicios. El historial puede aumentar
el consumo de tokens en turnos posteriores.

Se adaptó la guía a la API recomendada y actualizada debido
a la deprecación de `InMemoryChatMessageHistory`. La práctica original
se conserva como referencia y el agente del Bloque 21 mantiene
su implementación.

Para explorar la memoria con respuestas simuladas, sin consultar Gemini:

```powershell
python -m laboratorio.practicas.modulo_02.unidad_2_4.bloque_22.practica_memoria_actual
```

La evaluación real, las pruebas y los límites están documentados
en el índice de documentación y evidencias.

### Agente con supervisión humana y trazas

Desde la raíz, con el entorno virtual activo y las dependencias instaladas:

```powershell
python -m src.agente_supervisado
```

Muestra el modo de preparación, sin consultar Gemini.

Con la credencial configurada, ejecutar por separado:

```powershell
python -m src.agente_supervisado --ejecutar --caso stock
python -m src.agente_supervisado --ejecutar --caso reembolso
```

El primer caso consulta existencias ficticias. El segundo solicita
aprobación humana para simular un reembolso en pesos enteros;
no mueve dinero. Ambos consultan Gemini y consumen cuota.

La aprobación dispone de 30 segundos. En Windows se pulsa `s` o `n`
sin Enter; en Linux/macOS se confirma con Enter.
La ejecución fue comprobada en Windows; los otros sistemas
están pendientes de comprobación.

Cada comando inicia una conversación nueva. Las interacciones
completadas se añaden a
`docs/modulo_02/unidad_2_4/bloque_23/trazas_agente.jsonl`
y las decisiones a `aprobaciones.jsonl` dentro de la misma carpeta.

Para revisar repeticiones consecutivas sin consultar Gemini:

```powershell
python -c "from pathlib import Path; from src.trazas_agente import revisar_trazas; revisar_trazas(Path('docs/modulo_02/unidad_2_4/bloque_23/trazas_agente.jsonl'))"
```

Los límites de autonomía, la evaluación y las restricciones del registro
están disponibles en el índice de documentación y evidencias.

### Indexación del corpus para RAG

Desde la raíz del repositorio, con el entorno virtual activo y las
dependencias instaladas:

```powershell
python -m src.indexar_corpus
python -m src.indexar_corpus --ejecutar
python -m src.indexar_corpus --verificar
```

El primer comando muestra la colección y el número de fragmentos.
`--ejecutar` requiere `GEMINI_API_KEY` y envía los fragmentos pendientes
a Gemini para generar sus embeddings. `--verificar` lee los vectores
guardados en `vectorstore/` sin recalcularlos.

El índice se genera localmente y está excluido de Git.

### Recuperación semántica y respuestas con citas

Requiere el índice del corpus creado en el paso anterior,
las dependencias instaladas y `GEMINI_API_KEY` configurada.

Desde la raíz, con el entorno virtual activo:

```powershell
python -m src.recuperacion "¿Qué hace el programa cuando la conexión tarda demasiado?"
```

Recupera tres fragmentos del índice y muestra el prompt numerado
y su mapa de fuentes. `--k` permite cambiar la cantidad solicitada.

Para generar también una respuesta:

```powershell
python -m src.recuperacion "¿Qué hace el programa cuando la conexión tarda demasiado?" --responder
```

La recuperación consulta el modelo de embeddings.
`--responder` añade una llamada de generación y muestra las fuentes
citadas. Estos comandos consumen cuota.

El lector admite citas individuales y agrupadas.
La evidencia y sus límites están disponibles en el índice
de documentación.

### Evaluación de la recuperación

Evalúa doce preguntas con fragmentos relevantes etiquetados previamente,
mediante precisión, recall y F1.

Desde la raíz, con el entorno virtual activo y las dependencias instaladas,
puedes comprobar la preparación sin consultar Gemini:

```powershell
python -m src.casos_recuperacion
python -m src.evaluar_recuperacion
```

La evaluación real requiere `GEMINI_API_KEY` y el índice del corpus creado:

```powershell
python -m src.evaluar_recuperacion --ejecutar --k 3
```

`--k` controla la cantidad de fragmentos solicitados por pregunta.
La ejecución consulta el modelo de embeddings y consume cuota.
No vuelve a indexar el corpus ni genera respuestas finales.

Al completar cada corrida se guardan archivos JSON y TXT nuevos, con fecha,
configuración, resultados y promedios, en
`docs/modulo_02/unidad_2_5/bloque_27/`. El JSON también conserva los
identificadores relevantes y recuperados.

Los registros anteriores se conservan. El guardado se realiza al finalizar
el lote; no se reanudan automáticamente ejecuciones interrumpidas.

Si cambia el corpus o su fragmentación, deben revisarse las etiquetas,
actualizarse los valores de fragmentación registrados por el evaluador
e indexarse el corpus correspondiente.

La comparación entre `k=3` y `k=5`, sus registros y sus límites están
documentados en el [informe de evaluación de la recuperación](docs/modulo_02/unidad_2_5/bloque_27/EVALUACION_RECUPERACION.md).

### Latencia y consumo del flujo RAG

Desde la raíz, con el entorno virtual activo y las dependencias instaladas,
para comprobar la preparación sin consultar Gemini:

```powershell
python -m src.registro_rag --caso R01 --k 3
```

Con el índice del corpus creado y `GEMINI_API_KEY` configurada,
para medir una consulta real:

```powershell
python -m src.registro_rag --ejecutar --caso R01 --k 3
```

`--caso` selecciona una pregunta del catálogo de evaluación.
`--k` controla los fragmentos solicitados, hasta la cantidad disponible.

La ejecución mide por separado el embedding, la búsqueda vectorial y
la generación. Consulta Gemini y consume cuota. El tiempo total medido
incluye el armado del prompt; la preparación de componentes y la escritura
del registro quedan fuera.

Cada consulta completada añade una línea a
`docs/modulo_02/unidad_2_5/bloque_28/registros_latencia_costo.jsonl`.
Conserva tiempos, tokens informados, prompt, respuesta, fuentes,
identificadores y configuración.

Para analizar los registros incluidos, sin nuevas consultas ni modificar
el archivo:

```powershell
python -m src.resumir_registro_rag
```

El lector también admite una ruta alternativa como argumento.
Estima únicamente el costo de generación con las tarifas de referencia
fechadas en su configuración. El costo de embeddings no está calculado
y los importes no representan necesariamente cargos reales.

Las mediciones, la comparación de k y sus límites están en el
[informe de latencia y costo de generación](docs/modulo_02/unidad_2_5/bloque_28/LATENCIA_Y_COSTO_RAG.md).

### Dataset para personalización

Para construir y validar localmente el dataset de clasificación:

```powershell
python -m src.dataset_tuning
```

Incluye 16 mensajes ficticios, cuatro por categoría: queja, sugerencia,
pregunta y desconocida. Comprueba entradas, duplicados, salidas JSON
y cobertura de categorías.

La ejecución no requiere credenciales, no consulta Gemini ni entrena
un modelo. La salida JSON propuesta pertenece al ejercicio y todavía
no está integrada en el enrutador existente.

Las prácticas, los criterios y los límites del entrenamiento están en
[Dataset validado para personalización](docs/modulo_02/unidad_2_6/bloque_29/DATASET_PERSONALIZACION.md).

### Evaluación del clasificador y decisión de personalización

Para comprobar la preparación de los veinte casos sin consultas:

```powershell
python -m src.evaluar_clasificacion
```

Con `GEMINI_API_KEY` configurada, para consultar los casos pendientes:

```powershell
python -m src.evaluar_clasificacion --ejecutar
```

La ejecución consulta Gemini y consume cuota. Guarda la respuesta original,
la etiqueta normalizada, el cumplimiento de formato y la categoría esperada
en `docs/modulo_02/unidad_2_6/bloque_30/evaluacion_clasificacion.json`.

El mismo comando permite reanudar omitiendo respuestas guardadas.
Si cambian los casos o la configuración, utiliza otro archivo mediante
`--registro`. Ante un error de cuota, el lote se detiene; revisa el error
antes de reanudar.

La muestra incluida obtuvo veinte categorías correctas y cero
incumplimientos de formato. La decisión actual mantiene las instrucciones
y la normalización del clasificador, y pospone el entrenamiento.

Consulta la [decisión fundamentada](docs/modulo_02/unidad_2_6/bloque_30/decision_personalizacion.md)
y el [apunte de estudio y reproducción](docs/modulo_02/unidad_2_6/bloque_30/ESTUDIO_PERSONALIZACION.md).

### Logging y filtrado del contexto RAG

Para comprobar la preparación de la demostración local:

```powershell
python -m laboratorio.practicas.modulo_02.unidad_2_7.bloque_31.practica_flujo_rag_instrumentado
```

Para ejecutar dos consultas simuladas y guardar sus eventos:

```powershell
python -m laboratorio.practicas.modulo_02.unidad_2_7.bloque_31.practica_flujo_rag_instrumentado --guardar
```

La demostración utiliza fragmentos del corpus y respuestas preparadas,
sin consultar APIs. Añade eventos a
`docs/modulo_02/unidad_2_7/bloque_31/trazas_rag_simuladas.jsonl`.
Repetir `--guardar` añade otras dos trazas; `--registro` permite otra ruta.

El flujo instrumentado combina identificadores por consulta,
eventos JSON, consumo informado, filtrado de patrones,
roles separados y contexto delimitado.

La evidencia incluida contiene 17 eventos de dos consultas simuladas.
Los límites del filtro, la política de registro y la reproducción están en
[Logging y mitigación de inyección de prompt](docs/modulo_02/unidad_2_7/bloque_31/LOGGING_Y_MITIGACION_RAG.md).

### Versionado de prompts y matriz de riesgos

Para consultar las versiones registradas y la matriz del laboratorio:

```powershell
python -m src.registro_prompts
python -m src.matriz_riesgos
```

Para revisar una propuesta y aprobarla o rechazarla por consola:

```powershell
python -m src.grafo_supervision
```

Esta demostración independiente selecciona una versión en el estado local
de la solicitud y utiliza memoria durante el proceso. No modifica
la instrucción de otros ejecutables. El servicio integrado del
[Gate 2](#servicio-rag-integrado-gate-2) utiliza su propia aprobación
persistida en SQLite y sí incorpora el texto aprobado a la consulta.

Los comandos no consultan APIs. Las versiones, su procedencia de validación,
la persistencia SQLite comprobada y los cinco riesgos se documentan en
[Versionado, supervisión y matriz de riesgos](docs/modulo_02/unidad_2_7/bloque_32/VERSIONADO_SUPERVISION_Y_RIESGOS.md).

### Procesamiento y evaluación de texto

`src/pipeline_texto.py` contiene las funciones de limpieza,
tokenización, conteo de palabras y coincidencia léxica.

`src/metricas_texto.py` calcula coincidencias conservando las
repeticiones, precisión, cobertura, F1 y promedios por caso.
Precisión divide las coincidencias entre los tokens de respuesta;
cobertura, entre los de referencia. F1 combina ambas mediante su
media armónica. Si cualquiera de los textos procesados queda vacío,
las tres métricas devuelven 0.0.

Para evaluar tres respuestas reales de Gemini, desde la raíz
del repositorio, con el entorno activo y la credencial configurada:

```powershell
python -m src.evaluar_texto
```

Las consultas y referencias del grupo original se definen en
`CASOS_ORIGINALES`, dentro de `src/casos_evaluacion.py`.
`src/evaluar_texto.py` utiliza esos tres casos, conserva la respuesta
original y compara la coincidencia antes y después de procesar
ambos textos.

Esta ejecución realiza tres consultas reales y consume cuota.
Los reintentos pueden añadir peticiones. Las respuestas y los
porcentajes pueden variar entre ejecuciones.

La referencia actual de C01 es `el cielo es azul`, coherente con
la instrucción de responder en minúsculas y sin puntuación.

Las evidencias de los Bloques 15 y 16 conservan la referencia
utilizada entonces: `El cielo es azul.`. Para la respuesta
`el cielo es azul`, aquella referencia produce una coincidencia
cruda de 50 %, mientras que la actual produce 100 %.
La coincidencia procesada y el F1 son 100 % en ambos casos.

Los registros históricos conservan sus datos originales;
no se actualizan al modificar el catálogo.

La evaluación también calcula precisión, cobertura y F1, y guarda
un registro JSON nuevo en `docs/modulo_02/unidad_2_2/bloque_16`, con fecha y hora en el
nombre. Crea la carpeta si no existe y conserva registros anteriores.
El archivo incluye consultas, referencias, respuestas completas,
métricas, configuración y errores registrados.

Para resumir un registro guardado, sin consultar la API ni modificarlo:

```powershell
python -m src.resumir_evaluacion "docs/modulo_02/unidad_2_2/bloque_16/resultados_metricas_20261027_202048_949209.json"
```

El comando muestra los promedios y ordena los casos por F1 ascendente.
Para analizar otra ejecución, sustituye la ruta por la de su registro.
El resumen local no requiere una credencial de Gemini.

Estas métricas miden coincidencia léxica, no calidad semántica ni
veracidad. Un F1 alto no garantiza una respuesta correcta.

Los porcentajes de coincidencia cruda y procesada utilizan:

palabras únicas compartidas / palabras únicas de la referencia

Si la referencia queda vacía, esta coincidencia devuelve 0.0.
Esta medida de palabras únicas no evalúa significado, orden ni
veracidad, y no penaliza palabras adicionales.
Un 100 % no garantiza que la respuesta sea correcta.

La limpieza convierte a minúsculas, elimina caracteres distintos
de los alfanuméricos, guion bajo y espacios en blanco, y normaliza
los espacios. Puede unir fragmentos separados por puntuación.

Los tokens de este pipeline son unidades separadas por espacios
en blanco; no equivalen necesariamente a los tokens contabilizados
por la API.

Para probar el procesamiento local desde la terminal, en la raíz
del repositorio y con el entorno virtual activo:

```powershell
python -c "from src.pipeline_texto import procesar_texto; print(procesar_texto('El Cielo, es AZUL!'))"
```

Salida esperada:

```text
['el', 'cielo', 'es', 'azul']
```

Este comando no consulta Gemini ni requiere credenciales.

La estructura adapta los ejemplos del curso: los módulos están
en `src`, las pruebas en `tests` y los comandos se ejecutan desde
la raíz del repositorio.

### Evaluación de un lote de veinte casos

El catálogo completo se define en `src/casos_evaluacion.py`.
Incluye preguntas, referencias y aspectos esperados para orientar
la revisión humana.

Desde la raíz del repositorio, con el entorno virtual activo,
para comprobar el modo de preparación:

```powershell
python -m src.evaluar_lote
```

Este comando muestra los casos preparados y la ruta del registro,
sin consultar Gemini ni crear archivos.

Para ejecutar el lote, con la credencial configurada:

```powershell
python -m src.evaluar_lote --ejecutar
```

Una evaluación nueva realiza veinte consultas previstas.
Los reintentos del cliente pueden añadir peticiones.
Se introducen cinco segundos entre casos y se guarda el progreso
en `docs/modulo_02/unidad_2_2/bloque_17/resultados_metricas.json`.

Si falla un caso, el lote guarda el avance y se detiene.
Después de resolver la causa, el mismo comando continúa únicamente
con los casos pendientes. Si ya hay veinte resultados completados,
no repite las consultas.

El archivo conserva el catálogo, las instrucciones, las respuestas,
las referencias, los criterios, las fechas y las métricas.
Los errores registrados corresponden a los casos actualmente fallidos.

Para iniciar otra evaluación independiente, utiliza `--registro`
seguido de la ruta de un archivo nuevo.

Ejemplo opcional, que realiza nuevas consultas y consume cuota:

```powershell
python -m src.evaluar_lote --ejecutar --registro "docs/modulo_02/unidad_2_2/bloque_17/resultados_metricas_otra_ejecucion.json"
```

Para reanudar esa evaluación, repite el comando con la misma ruta.
Si cambian el catálogo o la instrucción, el programa rechaza
continuar el registro existente.

El repositorio incluye un lote ya completado. Ejecutar el comando
sobre ese registro no genera respuestas nuevas.

Para resumir el lote guardado sin consultar la API:

```powershell
python -m src.resumir_evaluacion "docs/modulo_02/unidad_2_2/bloque_17/resultados_metricas.json"
```

La revisión humana y los límites observados están disponibles
en el índice de documentación y evidencias.

## Pruebas locales del módulo

Desde la raíz del repositorio y con el entorno virtual activo:

```powershell
python -m tests.comprobar_extraccion
python -m tests.comprobar_json_invalido
python -m tests.comprobar_timeout
```

Estas pruebas comprueban extracción y manejo de fallos preparados
o simulados; no envían peticiones a Gemini. La ejecución indicada
en «Uso» comprueba la conexión real.

## Pruebas unitarias

Desde la raíz del repositorio, con el entorno virtual activo
y las dependencias instaladas, para ejecutar todas las pruebas:

```powershell
python -m pytest tests -v
```

Para ejecutar únicamente las pruebas del cliente:

```powershell
python -m pytest tests/test_cliente.py -v
```

Para ejecutar únicamente las pruebas del pipeline:

```powershell
python -m pytest tests/test_pipeline_texto.py -v
```

Para ejecutar únicamente las pruebas de las métricas:

```powershell
python -m pytest tests/test_metricas_texto.py -v
```

Comprueban coincidencias con repeticiones, cálculo de métricas,
entradas vacías, ausencia de coincidencias y promedios por caso.

Para ejecutar únicamente las pruebas del lote:

```powershell
python -m pytest tests/test_evaluar_lote.py -v
```

Comprueban el guardado, la conservación del avance, la reanudación
sin repetir resultados y el rechazo de cambios de catálogo o
instrucción. Simulan las respuestas del modelo y las esperas.

Para ejecutar únicamente la prueba de la cadena de reclamos:

```powershell
python -m pytest tests/test_cadena_reclamos.py -v
```

Comprueba tres llamadas simuladas, el paso del análisis y del plan,
la conservación del mensaje original y la salida final.
No consulta Gemini ni evalúa la calidad de sus respuestas.

Para ejecutar únicamente las pruebas de enrutamiento:

```powershell
python -m pytest tests/test_enrutamiento.py -v
```

Comprueban selección de una sola ruta, etiquetas desconocidas,
normalización e integración del flujo. También verifican el respaldo
de quejas, la protección general ante fallos de clasificación y de
otras rutas, los registros de diagnóstico y la conservación del
formato de salida. Los mensajes vacíos o ambiguos se prueban con
una clasificación simulada. No consultan Gemini.

Para ejecutar únicamente las pruebas del agente con memoria:

```powershell
python -m pytest tests/test_agente_con_memoria.py -v
```

Comprueban argumentos de la herramienta, pedidos inexistentes,
conservación del historial y separación de sesiones mediante
respuestas simuladas. No consultan Gemini.

Para ejecutar únicamente las pruebas del agente supervisado:

```powershell
python -m pytest tests/test_agente_supervisado.py -v
```

Comprueban aprobación y rechazo, montos inválidos, registro de decisiones,
fallos de escritura e integración y extracción de acciones.
Utilizan respuestas simuladas y archivos temporales, sin consultar Gemini.

Para comprobar el lector de citas:

```powershell
python -m pytest tests/test_recuperacion.py -v
```

Comprueba referencias individuales, agrupadas, repetidas,
con espacios y fuera del contexto, además de respuestas sin citas.
Los seis casos se ejecutan localmente.

Para comprobar las métricas y la evaluación de la recuperación:

```powershell
python -m pytest tests/test_metricas_recuperacion.py tests/test_evaluar_recuperacion.py -v
```

Las diez pruebas utilizan datos preparados y un recuperador simulado,
sin consultar Gemini. Comprueban métricas, casos vacíos, identificadores
repetidos, coordinación, promedios y valores de k inválidos.

Para comprobar la instrumentación, el guardado y el lector de registros RAG:

```powershell
python -m pytest tests/test_registro_rag.py tests/test_resumir_registro_rag.py -v
```

Las 25 pruebas utilizan componentes simulados y archivos temporales.
Comprueban tiempos, consumo, fallos, preparación sin consultas,
conservación del JSONL y cálculo del costo de referencia.
No consultan Gemini ni modifican el registro real.

Para comprobar la construcción y validación del dataset de personalización:

```powershell
python -m pytest tests/test_dataset_tuning.py -v
```

Las 18 pruebas se ejecutan localmente. Comprueban entradas y salidas
inválidas, duplicados, cantidad mínima y cobertura de categorías.
No entrenan ni evalúan un modelo personalizado.

Para comprobar el método de decisión y el evaluador del clasificador:

```powershell
python -m pytest tests/test_decision_personalizacion.py tests/test_evaluar_clasificacion.py -v
```

Las 30 pruebas comprueban puntajes, empates, entradas inválidas,
formato, clasificación, guardado y reanudación mediante simulaciones
y archivos temporales. No consultan Gemini.

Para comprobar el filtrado del contexto y la instrumentación RAG:

```powershell
python -m pytest tests/test_seguridad_rag.py tests/test_logging_rag.py -v
```

Las 34 pruebas utilizan datos locales, simulaciones y archivos temporales.
Comprueban mensajes, citas, eventos JSON, consumo, errores,
restauración del contexto y persistencia, sin consultar APIs.

Para comprobar el registro de versiones, la supervisión y los riesgos:

```powershell
python -m pytest tests/test_registro_prompts.py tests/test_grafo_supervision.py tests/test_matriz_riesgos.py -v
```

Las 52 pruebas comprueban copias independientes, huellas, decisiones,
bloqueos, recuperación desde SQLite y clasificación de riesgos.
Utilizan datos locales y archivos temporales, sin consultar APIs.

En el entorno probado aparecen advertencias de deprecación
de `google-genai`, relacionadas con `_UnionGenericAlias`,
y de Chroma, relacionadas con `asyncio.iscoroutinefunction`.
Las pruebas verificadas terminan correctamente.

Las pruebas del cliente comprueban estados HTTP, reintentos,
costos y coordinación mediante respuestas simuladas.

El jitter hace variables las esperas reales del cliente.
Las pruebas de reintento verifican la cantidad de intentos
y pausas solicitadas, sin exigir un valor aleatorio exacto.
Sustituyen `time.sleep`, por lo que no esperan realmente.

La fixture aísla el acumulado de costos entre casos.

Las pruebas del pipeline comprueban normalización, entradas
inválidas, texto vacío, conteos y coincidencia léxica.

Estas pruebas no consultan Gemini ni requieren una credencial
válida. Cada caso debe aparecer como `PASSED`.

## Comprobación

Con el entorno activo:

```sh
python -c "import sys; print(sys.executable); print('Entorno virtual:', sys.prefix != sys.base_prefix)"
python -m pip check
python -c "import requests; from google import genai; from dotenv import load_dotenv; print('Importaciones OK')"
```

El ejecutable debe pertenecer al entorno creado. Se esperan `Entorno virtual: True`, `No broken requirements found.` e `Importaciones OK`.

Estas comprobaciones no requieren credenciales ni envían solicitudes al proveedor. `python-dotenv` es el paquete instalado, `dotenv` el módulo importado y `load_dotenv` una de sus funciones.

## Banco de prompts

Desde la raíz del repositorio, con el entorno activo
y la credencial configurada:

```powershell
python -m prompts.test_consistencia
```

Realiza nueve consultas reales y actualiza
`prompts/registro_resultados.json`.

Para probar solamente el resumen:

```powershell
python -m prompts.test_consistencia resumir_mensaje
```

Realiza tres consultas y actualiza
`prompts/registro_resultados_parcial.json`.

Estas ejecuciones modifican los registros guardados.
Los resultados pueden variar entre pruebas.

## Comprobación de seguridad

Desde la raíz del repositorio:

```powershell
git ls-files -- .env .env.example requirements.txt
git check-ignore -v -- .env venv/Scripts/python.exe
git --no-pager log --all --oneline -- .env
git status -sb
```

Deben aparecer `.env.example` y `requirements.txt` como
versionados, pero no `.env`. Las reglas de exclusión deben
cubrir `.env` y `venv`. La consulta del historial de `.env`
no debe devolver commits.

Si se parte de una copia limpia, la instalación y la ejecución
de `python -m src.main` deben mantener limpio el estado de Git.

Reejecutar el banco de prompts puede modificar sus registros.
Ejecutar `python -m src.evaluar_texto` crea un registro nuevo
en `docs/modulo_02/unidad_2_2/bloque_16`, que aparecerá como archivo sin seguimiento
hasta incorporarlo a Git.

Ejecutar `python -m src.evaluar_lote --ejecutar` puede crear o
actualizar el registro del lote en `docs/modulo_02/unidad_2_2/bloque_17`, por lo que
pueden aparecer cambios esperados en Git.

Ejecutar `python -m src.resumir_evaluacion` solamente lee
el registro seleccionado y muestra su análisis.

Ejecutar `python -m src.registro_rag --ejecutar` añade un registro de
evidencia al JSONL del bloque 28, por lo que puede generar cambios
esperados en Git. `python -m src.resumir_registro_rag` solamente lee
el archivo seleccionado.

Ejecutar `python -m src.evaluar_clasificacion --ejecutar` puede crear
o actualizar el registro del bloque 30, por lo que pueden aparecer
cambios esperados en Git. Sin `--ejecutar`, solo muestra la preparación.

La demostración instrumentada del bloque 31 con `--guardar` añade
eventos al JSONL de evidencias y puede producir cambios esperados en Git.
Sin ese argumento, solamente muestra la preparación.

## Estructura

| Ruta | Contenido |
| --- | --- |
| `src/` | Módulos de la aplicación y programa principal |
| `laboratorio/practicas/` | Ejercicios y versiones didácticas organizados por módulo, unidad y bloque |
| `tests/` | Pruebas unitarias y scripts de comprobación local |
| `prompts/` | Banco de prompts, validación y registros de resultados |
| `docs/` | Documentación y evidencias organizadas por módulo, unidad y bloque, además de documentos generales |
| `requirements.txt` | Paquetes y versiones del entorno |
| `.env.example` | Plantilla de configuración sin credenciales reales |

Las prácticas se conservan en `laboratorio/practicas`, separadas
de los módulos de la aplicación. Sus carpetas identifican el módulo,
la unidad y el bloque del curso.

Se ejecutan desde la raíz del repositorio, con el entorno virtual
activo, mediante `python -m`. Por ejemplo, esta práctica local
interpreta un JSON sin consultar Gemini:

```powershell
python -m laboratorio.practicas.modulo_01.unidad_1_3.bloque_05.practica_json
```

Otras prácticas sí realizan consultas reales o ensayos de varias
peticiones; debe revisarse su contenido antes de ejecutarlas.

El entorno `venv/` y la configuración local `.env` están excluidos de Git. Cada instalación debe crear su propio entorno; las credenciales no se publican.

## Documentación y evidencias

[Consultar el índice de documentación y evidencias](docs/INDICE_README.md).
