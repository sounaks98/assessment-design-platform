# Answer Keys

Answer and marking scheme generation with board-specific rendering.

## Layers
- `domain/` — entities, value objects, rules (no infrastructure imports)
- `application/` — use cases and orchestration
- `infrastructure/` — adapters (DB, messaging, external APIs)
- `api/` — module-specific API helpers if needed
