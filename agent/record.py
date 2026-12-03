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
    python -m agent.record --all
"""

from __future__ import annotations

import argparse
import os
import sys
import uuid
from pathlib import Path

from langchain_core.messages import HumanMessage

from agent.env import load_dotenv, require_openai_key
from agent.graph import build_runner
from agent.kitaru_session import annotate_recorded_session, find_session_id
from data.cohort import CohortCase, load_cohort_cases, select_case

COHORT_BATCH_TAG = "hubble-v1-baseline"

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


def _runner_for_case() -> tuple[object, uuid.UUID | None, uuid.UUID | None, bool]:
    replay = bool(os.environ.get("KITARU_TASK_ID", "").strip())
    if replay:
        return None, None, None, True
    agent_id = _uuid_from_env("KITARU_AGENT_ID")
    agent_version_id = _uuid_from_env("KITARU_AGENT_VERSION_ID")
    if agent_id is None and agent_version_id is None:
        raise SystemExit(
            "Set KITARU_AGENT_ID or KITARU_AGENT_VERSION_ID in .env "
            f"(register with: kitaru agent register hubble-mission-ops "
            f'--command "{RECORD_COMMAND}" ...)'
        )
    return None, agent_id, agent_version_id, False


def record_one_case(
    case: CohortCase,
    *,
    agent_id: uuid.UUID | None,
    agent_version_id: uuid.UUID | None,
    replay: bool,
    tag_batch: bool,
) -> uuid.UUID | None:
    session_name = None if replay else f"cohort:{case['case_id']}"
    runner = build_runner(
        agent_id=agent_id,
        agent_version_id=agent_version_id,
        session_name=session_name,
    )

    print(f"Case: {case['case_id']} ({case['category']})")
    print(f"Question: {case['question']}")

    result = runner.invoke({"messages": [HumanMessage(content=case["question"])]})
    messages = result.get("messages", [])
    answer = ""
    for message in reversed(messages):
        if getattr(message, "type", None) == "ai" and str(message.content).strip():
            answer = str(message.content).strip()
            break

    print("--- recorded ---")
    print(answer or "(no assistant text)")

    if replay or session_name is None:
        return None
    extra = (COHORT_BATCH_TAG,) if tag_batch else ()
    session_id: uuid.UUID | None = None
    try:
        session_id = annotate_recorded_session(
            session_name,
            case_id=case["case_id"],
            category=case["category"],
            extra_tags=extra,
        )
    except Exception as error:
        print(f"Warning: tagging failed ({error})", file=sys.stderr)
        session_id = find_session_id(session_name)
    if session_id:
        print(f"Session: {session_id}")
    elif not tag_batch:
        print("Warning: session not found after record", file=sys.stderr)
    elif tag_batch:
        raise RuntimeError(f"session {session_name!r} missing after record")
    return session_id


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
    parser.add_argument(
        "--all",
        action="store_true",
        help="Record every case in data/cohort.json (one session per case).",
    )
    args = parser.parse_args()

    load_dotenv()
    require_openai_key()

    os.environ.setdefault("RETRIEVER_SETTING", "naive")

    _, agent_id, agent_version_id, replay = _runner_for_case()
    cases = load_cohort_cases()
    if args.all:
        case_list = cases
    else:
        case_list = [select_case(cases, case_id=args.case_id, index=args.index)]

    server = _kitaru_server_url()
    if server:
        print(f"Server: {server}")
    print("Agent: hubble-mission-ops")

    completed: list[uuid.UUID] = []
    failed: list[tuple[str, str]] = []

    for case in case_list:
        try:
            session_id = record_one_case(
                case,
                agent_id=agent_id,
                agent_version_id=agent_version_id,
                replay=replay,
                tag_batch=args.all,
            )
            if session_id:
                completed.append(session_id)
            print()
        except BaseException as error:
            failed.append((case["case_id"], str(error)))
            print(f"FAILED {case['case_id']}: {error}\n", file=sys.stderr)

    if args.all:
        print(
            f"Batch done: {len(completed)} sessions tagged, "
            f"{len(failed)} failures (of {len(case_list)} cases)."
        )
        if completed:
            sessions_file = Path("/tmp/hubble-v1-baseline-session-ids.txt")
            sessions_file.write_text(
                "\n".join(str(sid) for sid in completed) + "\n",
                encoding="utf-8",
            )
            print(f"Session ids written to {sessions_file}")


if __name__ == "__main__":
    main()