"""Record one cohort question to Kitaru Cloud.

Prerequisites (run once after ``kitaru login``):

    kitaru agent register hubble-mission-ops \\
      --description "Mission-ops RAG assistant (naive retriever v1)" \\
      --display-version "1" \\
      --tool search \\
      --command "python -m agent.record" \\
      --env RETRIEVER_SETTING=naive \\
      --working-dir /path/to/hubble-rag-evals

Copy the returned agent and version UUIDs into ``.env`` as ``KITARU_AGENT_ID`` and
``KITARU_AGENT_VERSION_ID``, then:

    python -m agent.record
"""

from __future__ import annotations

import argparse
import os
import uuid

from langchain_core.messages import HumanMessage

from agent.env import load_dotenv, require_openai_key
from agent.graph import build_runner
from data.cohort import load_cohort_cases, select_case

RECORD_COMMAND = "python -m agent.record"


def _uuid_from_env(name: str) -> uuid.UUID | None:
    raw = os.environ.get(name, "").strip()
    return uuid.UUID(raw) if raw else None


def _kitaru_server_url() -> str | None:
    """Server URL for status messages; uses ``KITARU_SERVER_URL`` or CLI config."""

    override = os.environ.get("KITARU_SERVER_URL", "").strip()
    if override:
        return override.rstrip("/")
    try:
        from kitaru.client.config import get_server_url

        stored = get_server_url()
        if stored:
            return stored.rstrip("/")
    except ImportError:
        pass
    return None


def main() -> None:
    parser = argparse.ArgumentParser(description="Record one cohort question in Kitaru.")
    parser.add_argument(
        "--case-id",
        help="Cohort case UUID (default: first case in data/cohort.json).",
    )
    parser.add_argument(
        "--index",
        type=int,
        default=0,
        help="Cohort index when --case-id is omitted.",
    )
    args = parser.parse_args()

    load_dotenv()
    require_openai_key()

    os.environ.setdefault("RETRIEVER_SETTING", "naive")

    replay = bool(os.environ.get("KITARU_TASK_ID", "").strip())
    if replay:
        agent_id = None
        agent_version_id = None
        session_name = None
    else:
        agent_id = _uuid_from_env("KITARU_AGENT_ID")
        agent_version_id = _uuid_from_env("KITARU_AGENT_VERSION_ID")
        if agent_id is None and agent_version_id is None:
            raise SystemExit(
                "Set KITARU_AGENT_ID or KITARU_AGENT_VERSION_ID in .env "
                f"(register with: kitaru agent register hubble-mission-ops "
                f'--command "{RECORD_COMMAND}" ...)'
            )

    case = select_case(load_cohort_cases(), case_id=args.case_id, index=args.index)
    if not replay:
        session_name = f"cohort:{case['case_id']}"

    runner = build_runner(
        agent_id=agent_id,
        agent_version_id=agent_version_id,
        session_name=session_name,
    )

    server = _kitaru_server_url()
    if server:
        print(f"Server: {server}")
    print("Agent: hubble-mission-ops")
    print(f"Case: {case['case_id']} ({case['category']})")
    print(f"Question: {case['question']}")

    result = runner.invoke({"messages": [HumanMessage(content=case["question"])]})
    messages = result.get("messages", [])
    answer = ""
    for message in reversed(messages):
        if getattr(message, "type", None) == "ai" and str(message.content).strip():
            answer = str(message.content).strip()
            break

    print("\n--- recorded ---")
    print(answer or "(no assistant text)")
    if server:
        print(
            "\nConfirm in the dashboard or:\n"
            f"  kitaru session list --agent hubble-mission-ops"
        )


if __name__ == "__main__":
    main()