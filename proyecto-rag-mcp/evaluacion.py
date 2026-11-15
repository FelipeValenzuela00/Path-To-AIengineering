"""Evaluación de la recuperación: ¿el buscador trae el documento correcto?

Paso 5 (tuyo): `acierto_en_k` y `rango_reciproco`. El reporte ya está hecho.
Se corre con: uv run python evaluacion.py   (escribe eval/reporte.md)
"""

import json
import time
from pathlib import Path

from buscador import Indice, cargar_documentos, embedder_local

RAIZ = Path(__file__).parent
K = 3


def acierto_en_k(recuperados: list[str], esperado: str, k: int) -> bool:
    """True si `esperado` está entre los primeros `k` documentos recuperados."""
    raise NotImplementedError


def rango_reciproco(recuperados: list[str], esperado: str) -> float:
    """1 / posición del primer `esperado` en `recuperados` (la primera posición es 1).
    0 si no aparece. Ejemplo: aparece segundo -> 0.5."""
    raise NotImplementedError


def evaluar(indice: Indice, preguntas: list[dict], k: int = K) -> dict:
    """Corre todas las preguntas y devuelve las métricas promedio."""
    aciertos, rangos, demoras, fallos = [], [], [], []
    for p in preguntas:
        inicio = time.perf_counter()
        resultados = indice.buscar(p["pregunta"], k=k)
        demoras.append(time.perf_counter() - inicio)
        documentos = [r.trozo.documento for r in resultados]
        acierto = acierto_en_k(documentos, p["documento"], k)
        aciertos.append(acierto)
        rangos.append(rango_reciproco(documentos, p["documento"]))
        if not acierto:
            fallos.append((p["pregunta"], p["documento"], documentos))
    n = len(preguntas)
    return {
        "preguntas": n,
        "acierto_en_k": sum(aciertos) / n,
        "mrr": sum(rangos) / n,
        "latencia_ms": 1000 * sum(demoras) / n,
        "fallos": fallos,
    }


def reporte(metricas: dict, k: int = K) -> str:
    lineas = [
        "# Reporte de evaluación de la recuperación",
        "",
        "| Métrica | Valor |",
        "|---|---|",
        f"| Preguntas | {metricas['preguntas']} |",
        f"| Acierto en {k} | {metricas['acierto_en_k']:.0%} |",
        f"| MRR | {metricas['mrr']:.2f} |",
        f"| Latencia promedio | {metricas['latencia_ms']:.1f} ms |",
        "| Costo | USD 0 (embeddings locales) |",
    ]
    if metricas["fallos"]:
        lineas += ["", "## Fallos", ""]
        for pregunta, esperado, obtenidos in metricas["fallos"]:
            lineas.append(f"- {pregunta} -> esperaba `{esperado}`, obtuvo {obtenidos}")
    return "\n".join(lineas) + "\n"


if __name__ == "__main__":
    indice = Indice(embedder_local())
    indice.agregar_documentos(cargar_documentos(RAIZ / "docs"))
    preguntas = json.loads(
        (RAIZ / "eval" / "preguntas.json").read_text(encoding="utf-8")
    )
    texto = reporte(evaluar(indice, preguntas))
    (RAIZ / "eval" / "reporte.md").write_text(texto, encoding="utf-8")
    print(texto)
