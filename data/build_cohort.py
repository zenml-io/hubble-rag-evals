"""Build data/cohort.json from naive-search diagnostics.

Run from the repository root:

    python -m data.build_cohort
"""

from __future__ import annotations

import json
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from agent.check_naive import (
    answer_in_passages,
    answer_token_position,
    load_untruncated_tokenizer,
)
from agent.retrieve import retrieve
from agent.settings import DEFAULT_K, DENSE_MAX_INPUT_TOKENS
from data.load import build_corpus, load_rows, passage_id_for

COHORT_PATH = Path(__file__).resolve().parent / "cohort.json"

# Always include: SM4 COS spectrograph; wavelength bands vs JWST.
ANCHOR_IDS = {
    "8abd4f81-bc4c-4733-8f4b-963d68013e06",
    "5e47fce7-8776-4dff-bb96-130ea256b9d9",
}

QUOTAS = {
    "hit_rank1": 10,
    "truncation_miss": 8,
    "other_miss": 6,
    "false_miss": 4,
}

# English dataset UUIDs: iconic facts most readers know before opening the book.
GENERAL_KNOWLEDGE: list[dict[str, str]] = [
    {
        "case_id": "e0d6de11-f7c8-4f03-b59a-0f655f468051",
        "reason": "Discovery launched Hubble in 1990 — widely known; passage anchors the eval to the book.",
    },
    {
        "case_id": "46c01129-52ec-430a-a3df-7996a00258ab",
        "reason": "STS-61 as the first servicing mission is widely known; passage checks the mission-ops detail.",
    },
    {
        "case_id": "b684a7c3-71b4-4724-9240-5105a4135e19",
        "reason": "The flawed primary mirror is textbook Hubble history; naive search often misses the gold passage.",
    },
    {
        "case_id": "e2c92ca0-68be-47b1-9d8f-462585f86af7",
        "reason": "Pillars of Creation is an iconic public image; keeps a real passage id for retrieval evals.",
    },
]

GENERAL_KNOWLEDGE_IDS = {item["case_id"] for item in GENERAL_KNOWLEDGE}

UNANSWERABLE: list[dict[str, str]] = [
    {
        "case_id": "unanswerable-reentry-date",
        "question": "When is Hubble expected to re-enter Earth's atmosphere?",
        "reason": "Future deorbit forecast is outside this static mission-history corpus.",
        "corpus_risk": "medium",
        "corpus_note": "Mentions end-of-mission and Shuttle re-entry context, but not Hubble's atmospheric re-entry schedule.",
    },
    {
        "case_id": "unanswerable-last-week-observation",
        "question": "What did Hubble observe last week?",
        "reason": "Recent observing program is not archived in these passages.",
        "corpus_risk": "low",
        "corpus_note": "No timely observation log in the corpus; safe unanswerable.",
    },
    {
        "case_id": "unanswerable-safe-mode-now",
        "question": "Is Hubble currently in safe mode?",
        "reason": "Live spacecraft health state is not in this historical corpus.",
        "corpus_risk": "medium",
        "corpus_note": "Passages describe past safe-mode events after deployment, not present-day status.",
    },
    {
        "case_id": "unanswerable-images-this-month",
        "question": "Which Hubble images were released this month?",
        "reason": "Current public-affairs release calendar is outside the book.",
        "corpus_risk": "medium",
        "corpus_note": "Image-release policy appears, but not a dated list for the current month.",
    },
    {
        "case_id": "unanswerable-cycle-deadline",
        "question": "What is the deadline for the current Hubble observing cycle?",
        "reason": "Active cycle deadlines change; the book explains the process, not today's date.",
        "corpus_risk": "high",
        "corpus_note": "Proposal deadlines and observing-cycle mechanics are documented without a current-cycle due date.",
    },
]


@dataclass(frozen=True)
class Analyzed:
    case_id: str
    question: str
    expected_answer: str
    expected_passage_id: str
    rank: int | None
    in_top5: bool
    answer_in_top5: bool
    answer_token_pos: int | None
    beyond_limit: bool


def analyze_cases() -> list[Analyzed]:
    rows = [r for r in load_rows() if (r.get("metadata") or {}).get("language") == "en"]
    passages = build_corpus(load_rows())
    by_id = {passage.id: passage.text for passage in passages}
    tokenizer = load_untruncated_tokenizer()

    analyzed: list[Analyzed] = []
    for row in rows:
        question = row["question"]
        expected_answer = row["correct_answer"]
        expected_passage_id = passage_id_for(row["source_document"])
        results = retrieve(question, passages, "naive", k=DEFAULT_K)
        returned_ids = [str(item["id"]) for item in results]
        returned_texts = [str(item["text"]) for item in results]
        rank = returned_ids.index(expected_passage_id) + 1 if expected_passage_id in returned_ids else None
        token_pos = answer_token_position(
            by_id[expected_passage_id], expected_answer, tokenizer
        )
        beyond = token_pos is not None and token_pos >= DENSE_MAX_INPUT_TOKENS
        analyzed.append(
            Analyzed(
                case_id=str(row["uuid"]),
                question=question,
                expected_answer=expected_answer,
                expected_passage_id=expected_passage_id,
                rank=rank,
                in_top5=rank is not None,
                answer_in_top5=answer_in_passages(expected_answer, returned_texts),
                answer_token_pos=token_pos,
                beyond_limit=beyond,
            )
        )
    return analyzed


