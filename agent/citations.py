"""Parse the Sources line from agent answers."""

from __future__ import annotations

import re

SOURCES_LINE = re.compile(
    r"Sources:\s*((?:\[[0-9a-fA-F]{16}\]\s*)+)\s*$",
    re.MULTILINE,
)
PASSAGE_ID = re.compile(r"\[([0-9a-fA-F]{16})\]")


def cited_passage_ids(answer: str) -> list[str]:
    match = SOURCES_LINE.search(answer.strip())
    if not match:
        return []
    return [item.lower() for item in PASSAGE_ID.findall(match.group(1))]