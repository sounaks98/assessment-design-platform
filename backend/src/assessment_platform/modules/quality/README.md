# Quality

Conformance checks: marks, duration, duplicates, missing assets, answer key completeness.

## Layers
- `domain/` — entities, value objects, rules (no infrastructure imports)
- `application/` — use cases and orchestration
- `infrastructure/` — adapters (DB, messaging, external APIs)
- `api/` — module-specific API helpers if needed
