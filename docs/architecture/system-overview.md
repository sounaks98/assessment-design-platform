# System overview

Teachers and administrators interact through the **Next.js web app**. All features call the **FastAPI API** (`/api/v1`). Heavy work is deferred to **Celery workers** (Redis broker).

Core bounded contexts live in `backend/src/assessment_platform/modules/*` with shared cross-cutting concerns:

- **Auth / RBAC / tenancy**
- **AI Gateway** (logical model profiles → provider adapters)
- **Connector framework** (capability-based integrations)
- **Ontology services** (RDF/OWL/SHACL alongside relational data)
- **Document rendering** (PDF/DOCX/HTML placeholders)

Deployment targets AWS, Azure, GCP, or on-premises via **Terraform-managed** modules and portable containers.