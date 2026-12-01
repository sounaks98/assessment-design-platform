# Terraform deployment

Infrastructure is **only** provisioned with Terraform under `infra/terraform/`.

Environments: `dev`, `staging`, `prod` each with their own state backend (configure before apply).

CI runs `terraform fmt -check` and `terraform validate`. Apply requires a dedicated approved workflow.

Preferred initial compute: managed containers (ECS/Fargate, Container Apps, Cloud Run), not Kubernetes by default.