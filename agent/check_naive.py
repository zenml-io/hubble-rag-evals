"""Run every English eval case through naive search; print Recall@5, MRR, misses.

Run from the repository root:

    python -m agent.check_naive
"""

from __future__ import annotations

from agent.retrieve import retrieve
from agent.settings import DEFAULT_K
from data import load_corpus_and_cases
from data.types import EvalCase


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

    print(f"cases: {n}")
    print(f"Recall@{DEFAULT_K}: {recall:.4f} ({hits_at_k}/{n})")
    print(f"MRR: {mrr:.4f}")
    print(
        f"answer_found_in_top_{DEFAULT_K}_on_misses: "
        f"{answer_in_top5_misses}/{miss_count}"
    )
    print(f"avg_expected_passage_words_hits: {avg_hit_words:.1f}")
    print(f"avg_expected_passage_words_misses: {avg_miss_words:.1f}")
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
