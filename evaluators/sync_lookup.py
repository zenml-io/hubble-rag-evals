"""Refresh COHORT_LOOKUP in retrieval.py after editing data/cohort.json."""

from __future__ import annotations

import re
from pathlib import Path

from data.cohort import load_cohort_cases

RETRIEVAL = Path(__file__).resolve().parent / "retrieval.py"


def main() -> None:
    lookup = {case["case_id"]: case.get("expected_passage_id") for case in load_cohort_cases()}
    items = ",\n    ".join(f'"{key}": {value!r}' for key, value in lookup.items())
    block = (
        "# COHORT_LOOKUP_START\n"
        f"COHORT_LOOKUP: dict[str, str | None] = {{\n    {items}\n}}\n"
        "# COHORT_LOOKUP_END"
    )
    text = RETRIEVAL.read_text(encoding="utf-8")
    text = re.sub(
        r"# COHORT_LOOKUP_START.*?# COHORT_LOOKUP_END",
        block,
        text,
        flags=re.S,
    )
    RETRIEVAL.write_text(text, encoding="utf-8")
    print(f"Updated {RETRIEVAL}")


if __name__ == "__main__":
    main()