# Bites AI

Bites AI is a lightweight pipeline and demo app for fetching, scraping, extracting and summarizing web articles into short, shareable "bites". The repository contains a Python backend that performs RSS fetching, scraping and LLM-powered summarization, plus a small Vite + React frontend for browsing summaries.

This README provides everything you need to run the backend and frontend locally.

## Repository layout

- `bites_ai/` — Python package containing the core pipeline and utilities:
  - `fetcher/` — RSS fetcher and tests
  - `scraper/` — article scraping utilities
  - `summarizer/` — summarization orchestration
  - `utils/` — helpers: Firestore, LLM client wrapper, logging, metrics, monitoring, text extraction, RSS parsing
  - `cli.py` — command-line entrypoints
- `frontend/` — Vite + React TypeScript frontend for viewing summaries
- `scripts/` — utility runner(s) (e.g. `scripts/main.py`)
- `test/` — top-level tests (e.g. `test_llm.py`)
- `requirements.txt`, `setup.py` — Python packaging and dependencies
- `mkdocs.yml`, `docs/`, `site/` — documentation/site build assets

## Quick start (recommended)

Prerequisites

- Python 3.8+ (3.10+ recommended)
- Node 16+ / npm or pnpm for frontend
- Optional: Firebase service account or other datastore credentials if you plan to persist summaries

Create and activate a virtual environment, then install Python dependencies:

```bash
python -m venv .venv
source .venv/bin/activate
pip install --upgrade pip
pip install -r requirements.txt
```

Run the example orchestrator (adjust to your configuration):

```bash
python scripts/main.py
```

You can also run module entry points or CLI helpers:

```bash
python -m bites_ai.fetcher.fetch_rss
python -m bites_ai.cli --help
```

## Frontend (development)

The frontend is in `frontend/` and uses Vite + React + TypeScript.

Install and run the dev server:

```bash
cd frontend
npm install
npm run dev
```

Build for production:

```bash
npm run build
```

The frontend includes `src/firebase.ts` and `src/firebaseConfig.ts` — configure Firebase or any backend endpoints before running.

## Configuration & secrets

- The backend includes utilities for Firestore and an LLM provider. Keep credentials and API keys out of the repository.
- Use environment variables or local files (not committed) for secrets. Example variables:

```bash
export FIREBASE_PROJECT_ID=your-project-id
export FIREBASE_CREDENTIALS=/path/to/serviceAccount.json
export LLM_API_KEY=sk-...
```

Search `bites_ai/utils` for client wrappers (`firestore_client.py`, `llm_client.py`) to see where credentials are expected.

## Testing

Run the Python tests with pytest from the project root:

```bash
pytest -q
```

There are tests under `test/` and `bites_ai/fetcher/tests.py`.

## Development notes

- `bites_ai/utils/llm_client.py` — wrapper for LLM calls. Inspect it to adapt to your preferred provider.
- `bites_ai/summarizer/summarize_articles.py` — orchestrates summarization of raw article text.
- `bites_ai/utils/text_extractor.py` and `scraper/scrape_articles.py` — contain extraction logic for article body and metadata.
- `bites_ai/utils/monitoring.py` and `metrics.py` — expose counters/metrics for the pipeline.

When adding features, add unit tests and update docs in `docs/` and `mkdocs.yml` as appropriate.
