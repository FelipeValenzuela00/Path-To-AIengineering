import numpy as np
import pytest

from buscador import Indice, similitud_coseno


def test_similitud_coseno() -> None:
    matriz = np.array([[1.0, 0.0], [0.0, 1.0], [2.0, 2.0]])
    resultado = similitud_coseno(np.array([1.0, 0.0]), matriz)
    assert resultado == pytest.approx([1.0, 0.0, 0.7071], abs=1e-3)


def test_similitud_coseno_no_divide_por_cero() -> None:
    matriz = np.array([[0.0, 0.0], [1.0, 1.0]])
    resultado = similitud_coseno(np.array([1.0, 1.0]), matriz)
    assert resultado == pytest.approx([0.0, 1.0])


def test_buscar_trae_el_documento_correcto_primero(indice: Indice) -> None:
    resultados = indice.buscar("¿como salgo de una deuda?", k=2)
    assert resultados[0].trozo.documento == "deudas.md"


def test_buscar_respeta_k_y_ordena(indice: Indice) -> None:
    resultados = indice.buscar("ahorro con tarjeta", k=2)
    assert len(resultados) == 2
    assert resultados[0].puntaje >= resultados[1].puntaje
