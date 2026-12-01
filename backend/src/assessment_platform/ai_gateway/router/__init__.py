from assessment_platform.ai_gateway.contracts.provider import (
    AIInvocationRequest,
    AIInvocationResponse,
)
from assessment_platform.ai_gateway.registry import provider_registry
from assessment_platform.core.config import get_settings


class ModelRouter:
    """Resolves logical profiles to provider adapters via policy (placeholder)."""

    async def route(self, request: AIInvocationRequest) -> AIInvocationResponse:
        profile = request.model_profile.value
        default_profile = get_settings().ai_default_profile
        _ = profile or default_profile  # policy hook

        providers = request.allowed_providers or provider_registry.list_providers()
        if not providers:
            return AIInvocationResponse(
                content={"message": "No AI providers registered (scaffold placeholder)."},
                provider="none",
                model="none",
            )

        adapter = provider_registry.get(providers[0])
        if adapter is None:
            return AIInvocationResponse(
                content={"message": f"Provider {providers[0]} not available."},
                provider=providers[0],
                model="unconfigured",
            )

        return await adapter.invoke(request)


model_router = ModelRouter()