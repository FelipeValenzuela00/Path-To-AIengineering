"""El índice de búsqueda (la "R" de RAG).

Pasos 2 y 3 (tuyos): `similitud_coseno` y `Indice.buscar`. El resto ya está hecho.
"""

from collections.abc import Callable
from dataclasses import dataclass
from pathlib import Path

import numpy as np

from trozos import partir

# Un embedder convierte textos en vectores: una fila por texto.
Embedder = Callable[[list[str]], np.ndarray]


@dataclass(frozen=True)
class Trozo:
    documento: str
    texto: str


@dataclass(frozen=True)
class Resultado:
    trozo: Trozo
    puntaje: float


def similitud_coseno(consulta: np.ndarray, matriz: np.ndarray) -> np.ndarray:
    """Similitud coseno entre el vector `consulta` y cada fila de `matriz`.

    Devuelve un array con un valor por fila (1 = misma dirección, 0 = nada en común).
    Si un vector tiene norma 0, su similitud es 0 (no dividir por cero).
    Pistas: `matriz @ consulta`, `np.linalg.norm(..., axis=1)`.
    """
    raise NotImplementedError


class Indice:
    def __init__(self, embedder: Embedder) -> None:
        self.embedder = embedder
        self.trozos: list[Trozo] = []
        self.vectores = np.empty((0, 0))

    def agregar_documentos(self, documentos: dict[str, str]) -> None:
        """Parte cada documento en trozos y calcula sus vectores."""
        for nombre, texto in documentos.items():
            self.trozos += [Trozo(nombre, t) for t in partir(texto)]
        self.vectores = self.embedder([t.texto for t in self.trozos])

    def buscar(self, pregunta: str, k: int = 3) -> list[Resultado]:
        """Devuelve los `k` trozos más parecidos a la pregunta, del más al menos parecido.

        Pasos: vector de la pregunta, similitud contra todos los trozos,
        ordenar de mayor a menor y quedarse con los primeros `k`.
        Pista: `np.argsort` ordena de menor a mayor.
        """
        raise NotImplementedError


def cargar_documentos(carpeta: Path) -> dict[str, str]:
    """Lee todos los `.md` de la carpeta: {nombre del archivo: contenido}."""
    return {p.name: p.read_text(encoding="utf-8") for p in sorted(carpeta.glob("*.md"))}


def embedder_local() -> Embedder:
    """Modelo de embeddings que corre en tu computadora (gratis, sin clave).
    La primera vez descarga el modelo (~30 MB)."""
    from model2vec import StaticModel

    modelo = StaticModel.from_pretrained("minishlab/potion-base-8M")
    return modelo.encode
