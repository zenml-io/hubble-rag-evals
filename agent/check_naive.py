"""Run every English eval case through naive search; print Recall@5, MRR, misses.

Run from the repository root:

    python -m agent.check_naive
"""

from __future__ import annotations

from agent.retrieve import retrieve
from agent.settings import DEFAULT_K
from data import load_corpus_and_cases


def reciprocal_rank(expected_id: str, returned_ids: list[str]) -> float:
    try:
        rank = returned_ids.index(expected_id) + 1
    except ValueError:
        return 0.0
    return 1.0 / rank


def main() -> None:
    passages, cases = load_corpus_and_cases()
    if not cases:
        raise SystemExit("expected English eval cases")

    by_id = {passage.id: passage.text for passage in passages}
    hits_at_k = 0
    mrr_total = 0.0
    misses: list[tuple[str, str, list[str], str]] = []

    for case in cases:
        results = retrieve(case.question, passages, "naive", k=DEFAULT_K)
        returned_ids = [str(item["id"]) for item in results]
        top_text = str(results[0]["text"]) if results else ""
        rank_score = reciprocal_rank(case.expected_passage_id, returned_ids)
        mrr_total += rank_score
        if rank_score > 0.0:
            hits_at_k += 1
        elif len(misses) < 3:
            misses.append((case.question, case.expected_passage_id, returned_ids, top_text))

    n = len(cases)
    recall = hits_at_k / n
    mrr = mrr_total / n
    print(f"cases: {n}")
    print(f"Recall@{DEFAULT_K}: {recall:.4f} ({hits_at_k}/{n})")
    print(f"MRR: {mrr:.4f}")
    print("example_misses:")
    for question, expected_id, returned_ids, top_text in misses:
        expected_text = by_id.get(expected_id, "")
        print(f"  question: {question}")
        print(f"  expected_passage_id: {expected_id}")
        print(f"  returned_ids: {returned_ids}")
        print(f"  expected_passage[:300]: {expected_text[:300]}")
        print(f"  top_returned_passage[:300]: {top_text[:300]}")


if __name__ == "__main__":
    main()
