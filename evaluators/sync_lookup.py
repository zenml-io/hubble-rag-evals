"""Refresh embedded cohort lookups and shared keyword helpers."""

from __future__ import annotations

import re
import textwrap
from pathlib import Path
from typing import Any

from data.cohort import load_cohort_cases
from evaluators.case_resolve import norm_question

EVALUATORS = Path(__file__).resolve().parent
RETRIEVAL = EVALUATORS / "retrieval.py"
CITATION_GROUNDED = EVALUATORS / "citation_grounded.py"
ANSWER_CORRECT = EVALUATORS / "answer_correct.py"
ABSTENTION = EVALUATORS / "abstention.py"
CASE_RESOLVE = EVALUATORS / "case_resolve.py"
KEYWORD_MATCH = EVALUATORS / "keyword_match.py"


def _replace_block(path: Path, start: str, end: str, block: str) -> None:
    text = path.read_text(encoding="utf-8")
    i = text.find(start)
    j = text.find(end)
    if i < 0 or j < 0 or j < i:
        raise ValueError(f"markers not found in {path}: {start!r} / {end!r}")
    j += len(end)
    text = text[:i] + block + text[j:]
    path.write_text(text, encoding="utf-8")
    print(f"Updated {path}")


def _case_resolve_embed_block() -> str:
    source = CASE_RESOLVE.read_text(encoding="utf-8")
    source = re.sub(r'^"""[\s\S]*?"""\n+', "", source, count=1)
    source = re.sub(r"^from __future__ import annotations\n+", "", source, count=1)
    for prefix in (
        "import json\n",
        "from pathlib import Path\n",
        "from typing import Any\n\n",
        "from kitaru.task.evaluator import SessionView\n\n",
    ):
        source = source.replace(prefix, "", 1)
    body = textwrap.dedent(source).strip() + "\n"
    return f"# CASE_RESOLVE_START\n{body}# CASE_RESOLVE_END"


def _keyword_match_block() -> str:
    source = KEYWORD_MATCH.read_text(encoding="utf-8")
    source = re.sub(r'^"""[\s\S]*?"""\n+', "", source, count=1)
    source = re.sub(r"^from __future__ import annotations\n+", "", source, count=1)
    body = textwrap.dedent(source).strip() + "\n"
    return f"# KEYWORD_MATCH_START\n{body}# KEYWORD_MATCH_END"


def _passage_keywords(case: dict[str, Any]) -> list[str] | None:
    return case.get("answer_keywords")


def _answer_text_keywords(case: dict[str, Any]) -> list[str] | None:
    answer_only = case.get("answer_keywords_answer_only")
    if answer_only:
        return answer_only
    return case.get("answer_keywords")


def main() -> None:
    cases = load_cohort_cases()

    question_to_case = {
        norm_question(case["question"]): case["case_id"] for case in cases
    }
    q_lines = ",\n    ".join(
        f"{key!r}: {case_id!r}" for key, case_id in sorted(question_to_case.items())
    )
    question_block = (
        "# COHORT_QUESTION_TO_CASE_START\n"
        f"COHORT_QUESTION_TO_CASE: dict[str, str] = {{\n    {q_lines}\n}}\n"
        "# COHORT_QUESTION_TO_CASE_END"
    )
    _replace_block(
        CASE_RESOLVE,
        "# COHORT_QUESTION_TO_CASE_START",
        "# COHORT_QUESTION_TO_CASE_END",
        question_block,
    )
    case_resolve_embed = _case_resolve_embed_block()
    for path in (RETRIEVAL, CITATION_GROUNDED, ANSWER_CORRECT, ABSTENTION):
        _replace_block(path, "# CASE_RESOLVE_START", "# CASE_RESOLVE_END", case_resolve_embed)

    lookup = {case["case_id"]: case.get("expected_passage_id") for case in cases}
    items = ",\n    ".join(f'"{key}": {value!r}' for key, value in lookup.items())
    retrieval_block = (
        "# COHORT_LOOKUP_START\n"
        f"COHORT_LOOKUP: dict[str, str | None] = {{\n    {items}\n}}\n"
        "# COHORT_LOOKUP_END"
    )
    _replace_block(RETRIEVAL, "# COHORT_LOOKUP_START", "# COHORT_LOOKUP_END", retrieval_block)

    accepted = {
        case["case_id"]: list(case["accepted_passage_ids"])
        for case in cases
        if case.get("accepted_passage_ids")
    }
    if accepted:
        acc_items = ",\n    ".join(
            f'"{key}": {repr(value)}' for key, value in sorted(accepted.items())
        )
        accepted_body = f"COHORT_ACCEPTED: dict[str, list[str]] = {{\n    {acc_items}\n}}\n"
    else:
        accepted_body = "COHORT_ACCEPTED: dict[str, list[str]] = {}\n"
    accepted_block = (
        "# COHORT_ACCEPTED_START\n" + accepted_body + "# COHORT_ACCEPTED_END"
    )
    _replace_block(
        RETRIEVAL,
        "# COHORT_ACCEPTED_START",
        "# COHORT_ACCEPTED_END",
        accepted_block,
    )

    passage_keywords = {
        case["case_id"]: kw
        for case in cases
        if (kw := _passage_keywords(case)) and case.get("expected_passage_id") is not None
    }
    kw_items = ",\n    ".join(
        f'"{key}": {repr(value)}' for key, value in passage_keywords.items()
    )
    passage_block = (
        "# COHORT_KEYWORDS_START\n"
        f"COHORT_KEYWORDS: dict[str, list[str]] = {{\n    {kw_items}\n}}\n"
        "# COHORT_KEYWORDS_END"
    )
    _replace_block(
        CITATION_GROUNDED,
        "# COHORT_KEYWORDS_START",
        "# COHORT_KEYWORDS_END",
        passage_block,
    )

    answer_keywords = {
        case["case_id"]: kw
        for case in cases
        if (kw := _answer_text_keywords(case)) and case.get("expected_passage_id") is not None
    }
    ans_items = ",\n    ".join(
        f'"{key}": {repr(value)}' for key, value in answer_keywords.items()
    )
    answer_block = (
        "# COHORT_ANSWER_KEYWORDS_START\n"
        f"COHORT_ANSWER_KEYWORDS: dict[str, list[str]] = {{\n    {ans_items}\n}}\n"
        "# COHORT_ANSWER_KEYWORDS_END"
    )
    _replace_block(
        ANSWER_CORRECT,
        "# COHORT_ANSWER_KEYWORDS_START",
        "# COHORT_ANSWER_KEYWORDS_END",
        answer_block,
    )

    kw_embed = _keyword_match_block()
    for path in (CITATION_GROUNDED, ANSWER_CORRECT):
        _replace_block(path, "# KEYWORD_MATCH_START", "# KEYWORD_MATCH_END", kw_embed)

    unanswerable = [
        case["case_id"]
        for case in cases
        if case.get("expected_passage_id") is None
    ]
    unans_items = ",\n    ".join(f"{item!r}" for item in sorted(unanswerable))
    unans_block = (
        "# COHORT_UNANSWERABLE_START\n"
        f"COHORT_UNANSWERABLE: frozenset[str] = frozenset({{\n    {unans_items}\n}})\n"
        "# COHORT_UNANSWERABLE_END"
    )
    _replace_block(
        ABSTENTION,
        "# COHORT_UNANSWERABLE_START",
        "# COHORT_UNANSWERABLE_END",
        unans_block,
    )


if __name__ == "__main__":
    main()