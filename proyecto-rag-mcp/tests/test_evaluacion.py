import pytest

from evaluacion import acierto_en_k, evaluar, rango_reciproco


@pytest.mark.parametrize(
    ("recuperados", "k", "esperado"),
    [
        (["a.md", "b.md", "c.md"], 3, True),
        (["a.md", "b.md", "c.md"], 1, False),
        (["x.md", "y.md"], 2, False),
    ],
)
def test_acierto_en_k(recuperados: list[str], k: int, esperado: bool) -> None:
    assert acierto_en_k(recuperados, "b.md", k) is esperado


@pytest.mark.parametrize(
    ("recuperados", "esperado"),
    [(["b.md", "a.md"], 1.0), (["a.md", "b.md"], 0.5), (["a.md", "c.md"], 0.0)],
)
def test_rango_reciproco(recuperados: list[str], esperado: float) -> None:
    assert rango_reciproco(recuperados, "b.md") == esperado


def test_evaluar_de_punta_a_punta(indice) -> None:
    preguntas = [
        {"pregunta": "salir de la deuda", "documento": "deudas.md"},
        {"pregunta": "intereses de la tarjeta", "documento": "tarjeta.md"},
    ]
    metricas = evaluar(indice, preguntas, k=1)
    assert metricas["acierto_en_k"] == 1.0
    assert metricas["mrr"] == 1.0
    assert metricas["fallos"] == []
