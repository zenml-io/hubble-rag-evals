"""Print corpus and eval-case counts, plus one example case.

Run from the repository root:

    python -m data
"""

from __future__ import annotations

from data.load import load_corpus_and_cases


def main() -> None:
    passages, cases = load_corpus_and_cases()
    print(f"passages: {len(passages)}")
    print(f"english_eval_cases: {len(cases)}")
    if not cases:
        raise SystemExit("expected at least one English eval case")
    example = cases[0]
    print("example_case:")
    print(f"  question: {example.question}")
    print(f"  expected_answer: {example.expected_answer}")
    print(f"  expected_passage_id: {example.expected_passage_id}")


if __name__ == "__main__":
    main()
