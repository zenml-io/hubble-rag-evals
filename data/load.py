"""Load the Hugging Face dataset into a corpus and English eval cases.

Only this package knows the source is Hubble. Callers see Passage and EvalCase.
"""

from __future__ import annotations

import hashlib
from typing import Any

from datasets import load_dataset

from data.types import EvalCase, Passage

DATASET_ID = "patrickfleith/HubbleSpaceTelescope-MCQ"
DATASET_SPLIT = "train"


def passage_id_for(text: str) -> str:
    """Stable id from the passage text so the same text always gets the same id."""

    digest = hashlib.sha256(text.encode("utf-8")).hexdigest()
    return digest[:16]


def load_rows() -> list[dict[str, Any]]:
    dataset = load_dataset(DATASET_ID, split=DATASET_SPLIT)
    return [dict(row) for row in dataset]


def build_corpus(rows: list[dict[str, Any]]) -> list[Passage]:
    """Unique source_document values, each with an id derived from its text."""

    seen: dict[str, Passage] = {}
    for row in rows:
        text = row["source_document"]
        if text in seen:
            continue
        seen[text] = Passage(id=passage_id_for(text), text=text)
    return list(seen.values())


def build_eval_cases(rows: list[dict[str, Any]]) -> list[EvalCase]:
    """English questions only, each pointing at the passage that holds the answer."""

    cases: list[EvalCase] = []
    for row in rows:
        metadata = row.get("metadata") or {}
        if metadata.get("language") != "en":
            continue
        text = row["source_document"]
        cases.append(
            EvalCase(
                question=row["question"],
                expected_answer=row["correct_answer"],
                expected_passage_id=passage_id_for(text),
            )
        )
    return cases


def load_corpus_and_cases() -> tuple[list[Passage], list[EvalCase]]:
    rows = load_rows()
    return build_corpus(rows), build_eval_cases(rows)
