# hubble-rag-evals

Tutorial repo for evaluating a RAG agent and safely testing retriever, prompt,
and model changes by replaying recorded runs in Kitaru. The scenario is a
mission-operations knowledge assistant that answers questions from NASA
documentation about the Hubble Space Telescope. Code is meant to be read in a
blog post, so clarity beats cleverness.

## Layout

- `data/` — dataset loading, the answer key, and question rewrites
- `agent/` — LangGraph agent and search tool
- `evaluators/` — custom Kitaru evaluators
- `experiments/` — one entry per experiment
- `analysis/` — error-analysis notes and charts

## Setup

Requires Python 3.11+.

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e .
```

Copy `.env.example` to `.env` and add your key.

## Kitaru evaluators and replay

Start a Kitaru worker before running evaluators or experiment replays (`kitaru
worker start`).

Run the worker with low concurrency (e.g. `kitaru worker start --concurrency 2`;
check `kitaru worker start --help` for the exact flag). Each replay loads the
embedding models, so high concurrency can exhaust memory on a laptop.

## Run

Load the corpus and English eval cases:

```bash
python -m data
```

Run the naive dense-search check (Recall@5, MRR, miss diagnostics):

```bash
python -m agent.check_naive
```

Smoke-test the LangGraph agent on five eval questions (needs `OPENAI_API_KEY` in `.env`):

```bash
python -m agent.run_local
```

## Current status

- Dataset loaded: **107** passages, **382** English questions
- Naive search baseline: Recall@5 **0.649**, MRR **0.490**
- LangGraph agent, evaluation cohort, and Kitaru recording (`python -m agent.record`)
- Next up: record the full cohort, add evaluators

## Before publishing

- Remove `KITARU_ACTIVE_SKILL=kitaru-investigation` from normal commands in docs
  and scripts (use it only when explicitly attributing activity to the skill).
- Point readers at `kitaru login` and optional `KITARU_SERVER_URL` in `.env` instead
  of a hardcoded Kitaru server URL in this repository.
