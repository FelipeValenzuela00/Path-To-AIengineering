import asyncio

import pytest

import servidor


def test_la_herramienta_esta_registrada() -> None:
    herramientas = asyncio.run(servidor.servidor.list_tools())
    buscar = next(h for h in herramientas if h.name == "buscar")
    assert "finanzas" in buscar.description


def test_buscar_devuelve_documento_y_texto(
    monkeypatch: pytest.MonkeyPatch, indice
) -> None:
    monkeypatch.setattr(servidor, "_indice", indice)
    texto = servidor.buscar("deuda cara", k=1)
    assert texto.startswith("[deudas.md] (")
    assert "paga primero la deuda mas cara" in texto


def test_buscar_separa_los_resultados(monkeypatch: pytest.MonkeyPatch, indice) -> None:
    monkeypatch.setattr(servidor, "_indice", indice)
    assert servidor.buscar("ahorro deuda tarjeta", k=3).count("\n\n") == 2
