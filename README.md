# Assessment Design Platform

Cloud-native, ontology-aware platform for curriculum management, assessment blueprints, paper generation, quality workflow, and AI-assisted authoring.

**Initial domain focus:** CBSE Mathematics Grades 6–10. **Architecture:** board-agnostic, configuration-driven, and extensible.

## Architecture overview

- **Modular monolith** (FastAPI) with clear module boundaries for future extraction.
- **Hexagonal / ports & adapters** — domain logic does not import cloud or AI SDKs.
- **API-first** — Next.js web and future React Native clients share versioned REST APIs.
- **Terraform-only** infrastructure under `infra/terraform/`.
- **Independent trees** — curriculum hierarchy ≠ examination pattern hierarchy.
- **Provider-neutral AI Gateway** and **generic connector framework**.

See `docs/architecture/` and `docs/adr/`.

## Technology stack

| Layer | Choices |
|--------|---------|
| Web | Next.js (App Router), React, TypeScript, Tailwind, shadcn-style UI primitives, TanStack Query, Zustand, RHF, Zod |
| API | Python 3.12+, FastAPI, Pydantic v2, SQLAlchemy 2, Alembic, Celery, Redis |
| Data | PostgreSQL (+ optional pgvector), object storage abstraction |
| Semantics | RDF, OWL 2, SHACL (`/ontology`) |
| IaC | Terraform, Docker, Docker Compose |

## Repository structure

```
apps/web          Next.js application shell
apps/mobile       Future Expo/React Native placeholder
packages/*        Shared TS packages (client, schemas, tokens)
backend/          FastAPI modular monolith
ontology/         OWL / SHACL assets (not Alembic)
infra/terraform/  Reusable modules and environments
deploy/           Compose helpers and deployment notes
docs/             Architecture, ADRs, runbooks
```

## Local setup

### Prerequisites

- Node.js 22+
- Python 3.12+
- Docker (optional, for Postgres/Redis stack)

### Backend

```bash
cd backend
python -m venv .venv
.venv\Scripts\activate
pip install -e ".[dev]"
uvicorn assessment_platform.main:app --reload --app-dir src
```

- Health: http://localhost:8000/health
- API docs: http://localhost:8000/docs
- API prefix: `/api/v1/*` (placeholder responses)

### Frontend

```bash
cd apps/web
npm install
npm run dev
```

Open http://localhost:3000

### Docker Compose

```bash
cp .env.example .env
docker compose up -d postgres redis
# Then run API and web locally, or extend compose when images are fully wired.
```

## Development commands

See root `Makefile` and package-specific README files.

## Testing

```bash
cd backend && pytest
cd apps/web && npm run lint && npm run build
```

## Terraform

Formatting and validation only in scaffold phase:

```bash
terraform fmt -recursive infra/terraform
cd infra/terraform/environments/dev && terraform init && terraform validate
```

## Roadmap (next phase)

1. OIDC authentication and tenant RBAC.
2. Curriculum and board profile CRUD with configuration storage.
3. Question bank schema, review workflow, and ontology mapping.
4. Blueprint editor and OR-Tools integration spike.
5. Alembic baseline migration and connector contract tests.
6. OpenAPI → TypeScript client in `packages/api-client`.