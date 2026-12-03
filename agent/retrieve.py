"""One retriever with three settings: naive, hybrid, and rerank.

Every setting returns the same shape, ``{"id", "text", "rank"}``, with ranks
starting at 1. Evaluators read those ids from the recorded tool result.
"""

from __future__ import annotations

from functools import lru_cache

import numpy as np
from fastembed import SparseTextEmbedding, TextEmbedding
from fastembed.sparse.sparse_embedding_base import SparseEmbedding

from agent.settings import (
    DEFAULT_K,
    DENSE_MODEL,
    RETRIEVER_SETTINGS,
    RRF_K,
    SPARSE_MODEL,
)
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
        scored = _hybrid_scores(query, passages, rrf_k=RRF_K)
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


@lru_cache(maxsize=1)
def _sparse_model() -> SparseTextEmbedding:
    return SparseTextEmbedding(model_name=SPARSE_MODEL)


def _naive_scores(query: str, passages: list[Passage]) -> list[tuple[float, Passage]]:
    """Dense embeddings + cosine similarity over the whole corpus in memory."""

    matrix, ordered = _passage_matrix(tuple(p.id for p in passages), tuple(p.text for p in passages))
    by_id = {passage.id: passage for passage in passages}
    query_vec = np.asarray(next(_dense_model().query_embed(query)), dtype=np.float32)
    # Cosine: normalize both sides. Ties break on passage id in retrieve().
    query_norm = query_vec / (np.linalg.norm(query_vec) + 1e-12)
    scores = matrix @ query_norm
    return [(float(score), by_id[passage_id]) for score, passage_id in zip(scores, ordered)]


def _sparse_dot(query_vec: SparseEmbedding, passage_vec: SparseEmbedding) -> float:
    """Dot product of two sparse BM25-style vectors (intersection of indices)."""

    passage_map = dict(zip(passage_vec.indices.tolist(), passage_vec.values.tolist()))
    score = 0.0
    for index, value in zip(query_vec.indices, query_vec.values):
        hit = passage_map.get(int(index))
        if hit is not None:
            score += float(value) * float(hit)
    return score


def _sparse_scores(query: str, passages: list[Passage]) -> list[tuple[float, Passage]]:
    vecs, ordered = _sparse_passage_vectors(
        tuple(p.id for p in passages), tuple(p.text for p in passages)
    )
    by_id = {passage.id: passage for passage in passages}
    query_vec = next(_sparse_model().query_embed(query))
    return [
        (_sparse_dot(query_vec, passage_vec), by_id[passage_id])
        for passage_vec, passage_id in zip(vecs, ordered)
    ]


def _hybrid_scores(
    query: str, passages: list[Passage], *, rrf_k: int
) -> list[tuple[float, Passage]]:
    """Dense + sparse BM25, fused with reciprocal rank fusion in memory."""

    dense = sorted(_naive_scores(query, passages), key=lambda item: (-item[0], item[1].id))
    sparse = sorted(_sparse_scores(query, passages), key=lambda item: (-item[0], item[1].id))
    by_id = {passage.id: passage for passage in passages}
    fused: dict[str, float] = {}
    for rank, (_, passage) in enumerate(dense, start=1):
        fused[passage.id] = fused.get(passage.id, 0.0) + 1.0 / (rrf_k + rank)
    for rank, (_, passage) in enumerate(sparse, start=1):
        fused[passage.id] = fused.get(passage.id, 0.0) + 1.0 / (rrf_k + rank)
    return [(score, by_id[passage_id]) for passage_id, score in fused.items()]


@lru_cache(maxsize=1)
def _passage_matrix(ids: tuple[str, ...], texts: tuple[str, ...]) -> tuple[np.ndarray, tuple[str, ...]]:
    """Cache corpus vectors so the 382-case check does not re-embed every time."""

    vectors = list(_dense_model().passage_embed(list(texts)))
    matrix = np.asarray(vectors, dtype=np.float32)
    norms = np.linalg.norm(matrix, axis=1, keepdims=True) + 1e-12
    return matrix / norms, ids


@lru_cache(maxsize=1)
def _sparse_passage_vectors(
    ids: tuple[str, ...], texts: tuple[str, ...]
) -> tuple[tuple[SparseEmbedding, ...], tuple[str, ...]]:
    vectors = tuple(_sparse_model().passage_embed(list(texts)))
    return vectors, ids