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
    "12e92235-7eda-4786-949b-ef71613886af": '0748430b20d4c32c',
    "41260b23-74aa-48b2-900d-0018cffd6b81": 'b1878e5581376e1b',
    "53f0360a-1e92-4a20-991c-63de9f69cbe5": '0441b8d81d139a34',
    "e0d6de11-f7c8-4f03-b59a-0f655f468051": '0748430b20d4c32c',
    "46c01129-52ec-430a-a3df-7996a00258ab": 'fcb52c0b9ce7e1aa',
    "b684a7c3-71b4-4724-9240-5105a4135e19": 'c1f6fbd5e4cb928c',
    "e2c92ca0-68be-47b1-9d8f-462585f86af7": '3dacf196fb39adfc',
    "unanswerable-reentry-date": '41311314c93f39ae',
    "unanswerable-last-week-observation": None,
    "unanswerable-safe-mode-now": None,
    "unanswerable-images-this-month": None,
    "unanswerable-cycle-deadline": None
}
# COHORT_LOOKUP_END

# COHORT_ACCEPTED_START
COHORT_ACCEPTED: dict[str, list[str]] = {
    "41260b23-74aa-48b2-900d-0018cffd6b81": ['9a8af5e43835a0b7']
}
# COHORT_ACCEPTED_END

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


def _accepted_passage_ids(
    case_id: str, cohort_path: str | None
) -> list[str]:
    if cohort_path:
        path = Path(cohort_path)
        with path.open(encoding="utf-8") as handle:
            payload: dict[str, Any] = json.load(handle)
        for case in payload["cases"]:
            if case["case_id"] == case_id:
                extra = case.get("accepted_passage_ids") or []
                return [str(item) for item in extra]
        return []
    return list(COHORT_ACCEPTED.get(case_id, []))


def _target_passage_ids(
    expected: str, case_id: str, cohort_path: str | None
) -> list[str]:
    targets = [expected]
    targets.extend(_accepted_passage_ids(case_id, cohort_path))
    return targets


def _passage_ids_from_search_output(content: str) -> list[str]:
    try:
        payload = json.loads(content)
    except json.JSONDecodeError:
        return []
    ids: list[str] = []
    for item in payload.get("passages") or []:
        if isinstance(item, dict) and "id" in item:
            ids.append(str(item["id"]))
    return ids


def _search_passage_id_lists(
    nodes: list[Any], *, tool_name: str = SEARCH_TOOL
) -> list[list[str]]:
    """One ranked id list per search tool call (not concatenated across calls)."""

    calls: list[list[str]] = []
    for node in nodes:
        if node.node_type != "tool_call" or node.tool_name != tool_name:
            continue
        outputs = node.outputs if isinstance(node.outputs, dict) else {}
        content = outputs.get("content")
        if content is None and isinstance(outputs.get("payload"), dict):
            content = outputs["payload"].get("content")
        if not isinstance(content, str):
            continue
        ids = _passage_ids_from_search_output(content)
        if ids:
            calls.append(ids)
    return calls


def _metrics(
    search_calls: list[list[str]], targets: list[str], *, k: int
) -> tuple[bool, float, int | None, str | None, int | None]:
    """Recall if any target appears in top-k of any call; MRR from best rank across calls."""

    target_norm = {item.lower() for item in targets}
    if not search_calls:
        return False, 0.0, None, None, None

    recall = False
    best_rank: int | None = None
    best_id: str | None = None
    best_call: int | None = None

    for call_index, returned in enumerate(search_calls, start=1):
        for rank, passage_id in enumerate(returned, start=1):
            if passage_id.lower() not in target_norm:
                continue
            if rank <= k:
                recall = True
            if best_rank is None or rank < best_rank:
                best_rank = rank
                best_id = passage_id
                best_call = call_index

    mrr = 0.0 if best_rank is None else 1.0 / best_rank
    return recall, mrr, best_rank, best_id, best_call


def evaluate(session: SessionView, **params: Any) -> list[EvaluationResult]:
    case_id = case_id_from_session(session, cohort_path=params.get("cohort_path"))
    if not case_id:
        return [
            EvaluationResult(
                name="retrieval_skipped",
                value="no_case_id",
                explanation=(
                    "No cohort:<case_id> name, case-* tag, or matching human question."
                ),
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
    search_calls = _search_passage_id_lists(session.nodes)
    cohort_path = params.get("cohort_path")
    targets = _target_passage_ids(expected, case_id, cohort_path)
    recall, mrr, rank, matched_id, call_index = _metrics(search_calls, targets, k=k)

    target_text = ", ".join(targets)
    match_text = matched_id or "none"
    n_calls = len(search_calls)
    if rank is None:
        locate = f"not in results across {n_calls} search call(s)"
    elif n_calls == 1:
        locate = f"found {match_text} at rank {rank} in search 1 of 1"
    else:
        locate = f"found {match_text} at rank {rank} in search {call_index} of {n_calls}"

    return [
        EvaluationResult(
            name="recall_at_5",
            score=recall,
            passed=recall,
            explanation=(
                f"targets [{target_text}]: {locate}; k={k}"
            ),
        ),
        EvaluationResult(
            name="mrr",
            score=mrr,
            passed=mrr >= (1.0 / k),
            explanation=(
                f"targets [{target_text}]: {locate}; best MRR {mrr:.6f}"
            ),
        ),
    ]