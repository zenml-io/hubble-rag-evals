"""Recall@k and MRR from recorded search tool results.

Answer key: bundled ``COHORT_LOOKUP`` (synced from ``data/cohort.json``) or
optional ``cohort_path`` param when the worker has the repo checkout.
"""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from kitaru.api_models.v1.evaluation import EvaluationResult
from kitaru.task.evaluator import SessionView

SEARCH_TOOL = "search"
DEFAULT_K = 5

# COHORT_LOOKUP_START
COHORT_LOOKUP: dict[str, str | None] = {
    "5e47fce7-8776-4dff-bb96-130ea256b9d9": 'b4788b48b7e0f217',
    "8abd4f81-bc4c-4733-8f4b-963d68013e06": '6fe1e46bfa1baa45',
    "028a8a27-88cb-47b3-93b6-03faef6a6213": '1c92fb01fbb6f3cb',
    "03085c6e-839c-4fad-a985-4e7190b31b77": '28c61e2f38da1c26',
    "0309b1c5-7812-4ab4-b17e-a6eef63a2c7b": '5038da6d52d96b7d',
    "048e7546-4ed1-49b0-9535-4cd17bc3747f": '66dc1194c0a538a2',
    "06c55a18-0960-4b3e-a688-9eec71cfbce2": '80c796eab7b3e492',
    "06ea4b17-47e4-4a29-bb77-8de466b04441": '5038da6d52d96b7d',
    "0c233047-a0a0-4780-812d-b3a2f345d50e": '5038da6d52d96b7d',
    "12ab8b90-cc8c-4f7f-8496-495ccea4aa7a": 'c1f6fbd5e4cb928c',
    "156a1207-fa97-499d-af66-f23e7829572e": '67d24be1ea6a7450',
    "16eb2775-3342-4a48-a71f-031b74a77764": 'ef53901a1a298c6b',
    "0eebfe23-e487-4e54-9866-67fe0a6456d3": '70e2f18b67a03d39',
    "151c8757-b7a7-44b8-aaf6-dbed5d811db4": 'ecb9a479d01e525f',
    "16b6f3d5-43c7-44bd-b084-49a79f9e4abb": '266a199c4489f4a1',
    "1f9b3657-1178-431b-8f87-061d8eb91dd0": '0886aba01bddddde',
    "200b04e8-6eda-45c3-841e-a0ae71ac5bef": '0886aba01bddddde',
    "2855e462-5e50-472b-9f99-22ee835f065f": '41311314c93f39ae',
    "2a9aaf80-f1e1-47af-9d73-2a432e3bcc1c": '97e17b09006bcba9',
    "2e023c75-611e-496e-bbcd-2134d7721741": '37475880c6ef46e1',
    "055956d2-9d29-4654-bf49-4629974298b1": '59c34d22fe530e9b',
    "0b0950c7-5b56-4233-846f-9f03abbdd439": '18fde5b7cc2af910',
    "0cd701ca-2e53-4e60-b4f4-980b7a835598": '40b58b360077ef84',
    "0f4ccaec-4199-4462-a9fc-573e1b2dbbf1": '338eff8d5bef812c',
    "1123d131-7a67-455c-94de-3cd6d0ed8a95": '0748430b20d4c32c',
    "12d75afb-e06f-4619-a58f-931079890f20": '365260fefd6871e8',
    "04872b9b-4a92-4269-9ace-24b1273648b6": '18eb0be8733cda6c',
    "12e92235-7eda-4786-949b-ef71613886af": 'e9f46227d68c4344',
    "41260b23-74aa-48b2-900d-0018cffd6b81": 'b1878e5581376e1b',
    "53f0360a-1e92-4a20-991c-63de9f69cbe5": '0441b8d81d139a34',
    "e0d6de11-f7c8-4f03-b59a-0f655f468051": '99dc035d4a926947',
    "46c01129-52ec-430a-a3df-7996a00258ab": 'fcb52c0b9ce7e1aa',
    "b684a7c3-71b4-4724-9240-5105a4135e19": 'b0148ee1853ddf62',
    "e2c92ca0-68be-47b1-9d8f-462585f86af7": '3dacf196fb39adfc',
    "unanswerable-reentry-date": None,
    "unanswerable-last-week-observation": None,
    "unanswerable-safe-mode-now": None,
    "unanswerable-images-this-month": None,
    "unanswerable-cycle-deadline": None
}
# COHORT_LOOKUP_END


