# Backend architecture

Layers inside the modular monolith:

1. **`api/`** — HTTP routers, request/response schemas, middleware.
2. **`application/`** — use cases orchestrating domain services.
3. **`domain/`** — entities, value objects, domain rules, port interfaces.
4. **`modules/`** — feature modules (curriculum, question bank, …) with internal hexagonal slices.
5. **`infrastructure adapters`** — `ai_gateway/`, `connectors/`, `storage/`, `jobs/`, `document_rendering/`.

Dependencies point inward: API → application → domain. Adapters implement domain/application ports.

Configuration via `core/config.py` (Pydantic Settings). Observability placeholders under `observability/`.