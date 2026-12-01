# Ontology (RDF / OWL / SHACL)

Semantic layer stored separately from the operational PostgreSQL schema.

## Principles

- **Curriculum tree** (what is taught) and **examination pattern tree** (how content is assessed) remain independent hierarchies.
- OWL assets live under `owl/`; SHACL shapes under `shacl/`; application mappings under `mappings/`.
- Protégé-compatible formats; validate with RDFLib and SHACL before production use.

## Placeholders

- Graph loading (`backend/.../ontology/loader`)
- SHACL validation (`ontology/validation` via backend services)
- Versioning and serialization — to be implemented incrementally.