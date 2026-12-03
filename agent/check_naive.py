"""Run every English eval case through naive and hybrid search; print Recall@5 and MRR.

Run from the repository root:

    python -m agent.check_naive
"""

from __future__ import annotations

import json
from pathlib import Path

from agent.retrieve import _dense_model, retrieve
from agent.settings import DEFAULT_K, DENSE_MAX_INPUT_TOKENS, DENSE_MODEL, RRF_K, SPARSE_MODEL
from data import load_corpus_and_cases
from data.cohort import load_cohort_cases
from data.types import EvalCase, Passage
from tokenizers import Tokenizer


def reciprocal_rank(expected_id: str, returned_ids: list[str]) -> float:
    try:
        rank = returned_ids.index(expected_id) + 1
    except ValueError:
        return 0.0
    return 1.0 / rank


def word_count(text: str) -> int:
    return len(text.split())


def answer_in_passages(answer: str, texts: list[str]) -> bool:
    needle = answer.casefold()
    return any(needle in text.casefold() for text in texts)


def load_untruncated_tokenizer() -> Tokenizer:
    """Copy fastembed's tokenizer without truncation so we can measure real token offsets."""

    raw = _dense_model().model.tokenizer
    tokenizer = Tokenizer.from_str(raw.to_str())
    tokenizer.no_truncation()
    return tokenizer


def answer_token_position(
    passage: str, answer: str, tokenizer: Tokenizer
) -> int | None:
    """0-based token index where the answer first appears, or None if absent."""

    haystack = passage.casefold()
    needle = answer.casefold()
    char_index = haystack.find(needle)
    if char_index < 0:
        return None
    return len(tokenizer.encode(passage[:char_index], add_special_tokens=False).ids)


def share_beyond_limit(positions: list[int | None], limit: int) -> tuple[int, int, float]:
    """Count cases whose answer starts at or after ``limit`` tokens."""

    known = [pos for pos in positions if pos is not None]
    beyond = sum(1 for pos in known if pos >= limit)
    n = len(known)
    rate = beyond / n if n else 0.0
    return beyond, n, rate


def corrected_passage_id(
    case: EvalCase, cohort_by_question: dict[str, str | None]
) -> str:
    """Prefer cohort gold passage when this question is in the fixed cohort."""

    cohort_id = cohort_by_question.get(case.question)
    if cohort_id:
        return cohort_id
    return case.expected_passage_id


def evaluate_setting(
    setting: str,
    passages: list[Passage],
    cases: list[EvalCase],
    cohort_by_question: dict[str, str | None],
) -> tuple[float, float, int, list[EvalCase], list[EvalCase]]:
    hits_at_k = 0
    mrr_total = 0.0
    miss_cases: list[EvalCase] = []
    hit_cases: list[EvalCase] = []

    for case in cases:
        expected_id = corrected_passage_id(case, cohort_by_question)
        results = retrieve(case.question, passages, setting, k=DEFAULT_K)
        returned_ids = [str(item["id"]) for item in results]
        rank_score = reciprocal_rank(expected_id, returned_ids)
        mrr_total += rank_score
        if rank_score > 0.0:
            hits_at_k += 1
            hit_cases.append(case)
        else:
            miss_cases.append(case)

    n = len(cases)
    return hits_at_k / n, mrr_total / n, hits_at_k, hit_cases, miss_cases


