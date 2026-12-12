# Decisiones de arquitectura

## D-01 · Contrato HTTP en FastAPI

- Estado: vigente.
- Contexto: la interfaz necesita enviar preguntas y distinguir respuestas, abstenciones y solicitudes inválidas.
- Decisión: mantener los esquemas de solicitud y respuesta en `servicio/esquemas.py` y publicar el contrato OpenAPI.
- Alternativas descartadas: diccionarios sin esquema porque dejarían los campos y sus límites implícitos.
- Costo: cada cambio de contrato obliga a actualizar sus ejemplos y pruebas.

## D-02 · Servicios separados en Compose

- Estado: vigente.
- Contexto: la interfaz presenta resultados y la API valida y procesa la consulta.
- Decisión: ejecutar ambos servicios con puertos locales y esperar a que la API esté saludable antes de iniciar la interfaz.
- Alternativas descartadas: un único proceso con ambas responsabilidades porque dificultaría comprobar la comunicación interna.
- Costo: se construyen dos imágenes y el ensayo requiere dos puertos libres.

## D-03 · Catálogo y generación simulados

- Estado: vigente.
- Contexto: los escenarios deben repetirse con las mismas entradas sin depender de una credencial o de la conexión al proveedor.
- Decisión: resolver el catálogo de ensayo en la cadena local y devolver información insuficiente para consultas fuera de ese catálogo.
- Alternativas descartadas: invocar el modelo remoto en cada prueba porque introduciría latencia, cuotas y variación en los resultados.
- Costo: el ensayo no mide recuperación semántica ni calidad de un proveedor remoto.

## D-04 · Fundamentación extractiva

- Estado: vigente.
- Contexto: una referencia numérica correcta no garantiza que respalde la afirmación que aparece junto a ella.
- Decisión: aceptar textos que coincidan con el contexto autorizado y añadir las referencias después de comprobarlos.
- Alternativas descartadas: aceptar una respuesta porque contiene un número de cita válido, ya que puede acompañar una afirmación ajena al contexto.
- Costo: una paráfrasis válida puede quedar fuera y los textos autorizados necesitan revisión al actualizar sus fuentes.

## D-05 · Referencia de la API generada

- Estado: vigente.
- Contexto: los ejemplos del README pueden quedar desactualizados al cambiar estados o esquemas HTTP.
- Decisión: obtener las rutas desde OpenAPI, ejecutar los ejemplos y escribir `docs/api.md` con sus respuestas.
- Alternativas descartadas: mantener todos los ejemplos a mano, porque el contrato tendría dos fuentes que podrían divergir.
- Costo: la referencia debe regenerarse cuando se cambia el comportamiento HTTP.