def _case_id_from_session(session: SessionView) -> str | None:
    name = session.session.name or ""
    if name.startswith("cohort:"):
        return name.removeprefix("cohort:")
    for tag in session.session.tags:
        if tag.name.startswith("case-"):
            return tag.name.removeprefix("case-")
    return None


def _answer_key(cohort_path: str | None) -> dict[str, str | None]:
    """case_id -> expected_passage_id (None for unanswerable)."""

    if cohort_path:
        path = Path(cohort_path)
        with path.open(encoding="utf-8") as handle:
            payload: dict[str, Any] = json.load(handle)
        return {
            case["case_id"]: case.get("expected_passage_id")
            for case in payload["cases"]
        }
    return COHORT_LOOKUP


def _search_passage_ids(nodes: list[Any], *, tool_name: str = SEARCH_TOOL) -> list[str]:
    ids: list[str] = []
    for node in nodes:
        if node.node_type != "tool_call" or node.tool_name != tool_name:
            continue
        outputs = node.outputs if isinstance(node.outputs, dict) else {}
        content = outputs.get("content")
        if content is None and isinstance(outputs.get("payload"), dict):
            content = outputs["payload"].get("content")
        if not isinstance(content, str):
            continue
        try:
            payload = json.loads(content)
        except json.JSONDecodeError:
            continue
        for item in payload.get("passages") or []:
            if isinstance(item, dict) and "id" in item:
                ids.append(str(item["id"]))
    return ids


def _metrics(
    returned: list[str], expected: str, *, k: int
) -> tuple[bool, float, int | None]:
    expected_norm = expected.lower()
    rank: int | None = None
    for index, passage_id in enumerate(returned, start=1):
        if passage_id.lower() == expected_norm:
            rank = index
            break
    recall = rank is not None and rank <= k
    mrr = 0.0 if rank is None else 1.0 / rank
    return recall, mrr, rank


def evaluate(session: SessionView, **params: Any) -> list[EvaluationResult]:
    case_id = _case_id_from_session(session)
    if not case_id:
        return [
            EvaluationResult(
                name="retrieval_skipped",
                value="no_case_id",
                explanation="Session name is not cohort:<case_id> and no case-* tag found.",
            )
        ]

    key = _answer_key(params.get("cohort_path"))
    if case_id not in key:
        return [
            EvaluationResult(
                name="retrieval_skipped",
                value="unknown_case",
                explanation=f"case_id {case_id!r} is not in the cohort answer key.",
            )
        ]

    expected = key[case_id]
    if expected is None:
        return [
            EvaluationResult(
                name="retrieval_skipped",
                value="unanswerable",
                explanation=f"case {case_id}: expected_passage_id is null (abstention case).",
            )
        ]

    k = int(params.get("k", DEFAULT_K))
    returned = _search_passage_ids(session.nodes)
    recall, mrr, rank = _metrics(returned, expected, k=k)

    rank_text = "not in results" if rank is None else str(rank)
    return [
        EvaluationResult(
            name="recall_at_5",
            score=recall,
            passed=recall,
            explanation=(
                f"expected {expected} at rank {rank_text} "
                f"among {len(returned)} result(s); k={k}"
            ),
        ),
        EvaluationResult(
            name="mrr",
            score=mrr,
            passed=mrr >= (1.0 / k),
            explanation=f"expected {expected} at rank {rank_text}",
        ),
    ]