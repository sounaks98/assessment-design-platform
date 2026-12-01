# Data architecture

**Operational store:** PostgreSQL via SQLAlchemy 2.x and Alembic migrations (`backend/migrations/` — to be initialized).

**Semantic layer:** RDF graphs and SHACL shapes in `/ontology`, loaded and validated by backend ontology services. Do not merge ontology TTL/OWL files into SQL migrations.

**Object storage:** abstract `ObjectStorePort` with future S3, Azure Blob, GCS, and S3-compatible adapters.

**Vector search:** optional pgvector or dedicated vector connectors.

**Connectors:** external systems accessed only through the connector framework with scoped credentials and audit trails.