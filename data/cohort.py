"""Load the fixed evaluation cohort from data/cohort.json."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any, TypedDict

COHORT_PATH = Path(__file__).resolve().parent / "cohort.json"


class CohortCase(TypedDict):
    case_id: str
    question: str
    expected_answer: str
    expected_passage_id: str | None
    category: str
    reason: str


def load_cohort_cases() -> list[CohortCase]:
    """Return cohort cases in file order."""

    with COHORT_PATH.open(encoding="utf-8") as handle:
        payload: dict[str, Any] = json.load(handle)
    return payload["cases"]


def select_case(
    cases: list[CohortCase],
    *,
    case_id: str | None = None,
    index: int = 0,
) -> CohortCase:
    if case_id:
        for case in cases:
            if case["case_id"] == case_id:
                return case
        raise ValueError(f"Unknown cohort case_id: {case_id}")
    if index < 0 or index >= len(cases):
        raise IndexError(f"Cohort index {index} out of range (0..{len(cases) - 1})")
    return cases[index]