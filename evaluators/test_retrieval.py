"""Retrieval scoring per search call."""

from __future__ import annotations

import json
import unittest
from types import SimpleNamespace

from evaluators.retrieval import (
    DEFAULT_K,
    SEARCH_TOOL,
    _metrics,
    _search_passage_id_lists,
)


def _search_node(passage_ids: list[str]) -> SimpleNamespace:
    content = json.dumps({"passages": [{"id": pid, "text": "x"} for pid in passage_ids]})
    return SimpleNamespace(
        node_type="tool_call",
        tool_name=SEARCH_TOOL,
        outputs={"content": content},
    )


class RetrievalMultiSearchTest(unittest.TestCase):
    def test_two_searches_gold_in_second_call_rank_one(self) -> None:
        gold = "0748430b20d4c32c"
        nodes = [
            _search_node(["aaa" * 4 + "1111" for _ in range(5)]),
            _search_node([gold, "bbb" * 4 + "2222", "ccc" * 4 + "3333"]),
        ]
        calls = _search_passage_id_lists(nodes)
        recall, mrr, rank, matched, call_idx = _metrics(calls, [gold], k=DEFAULT_K)
        self.assertTrue(recall)
        self.assertEqual(mrr, 1.0)
        self.assertEqual(rank, 1)
        self.assertEqual(matched, gold)
        self.assertEqual(call_idx, 2)

    def test_single_search_unchanged(self) -> None:
        gold = "0886aba01bddddde"
        filler = [
            "1111111111111111",
            "2222222222222222",
            "3333333333333333",
            "4444444444444444",
            "5555555555555555",
        ]
        returned = filler + [gold]
        recall, mrr, rank, matched, call_idx = _metrics([returned], [gold], k=DEFAULT_K)
        self.assertFalse(recall)
        self.assertAlmostEqual(mrr, 1.0 / 6)
        self.assertEqual(rank, 6)
        self.assertEqual(matched, gold)
        self.assertEqual(call_idx, 1)

        nodes = [_search_node(returned)]
        calls = _search_passage_id_lists(nodes)
        self.assertEqual(len(calls), 1)
        recall2, mrr2, rank2, _, call2 = _metrics(calls, [gold], k=DEFAULT_K)
        self.assertEqual((recall, mrr, rank, call_idx), (recall2, mrr2, rank2, call2))


if __name__ == "__main__":
    unittest.main()