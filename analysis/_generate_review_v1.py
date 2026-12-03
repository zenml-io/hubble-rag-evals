"""One-off builder for analysis/review_v1.md. Not part of the installable package."""

from __future__ import annotations

import asyncio
import json
import re
import subprocess
from collections import defaultdict
from pathlib import Path

from kitaru.api_models.v1.session_node import SessionNodeListParams
from kitaru.client.api_client import KitaruAPIClient

from agent.citations import cited_passage_ids
from data.cohort import load_cohort_cases

COHORT_REF = "hubble-v1-baseline@1"
CATEGORY_ORDER = [
    "anchor",
    "hit_rank1",
    "truncation_miss",
    "other_miss",
    "false_miss",
    "general_knowledge",
    "unanswerable",
]


def _parse_nodes(nodes: list[dict]) -> tuple[str, list[str], list[str], str]:
    """Return (search_query, returned_ids, all_search_ids_flat, final_answer)."""

    queries: list[str] = []
    search_result_sets: list[list[str]] = []
    answer = ""

    for node in nodes:
        name = node.get("name")
        outputs = node.get("outputs")
        inputs = node.get("inputs")

        if name == "search":
            if isinstance(inputs, dict) and inputs.get("query"):
                queries.append(str(inputs["query"]))
            if not isinstance(outputs, dict):
                continue
            content = outputs.get("content")
            if content is None and isinstance(outputs.get("payload"), dict):
                content = outputs["payload"].get("content")
            if isinstance(content, str):
                try:
                    payload = json.loads(content)
                except json.JSONDecodeError:
                    payload = {}
                ids = [
                    str(item["id"])
                    for item in (payload.get("passages") or [])
                    if isinstance(item, dict) and "id" in item
                ]
                search_result_sets.append(ids)
            continue

        if name != "ChatOpenAI" or not isinstance(outputs, dict):
            continue
        generations = outputs.get("generations") or []
        for group in generations:
            if not isinstance(group, list):
                continue
            for gen in group:
                if not isinstance(gen, dict):
                    continue
                message = gen.get("message") or {}
                for call in message.get("tool_calls") or []:
                    if call.get("name") != "search":
                        continue
                    args = call.get("args") or {}
                    if isinstance(args, str):
                        try:
                            args = json.loads(args)
                        except json.JSONDecodeError:
                            args = {}
                    queries.append(str(args.get("query", "")))
                content = message.get("content")
                if isinstance(content, str) and content.strip():
                    answer = content.strip()

    flat_ids: list[str] = []
    for group in search_result_sets:
        flat_ids.extend(group)
    query = queries[0] if queries else ""
    return query, flat_ids, flat_ids, answer


def _yn(condition: bool | None) -> str:
    if condition is None:
        return "n/a"
    return "yes" if condition else "no"


def _cites_in_search(cited: list[str], returned: list[str]) -> str | list[str]:
    if not cited:
        return "n/a (no Sources line)"
    returned_set = {item.lower() for item in returned}
    per = [f"{cid}: {'yes' if cid.lower() in returned_set else 'no'}" for cid in cited]
    return per


def _load_saved_notes(path: Path) -> dict[str, str]:
    """Keep manual labels across regenerations."""

    if not path.exists():
        return {}
    text = path.read_text(encoding="utf-8")
    notes: dict[str, str] = {}
    for match in re.finditer(r"^### `([^`]+)`\n(.*?)(?=^### |^## |\Z)", text, re.M | re.S):
        case_id = match.group(1)
        body = match.group(2)
        note_match = re.search(r"- \*\*My notes:\*\*\s*(.*?)(?:\n\n|\Z)", body, re.S)
        if not note_match:
            continue
        note = note_match.group(1).strip()
        if note:
            notes[case_id] = note
    return notes


def _list_cohort_sessions() -> list[tuple[str, str]]:
    result = subprocess.run(
        [
            "kitaru",
            "session",
            "list",
            "--cohort",
            COHORT_REF,
            "--limit",
            "100",
            "-o",
            "json",
            "--machine",
        ],
        check=True,
        capture_output=True,
        text=True,
    )
    payload = json.loads(result.stdout)
    sessions: list[tuple[str, str]] = []
    for item in payload["items"]:
        name = item.get("name") or ""
        if not name.startswith("cohort:"):
            continue
        sessions.append((name.removeprefix("cohort:"), item["id"]))
    return sessions


async def _build(saved_notes: dict[str, str]) -> str:
    cases_by_id = {case["case_id"]: case for case in load_cohort_cases()}
    client = KitaruAPIClient()
    sessions = _list_cohort_sessions()
    try:

        by_category: dict[str, list[tuple[str, str]]] = defaultdict(list)
        for case_id, session_id in sessions:
            category = cases_by_id[case_id]["category"]
            by_category[category].append((case_id, session_id))

        lines: list[str] = [
            "# hubble-v1-baseline session review (v1)",
            "",
            "Recorded **hubble-mission-ops** v1 (naive retriever). "
            f"Cohort `{COHORT_REF}` — **{len(sessions)}** sessions.",
            "",
            "Facts only; correctness judgments left blank for human review.",
            "",
        ]

        for category in CATEGORY_ORDER:
            if category not in by_category:
                continue
            entries = sorted(by_category[category], key=lambda x: x[0])
            lines.append(f"## {category} ({len(entries)})")
            lines.append("")

            for case_id, session_id in entries:
                case = cases_by_id[case_id]
                nodes_page = await client.sessions.list_nodes(
                    session_id,
                    SessionNodeListParams(size=200, include_payloads=True),
                )
                nodes = [node.model_dump(mode="json") for node in nodes_page.items]
                query, returned, _, answer = _parse_nodes(nodes)
                cited = cited_passage_ids(answer)
                expected_pid = case.get("expected_passage_id")
                expected_in = None
                if expected_pid:
                    expected_in = expected_pid.lower() in {p.lower() for p in returned}

                lines.extend(
                    [
                        f"### `{case_id}`",
                        "",
                        f"- **Session:** `{session_id}`",
                        f"- **Category:** {category}",
                        f"- **Question:** {case['question']}",
                        f"- **Search query:** {query or '(none recorded)'}",
                        f"- **Passage IDs returned:** {', '.join(returned) if returned else '(none)'}",
                        f"- **Expected passage in results:** {_yn(expected_in)}"
                        + (f" (`{expected_pid}`)" if expected_pid else ""),
                        f"- **Agent answer:**",
                        "",
                        "```",
                        answer or "(empty)",
                        "```",
                        "",
                        f"- **Cited passage IDs:** {', '.join(cited) if cited else '(none)'}",
                        "- **Cited IDs in search results:**",
                    ]
                )
                cite_check = _cites_in_search(cited, returned)
                if isinstance(cite_check, list):
                    for row in cite_check:
                        lines.append(f"  - {row}")
                else:
                    lines.append(f"  - {cite_check}")
                lines.append(f"- **Expected answer:** {case['expected_answer']}")
                lines.append(
                    f"- **Expected passage ID:** {expected_pid if expected_pid else 'null'}"
                )
                lines.append("- **My notes:**")
                if saved_notes.get(case_id):
                    lines.append(saved_notes[case_id])
                lines.append("")
    finally:
        await client.close()

    return "\n".join(lines)


def main() -> None:
    out = Path(__file__).resolve().parent / "review_v1.md"
    saved_notes = _load_saved_notes(out)
    text = asyncio.run(_build(saved_notes))
    out.write_text(text, encoding="utf-8")
    print(f"Wrote {out} ({len(text)} bytes)")


if __name__ == "__main__":
    main()