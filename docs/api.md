# Referencia de la API

Base local: `http://127.0.0.1:8000`.

## GET /salud

Consultar salud

Estados documentados: 200, 404, 405, 500.

## POST /consultas

Consultar el funcionamiento del laboratorio

Estados documentados: 200, 404, 405, 422, 500.

## Ejemplos comprobados

### GET /salud · HTTP 200

Respuesta

```json
{
  "estado": "ok"
}
```

### POST /consultas · HTTP 200

Solicitud

```json
{
  "pregunta": "¿Cuántos intentos permite el cliente REST por consulta?"
}
```

Respuesta

```json
{
  "estado": "completada",
  "respuesta": "El cliente REST permite hasta tres intentos por consulta. [1]",
  "fuentes": [
    "src/cliente.py"
  ],
  "trace_id": "trace-ejemplo"
}
```

### POST /consultas · HTTP 200

Solicitud

```json
{
  "pregunta": "¿Cuál es el número de teléfono del soporte de esta tienda?"
}
```

Respuesta

```json
{
  "estado": "sin_evidencia",
  "respuesta": "No tengo información suficiente en el contexto disponible.",
  "fuentes": [],
  "trace_id": "trace-ejemplo"
}
```

### POST /consultas · HTTP 422

Solicitud

```json
{
  "pregunta": "   "
}
```

Respuesta

```json
{
  "codigo": "ENTRADA_INVALIDA",
  "mensaje": "La entrada no cumple el contrato del servicio."
}
```
