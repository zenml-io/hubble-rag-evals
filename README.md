# hubble-rag-evals

Tutorial for evaluating a RAG agent and replaying retriever, prompt, and model changes in Kitaru. The agent answers questions from NASA Hubble documentation. No logic yet.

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
