"""Comprueba la sensibilidad de las pruebas parciales en copias temporales."""

import shutil
import subprocess
import sys
from pathlib import Path
from tempfile import TemporaryDirectory


RAIZ = Path(__file__).resolve().parent
DEFECTOS = (
    ("recuperar", "return EVIDENCIA.get(PREGUNTAS.get(normalizar(pregunta)), ())", "return ()"),
    ("contexto", "return tuple(dict.fromkeys(fragmentos))", "return fragmentos"),
    ("generar", "for fragmento in contexto)", "for fragmento in reversed(contexto))"),
    ("formatear", "fuentes.index(fragmento.fuente) + 1", "0"),
)


def detectar():
    resultados = {}
    for componente, original, modificado in DEFECTOS:
        with TemporaryDirectory(prefix="laboratorio-defecto-") as carpeta:
            copia = Path(carpeta)
            for nombre in ("casos.py", "src/casos_recuperacion.py", "servicio/cadena.py",
                           f"tests/parciales/test_{componente}.py"):
                destino = copia / nombre
                destino.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(RAIZ / nombre, destino)
            cadena = copia / "servicio/cadena.py"
            texto = cadena.read_text(encoding="utf-8")
            if original not in texto:
                raise ValueError(f"No se pudo introducir el defecto en {componente}.")
            cadena.write_text(texto.replace(original, modificado, 1), encoding="utf-8")
            prueba = subprocess.run(
                [sys.executable, "-B", "-m", "pytest", "-q", f"tests/parciales/test_{componente}.py"],
                cwd=copia, capture_output=True, text=True, errors="replace", timeout=30,
            )
            resultados[componente] = prueba.returncode == 1 and "FAILED " in prueba.stdout
    return resultados


if __name__ == "__main__":
    resultados = detectar()
    for componente, detectado in resultados.items():
        print(f"{componente}: {'defecto detectado' if detectado else 'defecto no detectado'}")
    raise SystemExit(0 if all(resultados.values()) else 1)
