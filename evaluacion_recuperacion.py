"""Punto de entrada de la evaluación del recuperador del Bloque 27.

k es el máximo de fragmentos solicitados. Por cada pregunta:
- R_k = IDs únicos de los fragmentos recuperados (hasta k).
- G = IDs de los fragmentos etiquetados como realmente relevantes.
- A_k = R_k ∩ G, los fragmentos relevantes recuperados.

Precision@k = |A_k| / |R_k| (0.0 cuando R_k está vacío).
Recall@k    = |A_k| / |G|   (N/D cuando G está vacío).

Si el recuperador devuelve exactamente k fragmentos, |R_k| = k.
Ejemplo: 3 recuperados, 2 relevantes etiquetados y 1 acierto.
Precision@3 = 1/3. Recall@3 = 1/2.

Las fórmulas se ejecutan en src.metricas_recuperacion.
src.evaluar_recuperacion aplica el cálculo y guarda los resultados.
"""

from src.evaluar_recuperacion import main


if __name__ == "__main__":
    main()