import numpy as np
import pytest

from buscador import Indice

VOCABULARIO = ["ahorro", "deuda", "tarjeta", "inversion", "presupuesto", "emergencia"]


def embedder_falso(textos: list[str]) -> np.ndarray:
    """Embedder de mentira para los tests: cuenta palabras clave. Rápido y
    predecible, sin descargar ningún modelo."""
    return np.array(
        [[t.lower().count(p) for p in VOCABULARIO] for t in textos], dtype=float
    )


@pytest.fixture
def indice() -> Indice:
    i = Indice(embedder_falso)
    i.agregar_documentos(
        {
            "ahorro.md": "El ahorro mensual empieza por pagarte primero. Ahorro automatico.",
            "deudas.md": "Para salir de la deuda paga primero la deuda mas cara.",
            "tarjeta.md": "La tarjeta de credito cobra intereses si no pagas el total.",
        }
    )
    return i
