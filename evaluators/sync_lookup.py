"""Refresh embedded cohort lookups and shared keyword helpers."""

from __future__ import annotations

import re
import textwrap
from pathlib import Path
from data.cohort import load_cohort_cases

EVALUATORS = Path(__file__).resolve().parent
RETRIEVAL = EVALUATORS / "retrieval.py"
CITATION_GROUNDED = EVALUATORS / "citation_grounded.py"
ANSWER_CORRECT = EVALUATORS / "answer_correct.py"
ABSTENTION = EVALUATORS / "abstention.py"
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

    lookup = {case["case_id"]: case.get("expected_passage_id") for case in cases}
    items = ",\n    ".join(f'"{key}": {value!r}' for key, value in lookup.items())
    retrieval_block = (
        "# COHORT_LOOKUP_START\n"
        f"COHORT_LOOKUP: dict[str, str | None] = {{\n    {items}\n}}\n"
        "# COHORT_LOOKUP_END"
    )
    _replace_block(RETRIEVAL, "# COHORT_LOOKUP_START", "# COHORT_LOOKUP_END", retrieval_block)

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