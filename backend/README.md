# Assessment Design Platform — Backend

Modular monolith FastAPI application. Domain logic lives under `assessment_platform/modules`; infrastructure adapters under `ai_gateway`, `connectors`, and `storage`.

## Local run

```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -e ".[dev]"
uvicorn assessment_platform.main:app --reload --app-dir src
```

API docs: http://localhost:8000/docs

## Tests

```bash
pytest
```