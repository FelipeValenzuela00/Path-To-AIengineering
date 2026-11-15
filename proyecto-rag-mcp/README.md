# Buscador de finanzas personales: RAG + MCP con evaluación

Servidor MCP en Python que le da a Claude (o a cualquier cliente MCP) una herramienta `buscar` sobre documentos propios de finanzas personales. La búsqueda es semántica (RAG con embeddings) y su calidad se mide con un set de preguntas y un reporte de métricas.

**Costo de correrlo: USD 0.** Los embeddings se calculan con un modelo local (`model2vec`, ~30 MB), sin clave de API.

## Cómo funciona

```
docs/*.md ──partir──> trozos ──embeddings──> vectores
                                                │
pregunta ──embedding──> vector ──similitud coseno──> top-k trozos ──> herramienta MCP `buscar`
```

| Archivo | Qué hace |
|---|---|
| `trozos.py` | Parte cada documento en trozos con solapamiento |
| `buscador.py` | Calcula los vectores y busca por similitud coseno |
| `servidor.py` | Expone `buscar` como herramienta MCP |
| `evaluacion.py` | Mide la recuperación y escribe `eval/reporte.md` |
| `eval/preguntas.json` | 20 preguntas, cada una con el documento que debería encontrar |

## Uso

```bash
uv sync
```

```bash
uv run pytest
```

```bash
uv run python evaluacion.py
```

### Conectarlo a Claude Code

```bash
claude mcp add buscador-finanzas -- uv run --directory RUTA/A/proyecto-rag-mcp python servidor.py
```

Después, en Claude Code, pregúntale algo como "¿cuántos meses de gastos debería tener de fondo de emergencia?" y verás que usa la herramienta `buscar`.

## Métricas

- **Acierto en 3:** en qué porcentaje de las preguntas el documento correcto aparece entre los 3 primeros resultados.
- **MRR (Mean Reciprocal Rank):** premia que aparezca más arriba: 1 si es el primero, 0,5 si es el segundo, 0,33 si es el tercero, 0 si no aparece.
- **Latencia:** tiempo promedio de una búsqueda.

Los resultados están en [`eval/reporte.md`](eval/reporte.md).

## Límites conocidos
- El modelo de embeddings es chico y está entrenado sobre todo en inglés; los documentos están en español.
- Los trozos se cortan por cantidad de caracteres, no por párrafos.
- El índice vive en memoria: con muchos documentos haría falta una base vectorial (por ejemplo `pgvector`).
- Por ahora solo se evalúa la recuperación, no la respuesta final del modelo.

---

## Guía de trabajo (para Felipe)

Tú escribes las 5 piezas marcadas con `raise NotImplementedError`, en este orden. Todo lo demás (estructura, carga de documentos, servidor, reporte, tests) ya está.

| Paso | Archivo | Qué escribes | Tests |
|---|---|---|---|
| 1 | `trozos.py` | `partir` | `uv run pytest tests/test_trozos.py` |
| 2 | `buscador.py` | `similitud_coseno` | `uv run pytest tests/test_buscador.py -k coseno` |
| 3 | `buscador.py` | `Indice.buscar` | `uv run pytest tests/test_buscador.py` |
| 4 | `servidor.py` | la herramienta `buscar` | `uv run pytest tests/test_servidor.py` |
| 5 | `evaluacion.py` | `acierto_en_k` y `rango_reciproco` | `uv run pytest tests/test_evaluacion.py` |

Cuando todos los tests pasen:
1. `uv run python evaluacion.py` y mira el reporte. Con el modelo actual la línea base ronda el **60 % de acierto en 3**.
2. **Mejóralo** cambiando una sola cosa por vez y midiendo de nuevo: el tamaño de los trozos, el solapamiento o un modelo multilingüe. Anota cada intento y su resultado: es la historia que vas a contar en una entrevista.
3. Conéctalo a Claude Code y pruébalo.

En los tests no se descarga ningún modelo: usan un embedder de mentira que cuenta palabras clave (`tests/conftest.py`).
