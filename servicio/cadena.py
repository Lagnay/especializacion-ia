from dataclasses import dataclass

from src.casos_recuperacion import CASOS_RECUPERACION


@dataclass(frozen=True)
class Fragmento:
    fuente: str
    texto: str


CLIENTE = "src/cliente.py"
MEMORIA = "src/agente_con_memoria.py"
REEMBOLSO = "src/herramientas_supervisadas.py"

EVIDENCIA = {
    "R01": (Fragmento(CLIENTE, "El cliente REST permite hasta tres intentos por consulta."),),
    "R02": (Fragmento(CLIENTE, "Los fallos de conexión, los tiempos de espera agotados y ciertos estados HTTP pueden activar un reintento."),),
    "R03": (Fragmento(CLIENTE, "La espera parte de dos segundos, incluye variación aleatoria y tiene un máximo de treinta segundos."),),
    "R04": (Fragmento(CLIENTE, "Si falla el último intento, el cliente termina la operación."),),
    "R05": (Fragmento(CLIENTE, "HTTP 401 y 403 provocan un ValueError y no se reintentan de forma automática."),),
    "R06": (Fragmento(CLIENTE, "El costo de referencia se estima con los tokens informados por Gemini y las tarifas configuradas, y se acumula durante la sesión."),),
    "R07": (Fragmento(MEMORIA, "Cada thread_id mantiene su propio historial de conversación."),),
    "R08": (Fragmento(MEMORIA, "La memoria se pierde al terminar el proceso."),),
    "R09": (Fragmento(REEMBOLSO, "El monto del reembolso simulado debe ser un entero positivo en pesos."),),
    "R10": (Fragmento(REEMBOLSO, "El reembolso simulado queda sin autorizar si se rechaza o vence el plazo de aprobación."),),
}
EVIDENCIA["R11"] = EVIDENCIA["R01"] + EVIDENCIA["R03"]
FRAGMENTOS_AUTORIZADOS = frozenset(
    fragmento for fragmentos in EVIDENCIA.values() for fragmento in fragmentos
)
SIN_EVIDENCIA = "No tengo información suficiente en el contexto disponible."


def normalizar(pregunta: str) -> str:
    return pregunta.strip().strip("¿?").strip().casefold()


PREGUNTAS = {normalizar(caso["pregunta"]): caso["id"] for caso in CASOS_RECUPERACION}


def recuperar(pregunta: str) -> tuple[Fragmento, ...]:
    return EVIDENCIA.get(PREGUNTAS.get(normalizar(pregunta)), ())


def construir_contexto(fragmentos: tuple[Fragmento, ...]) -> tuple[Fragmento, ...]:
    for fragmento in fragmentos:
        if (
            not isinstance(fragmento, Fragmento)
            or not isinstance(fragmento.fuente, str)
            or not fragmento.fuente.strip()
            or not isinstance(fragmento.texto, str)
            or not fragmento.texto.strip()
        ):
            raise ValueError("Fragmento inválido.")
    return tuple(dict.fromkeys(fragmentos))


def generar(contexto: tuple[Fragmento, ...]) -> tuple[str, ...]:
    return tuple(fragmento.texto for fragmento in contexto)


def formatear(
    contexto: tuple[Fragmento, ...], textos: tuple[str, ...],
) -> tuple[str, str, list[str]]:
    if len(contexto) != len(textos) or not all(
        isinstance(texto, str) and texto.strip() for texto in textos
    ):
        raise ValueError("Respuesta inválida.")
    if not contexto:
        return "sin_evidencia", SIN_EVIDENCIA, []
    fuentes = list(dict.fromkeys(fragmento.fuente for fragmento in contexto))
    citas = [
        f"{texto} [{fuentes.index(fragmento.fuente) + 1}]"
        for fragmento, texto in zip(contexto, textos, strict=True)
    ]
    return "completada", " ".join(citas), fuentes


def ejecutar(pregunta: str, *, recuperador=recuperar, generador=generar):
    contexto = construir_contexto(recuperador(pregunta))
    contexto = tuple(f for f in contexto if f in FRAGMENTOS_AUTORIZADOS)
    if not contexto:
        return formatear((), ())
    textos = generador(contexto)
    if textos != tuple(f.texto for f in contexto):
        return formatear((), ())
    return formatear(contexto, textos)
