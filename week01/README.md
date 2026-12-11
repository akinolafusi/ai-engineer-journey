# Week 01 — FastAPI Fundamentals

A small API demonstrating GET and POST routes, Pydantic request validation, and automated tests.

## Run locally

From the repository root:

```bash
cd week01
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn main:app --reload
```

Open http://127.0.0.1:8000/docs for interactive API documentation.

## Try the endpoints

```bash
curl http://127.0.0.1:8000/health
curl -X POST http://127.0.0.1:8000/echo -H 'Content-Type: application/json' -d '{"message":"hello"}'
```

Expected responses: `{"status":"ok"}` and `{"message":"hello"}`. Missing or invalid message values return HTTP 422 automatically.

## Tests

From week01, with the virtual environment active:

```bash
python -m pytest -v
```

Tests cover both endpoints and invalid input. pytest and httpx are included for testing.
