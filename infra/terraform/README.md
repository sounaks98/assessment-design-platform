# Terraform (exclusive IaC)

All cloud infrastructure is provisioned through Terraform. Do not create resources with console clicks, ARM, CloudFormation, or imperative CLI provisioning.

## Layout

- `modules/` — reusable building blocks (network, postgres, object storage, …)
- `providers/aws|azure|gcp/` — provider-specific wiring
- `environments/dev|staging|prod/` — environment roots with separate state

## Local validation

```bash
terraform fmt -recursive infra/terraform
cd infra/terraform/environments/dev && terraform init && terraform validate
```

No `terraform apply` from CI without an approved deployment workflow.