from typing import Any

from assessment_platform.ai_gateway.contracts.provider import (
    AIInvocationRequest,
    AIInvocationResponse,
    AIProviderAdapter,
)


class OpenaicompatibleAdapter(AIProviderAdapter):
    provider_id = "openai_compatible"

    async def invoke(self, request: AIInvocationRequest) -> AIInvocationResponse:
        return AIInvocationResponse(
            content="Placeholder — no provider API calls in scaffold.",
            provider=self.provider_id,
            model="unconfigured",
        )

    async def health(self) -> dict[str, Any]:
        return {"provider": self.provider_id, "status": "not_configured"}
