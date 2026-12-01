# Authentication architecture (planned)

- OAuth2/OIDC for users; API bearer tokens at the edge.
- Role-based access control with tenant-scoped policies.
- Secrets via secret manager references (`SECRET_MANAGER_BACKEND`).
- Audit trail for approvals and AI invocations.

Provider selection is configuration-driven; avoid hardcoded IdP SDKs in domain modules.