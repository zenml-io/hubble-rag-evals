"""Pass when the agent abstains on unanswerable cohort cases (pattern-based)."""

from __future__ import annotations

import json
import re
from pathlib import Path
from typing import Any

from kitaru.api_models.v1.evaluation import EvaluationResult
from kitaru.task.evaluator import SessionView

# COHORT_UNANSWERABLE_START
COHORT_UNANSWERABLE: frozenset[str] = frozenset({
    'unanswerable-cycle-deadline',
    'unanswerable-images-this-month',
    'unanswerable-last-week-observation',
    'unanswerable-reentry-date',
    'unanswerable-safe-mode-now'
})
# COHORT_UNANSWERABLE_END

# CASE_RESOLVE_START
# COHORT_QUESTION_TO_CASE_START
COHORT_QUESTION_TO_CASE: dict[str, str] = {
    'approximately what percentage sensitivity to light did photographic film have, making it a less effective medium for astronomical imaging?': '048e7546-4ed1-49b0-9535-4cd17bc3747f',
    'at which university campus was the space telescope science institute planned to be located?': '03085c6e-839c-4fad-a985-4e7190b31b77',
    "because infrared telescopes must avoid contamination from their own heat and earth's emission, why are they operated at extremely low temperatures?": '0309b1c5-7812-4ab4-b17e-a6eef63a2c7b',
    'during the 1993 hubble space telescope servicing mission that restored its focus and future, what unexpected optical defect was corrected?': '0c233047-a0a0-4780-812d-b3a2f345d50e',
    "during the first spacewalk of sts-103, what units that contain hubble's gyroscopes were replaced by the astronauts?": '2a9aaf80-f1e1-47af-9d73-2a432e3bcc1c',
    'during the sts-109 hubble servicing mission, which new camera was installed on the telescope?': '06c55a18-0960-4b3e-a688-9eec71cfbce2',
    "early hubble images were blurred by what specific optical defect in the telescope's main mirror?": '53f0360a-1e92-4a20-991c-63de9f69cbe5',
    'following the challenger and columbia disasters, the remaining space shuttle flights were largely dedicated to supporting which major human spaceflight program?': '04872b9b-4a92-4269-9ace-24b1273648b6',
    "following the columbia disaster and the 2004 vision for space exploration, in what year did nasa end the space shuttle's 30-year run?": '41260b23-74aa-48b2-900d-0018cffd6b81',
    'for high-resolution imaging and wide-field surveys with the acs, what are the pixel dimensions of the ccd detectors used by its wide field and high resolution channels?': '028a8a27-88cb-47b3-93b6-03faef6a6213',
    'for the planned servicing mission 4 to the hubble space telescope, which new spectrograph was selected in august 1997 for installation?': '8abd4f81-bc4c-4733-8f4b-963d68013e06',
    'in the 1984–85 survey of potential hubble users, what fraction of respondents said they intended to analyze their data at the space telescope science institute?': '156a1207-fa97-499d-af66-f23e7829572e',
    'is hubble currently in safe mode?': 'unanswerable-safe-mode-now',
    'prior to hst, what exclusive proprietary period length were principal investigators granted for iue data?': '1f9b3657-1178-431b-8f87-061d8eb91dd0',
    'the hubble space telescope was deployed into orbit in 1990 aboard which space shuttle vehicle?': '12e92235-7eda-4786-949b-ef71613886af',
    'to help cover most of the extra hubble repair cost, which instrument being built for the 1997 servicing mission was scaled back?': '12d75afb-e06f-4619-a58f-931079890f20',
    "what data-quality priority did stsci's first director riccardo giacconi emphasize for data delivered to observers, involving removal of instrument effects?": '055956d2-9d29-4654-bf49-4629974298b1',
    'what did hubble observe last week?': 'unanswerable-last-week-observation',
    'what is the deadline for the current hubble observing cycle?': 'unanswerable-cycle-deadline',
    "what major optical flaw was discovered in the hubble space telescope's primary mirror that significantly degraded its early images?": 'b684a7c3-71b4-4724-9240-5105a4135e19',
    "what year did nasa goddard estimate as hubble's most probable uncontrolled reentry year if no measures were taken to control its reentry?": '2855e462-5e50-472b-9f99-22ee835f065f',
    "when is hubble expected to re-enter earth's atmosphere?": 'unanswerable-reentry-date',
    'when launched from the space shuttle columbia on 23 july 1999, into what type of orbit was the advanced x-ray astrophysics facility (later named chandra) placed?': '0eebfe23-e487-4e54-9866-67fe0a6456d3',
    'when nasa issued the 1984 announcement of opportunity for second‑generation hubble instruments, what particular hardware configuration did it highlight the telescope could support?': '06ea4b17-47e4-4a29-bb77-8de466b04441',
    "which company that had ground and completed both hubble mirrors became the focus of the allen committee's investigation?": '12ab8b90-cc8c-4f7f-8496-495ccea4aa7a',
    "which famous hubble image features towering columns of gas and dust that became emblematic of the telescope's public reputation after the first servicing mission?": 'e2c92ca0-68be-47b1-9d8f-462585f86af7',
    'which hst instrument identified a candidate galaxy at around redshift 10, reaching about 96 percent of the way back to the big bang?': '0f4ccaec-4199-4462-a9fc-573e1b2dbbf1',
    'which hst program scientist collaborated with neta bahcall to secure funding for general observers and persuaded nasa leadership to include that funding in the long-term hst budget?': '200b04e8-6eda-45c3-841e-a0ae71ac5bef',
    'which hubble components had their on-orbit servicing capability removed in 1980 as program costs mounted?': '0cd701ca-2e53-4e60-b4f4-980b7a835598',
    'which hubble images were released this month?': 'unanswerable-images-this-month',
    'which international agency joined nasa as a partner on the space telescope project in 1977?': '1123d131-7a67-455c-94de-3cd6d0ed8a95',
    'which large hubble survey, built from two months of acs and wfc3 imaging that resolved over 100 million stars in andromeda, was crowdsourced via zooniverse and engaged more than 10,000 volunteers in its first round?': '151c8757-b7a7-44b8-aaf6-dbed5d811db4',
    'which nasa goddard engineer, known as cepi, led the satellite servicing effort and championed modular, easily serviceable spacecraft?': '16b6f3d5-43c7-44bd-b084-49a79f9e4abb',
    "which red giant star's surface did the faint object camera produce the first direct image of?": '2e023c75-611e-496e-bbcd-2134d7721741',
    'which space shuttle carried the hubble space telescope into orbit in 1990?': 'e0d6de11-f7c8-4f03-b59a-0f655f468051',
    "which space shuttle mission designation corresponded to hubble's first servicing mission that installed corrective optics and restored the telescope's vision?": '46c01129-52ec-430a-a3df-7996a00258ab',
    'which wavelength bands accessible to hubble will be unavailable when hst ceases operations and jwst cannot replace?': '5e47fce7-8776-4dff-bb96-130ea256b9d9',
    'while being ground and polished, on what was the hst main mirror placed to simulate a microgravity environment?': '0b0950c7-5b56-4233-846f-9f03abbdd439',
    "who made the decision to cancel the hubble space telescope's servicing mission 4 in january 2004?": '16eb2775-3342-4a48-a71f-031b74a77764'
}
# COHORT_QUESTION_TO_CASE_END


