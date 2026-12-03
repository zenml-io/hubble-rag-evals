"""Pass when the final answer text contains all answer_keywords (whole-word match)."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from kitaru.api_models.v1.evaluation import EvaluationResult
from kitaru.task.evaluator import SessionView

LLM_NODE_NAME = "ChatOpenAI"

# COHORT_ANSWER_KEYWORDS_START
COHORT_ANSWER_KEYWORDS: dict[str, list[str]] = {
    "5e47fce7-8776-4dff-bb96-130ea256b9d9": ['ultraviolet', 'visible'],
    "8abd4f81-bc4c-4733-8f4b-963d68013e06": ['COS|Cosmic Origins Spectrograph'],
    "028a8a27-88cb-47b3-93b6-03faef6a6213": ['4096 by 2048'],
    "03085c6e-839c-4fad-a985-4e7190b31b77": ['Johns Hopkins', 'Homewood'],
    "0309b1c5-7812-4ab4-b17e-a6eef63a2c7b": ['heat'],
    "048e7546-4ed1-49b0-9535-4cd17bc3747f": ['five percent'],
    "06c55a18-0960-4b3e-a688-9eec71cfbce2": ['ACS|Advanced Camera for Surveys'],
    "06ea4b17-47e4-4a29-bb77-8de466b04441": ['cryogenically cooled'],
    "0c233047-a0a0-4780-812d-b3a2f345d50e": ['spherical aberration'],
    "12ab8b90-cc8c-4f7f-8496-495ccea4aa7a": ['Hughes Danbury'],
    "156a1207-fa97-499d-af66-f23e7829572e": ['four-fifths'],
    "16eb2775-3342-4a48-a71f-031b74a77764": ["O'Keefe"],
    "0eebfe23-e487-4e54-9866-67fe0a6456d3": ['highly elliptical'],
    "151c8757-b7a7-44b8-aaf6-dbed5d811db4": ['PHAT|Panchromatic Hubble Andromeda Treasury'],
    "16b6f3d5-43c7-44bd-b084-49a79f9e4abb": ['Cepollina'],
    "1f9b3657-1178-431b-8f87-061d8eb91dd0": ['six months|6 months'],
    "200b04e8-6eda-45c3-841e-a0ae71ac5bef": ['Weiler'],
    "2855e462-5e50-472b-9f99-22ee835f065f": ['2036'],
    "2a9aaf80-f1e1-47af-9d73-2a432e3bcc1c": ['Rate Sensor Units'],
    "2e023c75-611e-496e-bbcd-2134d7721741": ['Betelgeuse'],
    "055956d2-9d29-4654-bf49-4629974298b1": ['calibrated'],
    "0b0950c7-5b56-4233-846f-9f03abbdd439": ['titanium rods'],
    "0cd701ca-2e53-4e60-b4f4-980b7a835598": ['solar arrays', 'power control units'],
    "0f4ccaec-4199-4462-a9fc-573e1b2dbbf1": ['WFC3|Wide Field Camera 3'],
    "1123d131-7a67-455c-94de-3cd6d0ed8a95": ['ESA|European Space Agency'],
    "12d75afb-e06f-4619-a58f-931079890f20": ['NICMOS'],
    "04872b9b-4a92-4269-9ace-24b1273648b6": ['International Space Station'],
    "12e92235-7eda-4786-949b-ef71613886af": ['Discovery'],
    "41260b23-74aa-48b2-900d-0018cffd6b81": ['2011'],
    "53f0360a-1e92-4a20-991c-63de9f69cbe5": ['spherical aberration'],
    "e0d6de11-f7c8-4f03-b59a-0f655f468051": ['Discovery'],
    "46c01129-52ec-430a-a3df-7996a00258ab": ['STS-61'],
    "b684a7c3-71b4-4724-9240-5105a4135e19": ['spherical aberration', 'primary mirror'],
    "e2c92ca0-68be-47b1-9d8f-462585f86af7": ['Pillars of Creation']
}
# COHORT_ANSWER_KEYWORDS_END


# KEYWORD_MATCH_START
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
# KEYWORD_MATCH_END


def _case_id_from_session(session: SessionView) -> str | None:
    name = session.session.name or ""
    if name.startswith("cohort:"):
        return name.removeprefix("cohort:")
    for tag in session.session.tags:
        if tag.name.startswith("case-"):
            return tag.name.removeprefix("case-")
    return None


def _keywords_for_case(case: dict[str, Any]) -> list[str] | None:
    answer_only = case.get("answer_keywords_answer_only")
    if answer_only:
        return answer_only
    return case.get("answer_keywords")


def _keywords_key(cohort_path: str | None) -> dict[str, list[str]]:
    if cohort_path:
        path = Path(cohort_path)
        with path.open(encoding="utf-8") as handle:
            payload: dict[str, Any] = json.load(handle)
        out: dict[str, list[str]] = {}
        for case in payload["cases"]:
            if case.get("expected_passage_id") is None:
                continue
            kw = _keywords_for_case(case)
            if kw:
                out[case["case_id"]] = kw
        return out
    return COHORT_ANSWER_KEYWORDS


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


def evaluate(session: SessionView, **params: Any) -> list[EvaluationResult]:
    case_id = _case_id_from_session(session)
    if not case_id:
        return [
            EvaluationResult(
                name="answer_correct_skipped",
                value="no_case_id",
                explanation="Session name is not cohort:<case_id> and no case-* tag found.",
            )
        ]

    cohort_path = params.get("cohort_path")
    keywords_map = _keywords_key(cohort_path)
    if case_id not in keywords_map:
        return [
            EvaluationResult(
                name="answer_correct_skipped",
                value="unanswerable_or_unknown",
                explanation=(
                    f"case {case_id}: not in answerable keyword map "
                    "(unanswerable or missing answer_keywords)."
                ),
            )
        ]

    answer_keywords = keywords_map[case_id]
    answer = _final_answer(session.nodes)
    passed = text_contains_all_keywords(answer, answer_keywords)

    return [
        EvaluationResult(
            name="answer_correct",
            score=1.0 if passed else 0.0,
            passed=passed,
            explanation=(
                f"answer_keywords {answer_keywords!r} "
                f"{'all matched' if passed else 'not all matched'} in final answer text"
            ),
        )
    ]