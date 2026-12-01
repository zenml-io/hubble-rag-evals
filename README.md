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
- Miss diagnostics added
- Next up: answer-position check, LangGraph agent, Kitaru recording