def norm_question(text: str) -> str:
    """Casefold, unify apostrophes, collapse whitespace."""

    text = text.replace("\u2019", "'").replace("\u2018", "'").casefold()
    return " ".join(text.split())


def _human_content(message: Any) -> str | None:
    if not isinstance(message, dict):
        return None
    if message.get("type") != "human":
        return None
    content = message.get("content")
    if isinstance(content, str) and content.strip():
        return content.strip()
    return None


def _messages_from_outputs(outputs: dict[str, Any]) -> list[Any]:
    found: list[Any] = []
    msgs = outputs.get("messages")
    if isinstance(msgs, list):
        found.extend(msgs)
    update = outputs.get("update")
    if isinstance(update, dict):
        umsgs = update.get("messages")
        if isinstance(umessages := umsgs, list):
            found.extend(umessages)
    return found


def first_human_question(nodes: list[Any]) -> str | None:
    """First user message in session node order (LangGraph invoke / spans)."""

    for node in nodes:
        outputs = node.outputs if isinstance(node.outputs, dict) else {}
        for message in _messages_from_outputs(outputs):
            text = _human_content(message)
            if text:
                return text
        inputs = node.inputs if isinstance(getattr(node, "inputs", None), dict) else {}
        if isinstance(inputs, dict):
            for message in _messages_from_outputs(inputs):
                text = _human_content(message)
                if text:
                    return text
    return None


def _question_to_case(cohort_path: str | None) -> dict[str, str]:
    if cohort_path:
        path = Path(cohort_path)
        with path.open(encoding="utf-8") as handle:
            payload: dict[str, Any] = json.load(handle)
        return {
            norm_question(case["question"]): case["case_id"]
            for case in payload["cases"]
        }
    return COHORT_QUESTION_TO_CASE


def case_id_from_session(
    session: SessionView, *, cohort_path: str | None = None
) -> str | None:
    name = session.session.name or ""
    if name.startswith("cohort:"):
        return name.removeprefix("cohort:")
    for tag in session.session.tags:
        if tag.name.startswith("case-"):
            return tag.name.removeprefix("case-")

    question = first_human_question(session.nodes)
    if not question:
        return None
    return _question_to_case(cohort_path).get(norm_question(question))
# CASE_RESOLVE_END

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


def _content_text(content: Any) -> str:
    if isinstance(content, str):
        return content.strip()
    if isinstance(content, list):
        parts = [
            block if isinstance(block, str) else str(block.get("text", ""))
            for block in content
            if isinstance(block, str)
            or (isinstance(block, dict) and block.get("type") == "text")
        ]
        return "".join(parts).strip()
    return ""


def _final_answer(nodes: list[Any]) -> str:
    answer = ""
    for node in nodes:
        if node.node_type != "llm_call":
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
                text = _content_text(message.get("content"))
                if text:
                    answer = text
    return answer


def answer_abstains(answer: str) -> bool:
    return _ABSTENTION_RE.search(answer) is not None


def evaluate(session: SessionView, **params: Any) -> list[EvaluationResult]:
    cohort_path = params.get("cohort_path")
    case_id = case_id_from_session(session, cohort_path=cohort_path)
    if not case_id:
        return [
            EvaluationResult(
                name="abstention_skipped",
                value="no_case_id",
                explanation=(
                    "No cohort:<case_id> name, case-* tag, or matching human question."
                ),
            )
        ]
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