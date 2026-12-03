"""Agent settings. Retriever is one value; hybrid and rerank land here later."""

from __future__ import annotations

import os

# One retriever, three settings. Each setting is its own Kitaru agent version.
RETRIEVER_SETTINGS = ("naive", "hybrid", "rerank")
DEFAULT_RETRIEVER = "naive"
DEFAULT_K = 5

# Single place for the chat model string (Kitaru replay maps overrides onto this).
DEFAULT_MODEL = "openai:gpt-5.4-mini"

# Dense model for naive (and later the dense half of hybrid / the rerank pool).
# fastembed lists this model with 512 input tokens truncation.
DENSE_MODEL = "BAAI/bge-small-en-v1.5"
DENSE_MAX_INPUT_TOKENS = 512

# Sparse leg of hybrid (BM25-style sparse vectors in fastembed).
SPARSE_MODEL = "Qdrant/bm25"
RRF_K = 60


def retriever_setting() -> str:
    """Read from the environment so each registered agent version can pin one value."""

    value = os.environ.get("RETRIEVER_SETTING", DEFAULT_RETRIEVER)
    if value not in RETRIEVER_SETTINGS:
        choices = ", ".join(RETRIEVER_SETTINGS)
        raise ValueError(f"RETRIEVER_SETTING must be one of {choices}, got {value!r}")
    return value