def main() -> None:
    passages, cases = load_corpus_and_cases()
    if not cases:
        raise SystemExit("expected English eval cases")

    cohort_by_question = {
        row["question"]: row.get("expected_passage_id")
        for row in load_cohort_cases()
    }

    by_id = {passage.id: passage.text for passage in passages}
    naive_recall, naive_mrr, naive_hits, hit_cases, miss_cases = evaluate_setting(
        "naive", passages, cases, cohort_by_question
    )
    hybrid_recall, hybrid_mrr, hybrid_hits, hybrid_hit_cases, hybrid_miss_cases = evaluate_setting(
        "hybrid", passages, cases, cohort_by_question
    )

    miss_count = len(miss_cases)
    answer_in_top5_misses = 0
    example_misses: list[tuple[str, str, list[str], str]] = []
    for case in miss_cases:
        expected_id = corrected_passage_id(case, cohort_by_question)
        returned_texts = [
            str(item["text"])
            for item in retrieve(case.question, passages, "naive", k=DEFAULT_K)
        ]
        if answer_in_passages(case.expected_answer, returned_texts):
            answer_in_top5_misses += 1
        if len(example_misses) < 3:
            top_text = returned_texts[0] if returned_texts else ""
            returned_ids = [
                str(item["id"])
                for item in retrieve(case.question, passages, "naive", k=DEFAULT_K)
            ]
            example_misses.append(
                (case.question, expected_id, returned_ids, top_text)
            )

    hit_words = [
        word_count(by_id[corrected_passage_id(case, cohort_by_question)])
        for case in hit_cases
    ]
    miss_words = [
        word_count(by_id[corrected_passage_id(case, cohort_by_question)])
        for case in miss_cases
    ]
    avg_hit_words = sum(hit_words) / len(hit_words) if hit_words else 0.0
    avg_miss_words = sum(miss_words) / len(miss_words) if miss_words else 0.0

    tokenizer = load_untruncated_tokenizer()
    hit_positions = [
        answer_token_position(
            by_id[corrected_passage_id(case, cohort_by_question)],
            case.expected_answer,
            tokenizer,
        )
        for case in hit_cases
    ]
    miss_positions = [
        answer_token_position(
            by_id[corrected_passage_id(case, cohort_by_question)],
            case.expected_answer,
            tokenizer,
        )
        for case in miss_cases
    ]
    hit_beyond, hit_known, hit_beyond_rate = share_beyond_limit(
        hit_positions, DENSE_MAX_INPUT_TOKENS
    )
    miss_beyond, miss_known, miss_beyond_rate = share_beyond_limit(
        miss_positions, DENSE_MAX_INPUT_TOKENS
    )

    n = len(cases)
    print(f"dense_model: {DENSE_MODEL}")
    print(f"sparse_model: {SPARSE_MODEL}")
    print(f"rrf_k: {RRF_K}")
    print(f"dense_max_input_tokens: {DENSE_MAX_INPUT_TOKENS}")
    print(f"cases: {n} (cohort-corrected expected_passage_id when applicable)")
    print()
    print(f"{'':12}  Recall@{DEFAULT_K}              MRR")
    print(
        f"{'naive':12}  {naive_recall:.4f} ({naive_hits}/{n})   {naive_mrr:.4f}"
    )
    print(
        f"{'hybrid':12}  {hybrid_recall:.4f} ({hybrid_hits}/{n})   {hybrid_mrr:.4f}"
    )
    print()
    print(
        f"answer_found_in_top_{DEFAULT_K}_on_naive_misses: "
        f"{answer_in_top5_misses}/{miss_count}"
    )
    print(f"avg_expected_passage_words_hits: {avg_hit_words:.1f}")
    print(f"avg_expected_passage_words_misses: {avg_miss_words:.1f}")
    print(
        f"answer_beyond_input_limit_hits: {hit_beyond}/{hit_known} "
        f"({hit_beyond_rate:.4f})"
    )
    print(
        f"answer_beyond_input_limit_misses: {miss_beyond}/{miss_known} "
        f"({miss_beyond_rate:.4f})"
    )

    cohort_path = Path(__file__).resolve().parent.parent / "data" / "cohort.json"
    cohort_cases = json.loads(cohort_path.read_text())["cases"]
    truncation = [c for c in cohort_cases if c.get("category") == "truncation_miss"]
    print()
    print(f"truncation_miss cohort ({len(truncation)} cases), hybrid top-{DEFAULT_K}:")
    for row in truncation:
        question = row["question"]
        expected_id = row["expected_passage_id"]
        case = next(c for c in cases if c.question == question)
        naive_ids = [
            str(item["id"]) for item in retrieve(question, passages, "naive", k=DEFAULT_K)
        ]
        hybrid_ids = [
            str(item["id"]) for item in retrieve(question, passages, "hybrid", k=DEFAULT_K)
        ]
        naive_hit = expected_id in naive_ids
        hybrid_hit = expected_id in hybrid_ids
        print(
            f"  {row['case_id'][:8]}…  naive={'yes' if naive_hit else 'no':3}  "
            f"hybrid={'yes' if hybrid_hit else 'no':3}  gold={expected_id}"
        )

    print("example_naive_misses:")
    for question, expected_id, returned_ids, top_text in example_misses:
        expected_text = by_id.get(expected_id, "")
        print(f"  question: {question}")
        print(f"  expected_passage_id: {expected_id}")
        print(f"  returned_ids: {returned_ids}")
        print(f"  expected_passage[:300]: {expected_text[:300]}")
        print(f"  top_returned_passage[:300]: {top_text[:300]}")


if __name__ == "__main__":
    main()