"""Record one cohort question to Kitaru Cloud.

Prerequisites (run once after ``kitaru login``):

    kitaru agent register hubble-mission-ops \\
      --server https://b25d11e3-kitaru.cloudinfra.zenml.io \\
      --description "Mission-ops RAG assistant (naive retriever v1)" \\
      --display-version "1" \\
      --tool search \\
      --env RETRIEVER_SETTING=naive \\
      --working-dir /path/to/hubble-rag-evals

Copy the returned agent and version UUIDs into ``.env`` as ``KITARU_AGENT_ID`` and
``KITARU_AGENT_VERSION_ID``, then:

    KITARU_ACTIVE_SKILL=kitaru-investigation python -m agent.record
"""

from __future__ import annotations

import argparse
import os
import uuid

from langchain_core.messages import HumanMessage

from agent.env import load_dotenv, require_openai_key
from agent.graph import build_runner
from data.cohort import load_cohort_cases, select_case

DEFAULT_SERVER = "https://b25d11e3-kitaru.cloudinfra.zenml.io"


def _uuid_from_env(name: str) -> uuid.UUID | None:
    raw = os.environ.get(name, "").strip()
    return uuid.UUID(raw) if raw else None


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

    agent_id = _uuid_from_env("KITARU_AGENT_ID")
    agent_version_id = _uuid_from_env("KITARU_AGENT_VERSION_ID")
    if agent_id is None and agent_version_id is None:
        raise SystemExit(
            "Set KITARU_AGENT_ID or KITARU_AGENT_VERSION_ID in .env "
            f"(register with: kitaru agent register hubble-mission-ops --server {DEFAULT_SERVER} ...)"
        )

    case = select_case(load_cohort_cases(), case_id=args.case_id, index=args.index)
    os.environ.setdefault("KITARU_SESSION_NAME", f"cohort:{case['case_id']}")

    runner = build_runner(
        agent_id=agent_id,
        agent_version_id=agent_version_id,
        session_name=os.environ.get("KITARU_SESSION_NAME"),
    )

    print(f"Server: {DEFAULT_SERVER}")
    print(f"Agent: hubble-mission-ops (naive)")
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
    print(
        "\nConfirm in the dashboard or:\n"
        f"  KITARU_ACTIVE_SKILL=kitaru-investigation kitaru session list "
        f"--server {DEFAULT_SERVER} --agent hubble-mission-ops"
    )


if __name__ == "__main__":
    main()