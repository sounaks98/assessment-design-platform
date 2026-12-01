# Adding a connector

1. **Manifest** — id, type, capabilities, version.
2. **Capability declaration** — which operations are supported.
3. **Configuration schema** — JSON Schema / Pydantic model for admin UI.
4. **Authentication** — secret reference fields and rotation notes.
5. **Adapter implementation** — under `connectors/<category>/`.
6. **Contract tests** — `backend/tests/contract/`.
7. **Documentation** — operator guide and security notes.
8. **Registry integration** — register in `ConnectorRegistry` at startup.

Place SQL relational adapters on SQLAlchemy where appropriate; use native SDKs for warehouses and vector stores when needed.