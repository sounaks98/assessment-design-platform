# Workflow

Review and approval state transitions for questions and papers.

## Layers
- `domain/` — entities, value objects, rules (no infrastructure imports)
- `application/` — use cases and orchestration
- `infrastructure/` — adapters (DB, messaging, external APIs)
- `api/` — module-specific API helpers if needed
