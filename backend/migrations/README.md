# Database migrations (Alembic)

Initialize when operational schema is defined:

```bash
cd backend
alembic init migrations
```

Migrations version the relational operational model. OWL/SHACL ontology assets remain in `/ontology` and are not mixed with Alembic revisions.