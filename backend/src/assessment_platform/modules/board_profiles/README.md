# Board Profiles

Board configurations, exam patterns, sections, marking/style profiles, versioning.

## Layers
- `domain/` — entities, value objects, rules (no infrastructure imports)
- `application/` — use cases and orchestration
- `infrastructure/` — adapters (DB, messaging, external APIs)
- `api/` — module-specific API helpers if needed
