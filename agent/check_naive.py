"""Run every English eval case through naive search; print Recall@5, MRR, misses.

Run from the repository root:

    python -m agent.check_naive
"""

from __future__ import annotations

from agent.retrieve import _dense_model, retrieve
from agent.settings import DEFAULT_K, DENSE_MAX_INPUT_TOKENS, DENSE_MODEL
from data import load_corpus_and_cases
from data.types import EvalCase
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


def main() -> None:
    passages, cases = load_corpus_and_cases()
    if not cases:
        raise SystemExit("expected English eval cases")

    by_id = {passage.id: passage.text for passage in passages}
    hits_at_k = 0
    mrr_total = 0.0
    example_misses: list[tuple[str, str, list[str], str]] = []
    miss_cases: list[EvalCase] = []
    hit_cases: list[EvalCase] = []
    answer_in_top5_misses = 0

    for case in cases:
        results = retrieve(case.question, passages, "naive", k=DEFAULT_K)
        returned_ids = [str(item["id"]) for item in results]
        returned_texts = [str(item["text"]) for item in results]
        top_text = returned_texts[0] if returned_texts else ""
        rank_score = reciprocal_rank(case.expected_passage_id, returned_ids)
        mrr_total += rank_score
        if rank_score > 0.0:
            hits_at_k += 1
            hit_cases.append(case)
            continue

        miss_cases.append(case)
        if answer_in_passages(case.expected_answer, returned_texts):
            answer_in_top5_misses += 1
        if len(example_misses) < 3:
            example_misses.append(
                (case.question, case.expected_passage_id, returned_ids, top_text)
            )

    n = len(cases)
    recall = hits_at_k / n
    mrr = mrr_total / n
    miss_count = len(miss_cases)
    hit_words = [word_count(by_id[case.expected_passage_id]) for case in hit_cases]
    miss_words = [word_count(by_id[case.expected_passage_id]) for case in miss_cases]
    avg_hit_words = sum(hit_words) / len(hit_words) if hit_words else 0.0
    avg_miss_words = sum(miss_words) / len(miss_words) if miss_words else 0.0

    tokenizer = load_untruncated_tokenizer()
    hit_positions = [
        answer_token_position(
            by_id[case.expected_passage_id], case.expected_answer, tokenizer
        )
        for case in hit_cases
    ]
    miss_positions = [
        answer_token_position(
            by_id[case.expected_passage_id], case.expected_answer, tokenizer
        )
        for case in miss_cases
    ]
    hit_beyond, hit_known, hit_beyond_rate = share_beyond_limit(
        hit_positions, DENSE_MAX_INPUT_TOKENS
    )
    miss_beyond, miss_known, miss_beyond_rate = share_beyond_limit(
        miss_positions, DENSE_MAX_INPUT_TOKENS
    )

    print(f"dense_model: {DENSE_MODEL}")
    print(f"dense_max_input_tokens: {DENSE_MAX_INPUT_TOKENS}")
    print(f"cases: {n}")
    print(f"Recall@{DEFAULT_K}: {recall:.4f} ({hits_at_k}/{n})")
    print(f"MRR: {mrr:.4f}")
    print(
        f"answer_found_in_top_{DEFAULT_K}_on_misses: "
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
    print("example_misses:")
    for question, expected_id, returned_ids, top_text in example_misses:
        expected_text = by_id.get(expected_id, "")
        print(f"  question: {question}")
        print(f"  expected_passage_id: {expected_id}")
        print(f"  returned_ids: {returned_ids}")
        print(f"  expected_passage[:300]: {expected_text[:300]}")
        print(f"  top_returned_passage[:300]: {top_text[:300]}")


if __name__ == "__main__":
    main()
