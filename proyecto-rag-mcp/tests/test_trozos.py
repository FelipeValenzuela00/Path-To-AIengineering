import pytest

from trozos import partir


def test_texto_corto_es_un_solo_trozo() -> None:
    assert partir("hola", tamano=10, solapamiento=2) == ["hola"]


def test_trozos_con_solapamiento() -> None:
    assert partir("abcdefghij", tamano=4, solapamiento=1) == ["abcd", "defg", "ghij"]


def test_ningun_trozo_supera_el_tamano() -> None:
    trozos = partir("x" * 1234, tamano=500, solapamiento=100)
    assert all(0 < len(t) <= 500 for t in trozos)


def test_no_pierde_el_final() -> None:
    texto = "".join(str(i % 10) for i in range(1234))
    assert partir(texto, tamano=500, solapamiento=100)[-1].endswith(texto[-50:])


def test_texto_vacio() -> None:
    assert partir("", tamano=10, solapamiento=2) == []


def test_solapamiento_invalido() -> None:
    with pytest.raises(ValueError):
        partir("abc", tamano=5, solapamiento=5)
