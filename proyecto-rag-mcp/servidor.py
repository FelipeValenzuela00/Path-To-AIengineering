"""Servidor MCP: expone la búsqueda como una herramienta que Claude puede usar.

Paso 4 (tuyo): la función `buscar`.
Se corre con: uv run python servidor.py  (habla por stdio con el cliente MCP)
"""

from pathlib import Path

from mcp.server.mcpserver import MCPServer

from buscador import Indice, cargar_documentos, embedder_local

CARPETA_DOCS = Path(__file__).parent / "docs"

servidor = MCPServer("buscador-finanzas")
_indice: Indice | None = None


def indice() -> Indice:
    """Crea el índice la primera vez que se necesita y después lo reutiliza."""
    global _indice
    if _indice is None:
        _indice = Indice(embedder_local())
        _indice.agregar_documentos(cargar_documentos(CARPETA_DOCS))
    return _indice


@servidor.tool()
def buscar(pregunta: str, k: int = 3) -> str:
    """Busca en los documentos de finanzas personales los fragmentos más relevantes
    para la pregunta. Devuelve cada fragmento con el documento del que sale."""
    # Devuelve un texto con un bloque por resultado, en este formato:
    # [presupuesto.md] (0.82)
    # texto del trozo
    # Separa los bloques con una línea en blanco. Usa indice().buscar(...).
    raise NotImplementedError


if __name__ == "__main__":
    servidor.run()
