"""Generic passage and eval-case shapes used outside this package."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class Passage:
    id: str
    text: str


@dataclass(frozen=True)
class EvalCase:
    question: str
    expected_answer: str
    expected_passage_id: str
