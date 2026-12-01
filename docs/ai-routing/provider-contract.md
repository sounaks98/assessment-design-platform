# Provider contract

Implement `AIProviderAdapter` with:

- `provider_id`
- `invoke(AIInvocationRequest) -> AIInvocationResponse`
- `health() -> dict`

Requests include `task`, `model_profile`, messages, optional `output_schema`, streaming flag, and `constraints` (residency, budget, allowed providers).

Responses normalize content, provider, model id, and token usage metadata for audit and cost tracking.