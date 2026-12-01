"""Run the agent on five eval questions without Kitaru Cloud.

Run from the repository root:

    python -m agent.run_local
"""

from __future__ import annotations

import os
import re

from langchain_core.messages import AIMessage, HumanMessage

from agent.graph import build_graph
from data import load_corpus_and_cases
from data.types import EvalCase

PASSAGE_ID_PATTERN = re.compile(r"\b[0-9a-fA-F]{16}\b")
SAMPLE_SIZE = 5


def message_text(message: AIMessage) -> str:
    content = message.content
    if isinstance(content, str):
        return content
    if isinstance(content, list):
        parts: list[str] = []
        for block in content:
            if isinstance(block, str):
                parts.append(block)
            elif isinstance(block, dict) and block.get("type") == "text":
                parts.append(str(block.get("text", "")))
        return "".join(parts)
    return str(content)


def cited_passage_ids(answer: str) -> list[str]:
    return [item.lower() for item in dict.fromkeys(PASSAGE_ID_PATTERN.findall(answer))]


def final_answer(messages: list) -> str:
    for message in reversed(messages):
        if isinstance(message, AIMessage) and message_text(message).strip():
            return message_text(message).strip()
    return ""


def run_case(graph, case: EvalCase) -> None:
    result = graph.invoke({"messages": [HumanMessage(content=case.question)]})
    messages = result.get("messages", [])
    answer = final_answer(messages)
    cited = cited_passage_ids(answer)

    print(f"question: {case.question}")
    print(f"answer: {answer}")
    print(f"cited_passage_ids: {cited}")
    print(f"expected_answer: {case.expected_answer}")
    print(f"expected_passage_id: {case.expected_passage_id}")
    print()


def main() -> None:
    if not os.environ.get("OPENAI_API_KEY"):
        raise SystemExit("Set OPENAI_API_KEY to run the agent locally.")

    _, cases = load_corpus_and_cases()
    if len(cases) < SAMPLE_SIZE:
        raise SystemExit(f"expected at least {SAMPLE_SIZE} eval cases")

    graph = build_graph()
    for case in cases[:SAMPLE_SIZE]:
        run_case(graph, case)


if __name__ == "__main__":
    main()