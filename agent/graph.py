"""Build the recorded agent.

``from_agent_factory`` is required. A hand-compiled graph records sessions, but
Kitaru will not swap the model or replay tool results on that path. The
factory path is what declares the tool_policies capability the experiments use.
"""

from __future__ import annotations

import uuid
from typing import Any

from langchain.agents import create_agent
from kitaru_langgraph import KitaruGraphRunner

from agent.env import load_dotenv
from agent.prompt import SYSTEM_PROMPT
from agent.search import search
from agent.settings import DEFAULT_MODEL


def factory_kwargs() -> dict[str, Any]:
    """Arguments for ``create_agent``. Model must stay a string for Kitaru overrides."""

    return {
        "model": DEFAULT_MODEL,
        "tools": [search],
        "system_prompt": SYSTEM_PROMPT,
    }


def build_graph():
    """Compiled agent without Kitaru recording — for local smoke tests."""

    load_dotenv()
    return create_agent(**factory_kwargs())


def build_runner(
    agent_id: uuid.UUID | None = None,
    agent_version_id: uuid.UUID | None = None,
    session_name: str | None = None,
) -> KitaruGraphRunner:
    """Recorded runner for Kitaru Cloud. Do not wrap a compiled graph directly."""

    load_dotenv()
    return KitaruGraphRunner.from_agent_factory(
        create_agent,
        factory_kwargs=factory_kwargs(),
        agent_id=agent_id,
        agent_version_id=agent_version_id,
        session_name=session_name,
    )