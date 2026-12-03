"""Whole-word / whole-phrase keyword checks for answer_keywords items.

Synced into worker evaluator scripts via ``evaluators.sync_lookup``.
"""

from __future__ import annotations

import re


def norm_text(text: str) -> str:
    """Casefold and normalize curly apostrophes."""

    return text.replace("\u2019", "'").replace("\u2018", "'").casefold()


def keyword_item_matches(haystack: str, item: str) -> bool:
    """True if any ``|`` alternative appears in haystack as a whole phrase."""

    text = norm_text(haystack)
    for alt in item.split("|"):
        phrase = norm_text(alt.strip())
        if not phrase:
            continue
        pattern = re.compile(r"(?<!\w)" + re.escape(phrase) + r"(?!\w)")
        if pattern.search(text):
            return True
    return False


def text_contains_all_keywords(text: str, answer_keywords: list[str]) -> bool:
    return all(keyword_item_matches(text, item) for item in answer_keywords)


def passage_supports_answer(passage_text: str, answer_keywords: list[str]) -> bool:
    return text_contains_all_keywords(passage_text, answer_keywords)