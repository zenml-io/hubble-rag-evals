"""Run the agent on five eval questions without Kitaru Cloud.

Run from the repository root:

    python -m agent.run_local
"""

from __future__ import annotations

import json

from langchain_core.messages import AIMessage, HumanMessage, ToolMessage

from agent.citations import cited_passage_ids
from agent.env import require_openai_key
from agent.graph import build_graph
from agent.search import SEARCH_TOOL_NAME
from data import load_corpus_and_cases
from data.types import EvalCase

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


def final_answer(messages: list) -> str:
    for message in reversed(messages):
        if isinstance(message, AIMessage) and message_text(message).strip():
            return message_text(message).strip()
    return ""


def search_runs(messages: list) -> list[dict[str, object]]:
    """Each search tool call, with the query and passage ids returned."""

    queries_by_call: dict[str, str] = {}
    for message in messages:
        if not isinstance(message, AIMessage):
            continue
        for call in message.tool_calls or []:
            if call.get("name") != SEARCH_TOOL_NAME:
                continue
            call_id = str(call.get("id", ""))
            args = call.get("args") or {}
            queries_by_call[call_id] = str(args.get("query", ""))

    runs: list[dict[str, object]] = []
    for message in messages:
        if not isinstance(message, ToolMessage) or message.name != SEARCH_TOOL_NAME:
            continue
        raw = message.content
        if not isinstance(raw, str):
            continue
        try:
            payload = json.loads(raw)
        except json.JSONDecodeError:
            payload = {}
        passages = payload.get("passages") or []
        ids = [str(item["id"]) for item in passages if isinstance(item, dict) and "id" in item]
        runs.append(
            {
                "query": queries_by_call.get(str(message.tool_call_id), ""),
                "passage_ids": ids,
            }
        )
    return runs


def run_case(graph, case: EvalCase) -> None:
    result = graph.invoke({"messages": [HumanMessage(content=case.question)]})
    messages = result.get("messages", [])
    answer = final_answer(messages)
    cited = cited_passage_ids(answer)
    searches = search_runs(messages)

    print(f"question: {case.question}")
    print(f"search_calls: {len(searches)}")
    for index, item in enumerate(searches, start=1):
        print(f"  search_{index} query: {item['query']}")
        print(f"  search_{index} passage_ids: {item['passage_ids']}")
    print(f"answer: {answer}")
    print(f"cited_passage_ids: {cited}")
    print(f"expected_answer: {case.expected_answer}")
    print(f"expected_passage_id: {case.expected_passage_id}")
    print()


def main() -> None:
    require_openai_key()

    _, cases = load_corpus_and_cases()
    if len(cases) < SAMPLE_SIZE:
        raise SystemExit(f"expected at least {SAMPLE_SIZE} eval cases")

    graph = build_graph()
    for case in cases[:SAMPLE_SIZE]:
        run_case(graph, case)


if __name__ == "__main__":
    main()