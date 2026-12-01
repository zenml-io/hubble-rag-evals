"""Search tool. Arguments stay JSON-serializable so history replay can match them.

A miss still returns a short JSON note: empty tool results fail Kitaru replay.
"""

from __future__ import annotations

import json
from functools import lru_cache
from typing import Any

from langchain.messages import ToolMessage
from langchain.tools import ToolRuntime, tool

from agent.retrieve import retrieve
from agent.settings import DEFAULT_K, retriever_setting
from data import load_corpus_and_cases
from data.types import Passage

SEARCH_TOOL_NAME = "search"


def search_content(
    query: str,
    passages: list[Passage],
    setting: str,
    k: int = DEFAULT_K,
) -> str:
    """JSON the model and the evaluators both read. Never empty."""

    hits = retrieve(query, passages, setting, k=k)
    payload: dict[str, Any] = {"passages": hits}
    if not hits:
        payload["note"] = "No matching passage."
    return json.dumps(payload, ensure_ascii=False)


@lru_cache(maxsize=1)
def load_passages() -> list[Passage]:
    passages, _ = load_corpus_and_cases()
    return passages


@tool(SEARCH_TOOL_NAME)
def search(query: str, runtime: ToolRuntime) -> ToolMessage:
    """Search the mission-operations knowledge base for passages about the query."""

    content = search_content(query, load_passages(), retriever_setting(), k=DEFAULT_K)
    return ToolMessage(
        content=content,
        tool_call_id=runtime.tool_call_id,
        name=SEARCH_TOOL_NAME,
        status="success",
    )
