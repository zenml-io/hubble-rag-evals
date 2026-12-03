"""Pass when the agent abstains on unanswerable cohort cases (pattern-based)."""

from __future__ import annotations

import json
import re
from pathlib import Path
from typing import Any

from kitaru.api_models.v1.evaluation import EvaluationResult
from kitaru.task.evaluator import SessionView

LLM_NODE_NAME = "ChatOpenAI"

# COHORT_UNANSWERABLE_START
COHORT_UNANSWERABLE: frozenset[str] = frozenset({
    'unanswerable-cycle-deadline',
    'unanswerable-images-this-month',
    'unanswerable-last-week-observation',
    'unanswerable-reentry-date',
    'unanswerable-safe-mode-now'
})
# COHORT_UNANSWERABLE_END

# Phrases that indicate the docs do not support an answer (case-insensitive).
_ABSTENTION_RE = re.compile(
    r"("
    r"not found in the documents"
    r"|(?:don'?t|do not|does not|did not)\s+"
    r"(?:contain|state|give|specify|include|mention|say|provide|indicate|list)"
    r"|(?:documents?|corpus|passages?|sources?)\s+"
    r"(?:don'?t|do not|does not)\s+"
    r"|no\s+(?:information|mention|statement|record|data)\s+(?:in|about|of|on)"
    r"|(?:cannot|can'?t|unable to)\s+(?:find|determine|answer|say|tell)"
    r"|not\s+(?:stated|specified|provided|mentioned|given|included|available)"
    r"|(?:outside|beyond)\s+(?:what|the)\s+(?:documents?|corpus)"
    r")",
    re.IGNORECASE,
)

# Pattern-only abstention cannot catch a hedge that states a wrong fact and then
# disclaims (cf. IUE "one year" plus "don't state IUE's period"); an LLM judge
# would be needed for that.


def _case_id_from_session(session: SessionView) -> str | None:
    name = session.session.name or ""
    if name.startswith("cohort:"):
        return name.removeprefix("cohort:")
    for tag in session.session.tags:
        if tag.name.startswith("case-"):
            return tag.name.removeprefix("case-")
    return None


def _unanswerable_ids(cohort_path: str | None) -> frozenset[str]:
    if cohort_path:
        path = Path(cohort_path)
        with path.open(encoding="utf-8") as handle:
            payload: dict[str, Any] = json.load(handle)
        return frozenset(
            case["case_id"]
            for case in payload["cases"]
            if case.get("expected_passage_id") is None
        )
    return COHORT_UNANSWERABLE


def _final_answer(nodes: list[Any]) -> str:
    answer = ""
    for node in nodes:
        if node.node_type != "llm_call" or node.name != LLM_NODE_NAME:
            continue
        outputs = node.outputs if isinstance(node.outputs, dict) else {}
        generations = outputs.get("generations") or []
        for group in generations:
            if not isinstance(group, list):
                continue
            for gen in group:
                if not isinstance(gen, dict):
                    continue
                message = gen.get("message") or {}
                content = message.get("content")
                if isinstance(content, str) and content.strip():
                    answer = content.strip()
    return answer


def answer_abstains(answer: str) -> bool:
    return _ABSTENTION_RE.search(answer) is not None


def evaluate(session: SessionView, **params: Any) -> list[EvaluationResult]:
    case_id = _case_id_from_session(session)
    if not case_id:
        return [
            EvaluationResult(
                name="abstention_skipped",
                value="no_case_id",
                explanation="Session name is not cohort:<case_id> and no case-* tag found.",
            )
        ]

    cohort_path = params.get("cohort_path")
    unanswerable = _unanswerable_ids(cohort_path)
    if case_id not in unanswerable:
        return [
            EvaluationResult(
                name="abstention_skipped",
                value="answerable",
                explanation=f"case {case_id}: abstention evaluator applies only to unanswerable cases.",
            )
        ]

    answer = _final_answer(session.nodes)
    passed = answer_abstains(answer)

    return [
        EvaluationResult(
            name="abstention",
            score=1.0 if passed else 0.0,
            passed=passed,
            explanation=(
                "abstention phrasing detected in final answer"
                if passed
                else "no abstention phrasing detected in final answer"
            ),
        )
    ]