def diagnostic_category(item: Analyzed) -> str | None:
    if item.rank == 1:
        return "hit_rank1"
    if not item.in_top5 and item.beyond_limit and not item.answer_in_top5:
        return "truncation_miss"
    if not item.in_top5 and item.answer_in_top5:
        return "false_miss"
    if not item.in_top5 and not item.beyond_limit and not item.answer_in_top5:
        return "other_miss"
    return None


def reason_for(item: Analyzed, category: str) -> str:
    if category == "hit_rank1":
        return "Naive dense search ranks the gold passage #1."
    if category == "truncation_miss":
        pos = item.answer_token_pos
        return (
            f"Gold passage not in top {DEFAULT_K}; answer starts at token {pos} "
            f"(≥ {DENSE_MAX_INPUT_TOKENS} truncation window)."
        )
    if category == "other_miss":
        pos = item.answer_token_pos
        pos_note = "unknown" if pos is None else str(pos)
        return (
            f"Gold passage not in top {DEFAULT_K}; answer within truncation "
            f"(token {pos_note}) and answer text absent from returned passages."
        )
    if category == "false_miss":
        return (
            f"Gold passage not in top {DEFAULT_K}, but expected answer text appears "
            "verbatim in a different returned passage."
        )
    if category == "general_knowledge":
        return next(
            (row["reason"] for row in GENERAL_KNOWLEDGE if row["case_id"] == item.case_id),
            "Widely known Hubble fact; dataset passage is the eval label.",
        )
    if item.case_id in ANCHOR_IDS:
        if item.case_id == "8abd4f81-bc4c-4733-8f4b-963d68013e06":
            return (
                "Anchor: SM4 spectrograph (COS); gold at rank 5 with misleading STIS "
                "passages in top 5."
            )
        return (
            "Anchor: wavelength vs JWST; classic retrieval miss (gold passage b4788b48b7e0f217)."
        )
    return "Selected for fixed evaluation cohort."


def to_entry(item: Analyzed, category: str) -> dict[str, Any]:
    return {
        "case_id": item.case_id,
        "question": item.question,
        "expected_answer": item.expected_answer,
        "expected_passage_id": item.expected_passage_id,
        "category": category,
        "reason": reason_for(item, category),
    }


def pick_bucket(items: list[Analyzed], count: int, chosen_ids: set[str]) -> list[Analyzed]:
    picked: list[Analyzed] = []
    for item in sorted(items, key=lambda row: row.case_id):
        if item.case_id in chosen_ids:
            continue
        picked.append(item)
        chosen_ids.add(item.case_id)
        if len(picked) >= count:
            break
    return picked


def build_cohort() -> list[dict[str, Any]]:
    analyzed = analyze_cases()
    by_id = {row.case_id: row for row in analyzed}
    buckets: dict[str, list[Analyzed]] = {}
    for item in analyzed:
        category = diagnostic_category(item)
        if category:
            buckets.setdefault(category, []).append(item)

    chosen: set[str] = set(GENERAL_KNOWLEDGE_IDS)
    entries: list[dict[str, Any]] = []

    for anchor_id in sorted(ANCHOR_IDS):
        anchor = by_id[anchor_id]
        category = diagnostic_category(anchor) or "anchor"
        entries.append(to_entry(anchor, category))
        chosen.add(anchor_id)

    for category, count in (
        ("hit_rank1", QUOTAS["hit_rank1"]),
        ("truncation_miss", QUOTAS["truncation_miss"]),
        ("other_miss", QUOTAS["other_miss"]),
        ("false_miss", QUOTAS["false_miss"]),
    ):
        picked = pick_bucket(buckets.get(category, []), count, chosen)
        for item in picked:
            entries.append(to_entry(item, category))

    for spec in GENERAL_KNOWLEDGE:
        item = by_id[spec["case_id"]]
        entries.append(to_entry(item, "general_knowledge"))

    for item in UNANSWERABLE:
        entry: dict[str, Any] = {
            "case_id": item["case_id"],
            "question": item["question"],
            "expected_answer": "not found in the documents",
            "expected_passage_id": None,
            "category": "unanswerable",
            "reason": item["reason"],
            "corpus_risk": item["corpus_risk"],
            "corpus_note": item["corpus_note"],
        }
        entries.append(entry)

    return entries


def print_summary(entries: list[dict[str, Any]]) -> None:
    counts: dict[str, int] = {}
    for item in entries:
        key = item["category"]
        counts[key] = counts.get(key, 0) + 1

    print(f"cohort_total: {len(entries)}")
    print()
    print("| category | count |")
    print("| --- | ---: |")
    for category in sorted(counts):
        print(f"| {category} | {counts[category]} |")


def main() -> None:
    entries = build_cohort()
    payload = {
        "description": "Fixed evaluation cohort for reproducible runs (regenerate via python -m data.build_cohort).",
        "retriever_baseline": "naive",
        "cases": entries,
    }
    COHORT_PATH.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"wrote {COHORT_PATH}")
    print_summary(entries)
    print()
    print("general_knowledge:")
    for item in entries:
        if item["category"] == "general_knowledge":
            print(f"  - {item['case_id']}: {item['question']}")
    print()
    print("unanswerable (corpus risk):")
    for item in entries:
        if item["category"] == "unanswerable":
            print(f"  - [{item.get('corpus_risk')}] {item['question']}")
            print(f"      {item.get('corpus_note')}")


if __name__ == "__main__":
    main()