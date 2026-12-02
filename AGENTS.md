# Project: hubble-rag-evals

## Goal
A tutorial repo showing RAG builders how to evaluate a RAG agent and safely
test changes (retriever, prompt, model) by replaying recorded runs in Kitaru.
It will be linked from a ZenML blog post. Code is read by readers, so
clarity beats cleverness: small files, plain names, short comments explaining why.

## Stack
- Python, LangGraph for the agent
- Kitaru for recording sessions, evaluators, replay and experiments
- Kitaru docs: https://docs.zenml.io/kitaru (check here before guessing any Kitaru API)
- fastembed for retrieval: `TextEmbedding` (dense, naive), `SparseTextEmbedding`
  with `Qdrant/bm25` plus dense scores (hybrid), `TextCrossEncoder` rerankers
  (rerank). No vector database; with ~107 passages, score similarity in memory.
  See https://qdrant.github.io/fastembed/ before wiring sparse or rerank APIs.

## Scenario
A "mission operations knowledge assistant": an agent that answers questions
by searching NASA documentation about the Hubble Space Telescope.

## Data
- Hugging Face dataset: patrickfleith/HubbleSpaceTelescope-MCQ (split "train")
- Columns used: source_document (passage), question, correct_answer, uuid,
  metadata.language
- Ignore the incorrect_answer_* columns
- Eval cases: English questions only (metadata.language == "en")
- Search corpus: the unique source_document passages (~107), each with a
  stable ID derived from its text
- Each eval case keeps: question, expected answer, expected passage ID

## Repo structure
- data/        dataset loading, answer key, vague "real-style" question rewrites
- agent/       LangGraph agent + search tool
- evaluators/  custom Kitaru evaluators
- experiments/ one entry per experiment
- analysis/    error-analysis notes, charts
- README.md    how to run, in the same order as the blog

## Design rules
- Only data/ knows the dataset is Hubble; everything else uses generic
  passage / eval-case objects, so the dataset can be swapped later.
- The retriever is ONE setting with values: "naive" (vector), "hybrid"
  (keyword + vector), "rerank". Not separate agents.
- Each retriever value is registered in Kitaru as its own agent version
  (naive = v1, hybrid = v2, rerank = v3); params overrides can't change
  agent settings.
- The search tool returns passage IDs with results, so evaluators can
  compute Recall@k and MRR from the recorded session.
- Recall@k and MRR evaluators skip cases where expected_passage_id is None;
  unanswerable cases are scored only by the abstention evaluator.
- Tool arguments must be JSON-serializable (needed for Kitaru history replay).
- LangGraph tools should return proper ToolMessage results (Kitaru's
  LangGraph history replay requires it; empty results fail).
- The agent must support Kitaru's tool_policies runtime capability.
- Kitaru agent lives in the kitaru-demo workspace in Kitaru Cloud.
- Build the agent with `KitaruGraphRunner.from_agent_factory(create_agent, ...)`,
  never by wrapping a compiled StateGraph directly. Pass the model as a
  string (e.g. `"openai:gpt-5.4-mini"`), not a model object.
- The agent's final answer must cite the passage ID(s) it used.

## Evaluators (planned)
- Kitaru built-ins first (e.g. kitaru/tool-policy@1 with required_tools ["search"])
- Custom: answer contains expected answer; Recall@k / MRR via the answer key;
  "not found" handling for unanswerable questions
- An evaluator is evaluate(session: SessionView, **params) -> EvaluationResult;
  params are per run, so evaluators load the answer key and look up the question
- No LLM-as-judge evaluators for now

## Experiments (planned)
1. Retriever upgrade: naive → hybrid → rerank (search runs live / passthrough)
2. Model downgrade: cheaper model, search replayed from history
3. Polite vs. real questions: rerun with vague human-style rewrites
Prompt-fix experiment only if error analysis finds a real failure.

## Don'ts
- Don't add frameworks or services beyond what's listed without asking
- Don't build LLM judges, dashboards or UI
- Don't hardcode Hubble specifics outside data/