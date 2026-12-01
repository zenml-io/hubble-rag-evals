"""Agent settings. Retriever is one value; hybrid and rerank land here later."""

from __future__ import annotations

import os

# One retriever, three settings. Each setting is its own Kitaru agent version.
RETRIEVER_SETTINGS = ("naive", "hybrid", "rerank")
DEFAULT_RETRIEVER = "naive"
DEFAULT_K = 5

# Dense model for naive (and later the dense half of hybrid / the rerank pool).
DENSE_MODEL = "BAAI/bge-small-en-v1.5"


def retriever_setting() -> str:
    """Read from the environment so each registered agent version can pin one value."""

    value = os.environ.get("RETRIEVER_SETTING", DEFAULT_RETRIEVER)
    if value not in RETRIEVER_SETTINGS:
        choices = ", ".join(RETRIEVER_SETTINGS)
        raise ValueError(f"RETRIEVER_SETTING must be one of {choices}, got {value!r}")
    return value
