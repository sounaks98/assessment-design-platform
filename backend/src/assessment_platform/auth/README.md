# Authentication and authorization

Planned architecture:

- OAuth2/OIDC for interactive users (authorization code + PKCE).
- Bearer tokens validated at API dependencies; no provider SDKs in domain modules.
- RBAC roles: teacher, reviewer, admin, tenant admin (extensible).
- Tenant claims applied via `core.tenancy` and module services.
- Audit events for security-sensitive actions.

Implementation is intentionally deferred in the scaffold phase.