# Cloud portability

Abstractions to keep environments portable:

- Object storage port (not S3-only)
- AI Gateway adapters per cloud
- Connector plugins per data platform
- Terraform modules with provider-specific implementations

Avoid embedding vendor-specific resource names in application configuration; use injected endpoints and secret references.