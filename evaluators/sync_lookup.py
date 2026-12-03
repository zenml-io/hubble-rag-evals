"""Refresh embedded cohort lookups after editing data/cohort.json."""

from __future__ import annotations

import re
from pathlib import Path

from data.cohort import load_cohort_cases

RETRIEVAL = Path(__file__).resolve().parent / "retrieval.py"
CITATION_GROUNDED = Path(__file__).resolve().parent / "citation_grounded.py"


def _replace_block(path: Path, start: str, end: str, block: str) -> None:
    text = path.read_text(encoding="utf-8")
    pattern = re.escape(start) + r".*?" + re.escape(end)
    text = re.sub(pattern, block, text, flags=re.S)
    path.write_text(text, encoding="utf-8")
    print(f"Updated {path}")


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

    keywords = {
        case["case_id"]: case["answer_keywords"]
        for case in cases
        if case.get("expected_passage_id") is not None and case.get("answer_keywords")
    }
    kw_items = ",\n    ".join(
        f'"{key}": {repr(value)}' for key, value in keywords.items()
    )
    keywords_block = (
        "# COHORT_KEYWORDS_START\n"
        f"COHORT_KEYWORDS: dict[str, list[str]] = {{\n    {kw_items}\n}}\n"
        "# COHORT_KEYWORDS_END"
    )
    _replace_block(
        CITATION_GROUNDED,
        "# COHORT_KEYWORDS_START",
        "# COHORT_KEYWORDS_END",
        keywords_block,
    )


if __name__ == "__main__":
    main()