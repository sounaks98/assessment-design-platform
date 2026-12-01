# Local development

1. Copy `.env.example` → `.env`.
2. `docker compose up -d postgres redis` for dependencies.
3. Run API: `make dev-backend` or backend README instructions.
4. Run web: `cd apps/web && npm run dev`.
5. Optional worker: `celery -A assessment_platform.jobs.celery_app:celery_app worker`.

Celery tasks and DB migrations are scaffold-only until schema lands.