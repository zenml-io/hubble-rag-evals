"""One retriever with three settings: naive, hybrid, and rerank.

Every setting returns the same shape, ``{"id", "text", "rank"}``, with ranks
starting at 1. Evaluators read those ids from the recorded tool result.
"""

from __future__ import annotations

from functools import lru_cache

import numpy as np
from fastembed import TextEmbedding

from agent.settings import DEFAULT_K, DENSE_MODEL, RETRIEVER_SETTINGS
from data.types import Passage


def retrieve(
    query: str,
    passages: list[Passage],
    setting: str,
    k: int = DEFAULT_K,
) -> list[dict[str, object]]:
    if setting not in RETRIEVER_SETTINGS:
        choices = ", ".join(RETRIEVER_SETTINGS)
        raise ValueError(f"setting must be one of {choices}, got {setting!r}")
    if k < 1:
        raise ValueError("k must be at least 1")
    if not passages or not query.strip():
        return []

    if setting == "naive":
        scored = _naive_scores(query, passages)
    elif setting == "hybrid":
        # Dense + SparseTextEmbedding(Qdrant/bm25), fused in memory.
        raise NotImplementedError("hybrid retriever is not wired yet")
    else:
        # First-stage retrieval, then TextCrossEncoder rerank on a candidate pool.
        raise NotImplementedError("rerank retriever is not wired yet")

    ordered = sorted(scored, key=lambda item: (-item[0], item[1].id))
    return [
        {"id": passage.id, "text": passage.text, "rank": rank}
        for rank, (_, passage) in enumerate(ordered[:k], start=1)
    ]


@lru_cache(maxsize=1)
def _dense_model() -> TextEmbedding:
    return TextEmbedding(model_name=DENSE_MODEL)


def _naive_scores(query: str, passages: list[Passage]) -> list[tuple[float, Passage]]:
    """Dense embeddings + cosine similarity over the whole corpus in memory."""

    matrix, ordered = _passage_matrix(tuple(p.id for p in passages), tuple(p.text for p in passages))
    by_id = {passage.id: passage for passage in passages}
    query_vec = np.asarray(next(_dense_model().query_embed(query)), dtype=np.float32)
    # Cosine: normalize both sides. Ties break on passage id in retrieve().
    query_norm = query_vec / (np.linalg.norm(query_vec) + 1e-12)
    scores = matrix @ query_norm
    return [(float(score), by_id[passage_id]) for score, passage_id in zip(scores, ordered)]


@lru_cache(maxsize=1)
def _passage_matrix(ids: tuple[str, ...], texts: tuple[str, ...]) -> tuple[np.ndarray, tuple[str, ...]]:
    """Cache corpus vectors so the 382-case check does not re-embed every time."""

    vectors = list(_dense_model().passage_embed(list(texts)))
    matrix = np.asarray(vectors, dtype=np.float32)
    norms = np.linalg.norm(matrix, axis=1, keepdims=True) + 1e-12
    return matrix / norms, ids
