# Routing policy (placeholder)

1. Validate tenant policy and request constraints.
2. Resolve `model_profile` to eligible providers via registry + policy table (future).
3. Apply timeout, retry, and circuit breaker (`ai_gateway/resilience`).
4. Fallback only when policy allows — never cross data residency boundaries silently.
5. Emit telemetry and audit metadata (`ai_gateway/telemetry`).

Configure defaults with `AI_DEFAULT_PROFILE` in `.env`.