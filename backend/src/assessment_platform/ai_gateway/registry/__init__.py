from assessment_platform.ai_gateway.contracts.provider import AIProviderAdapter


class ProviderRegistry:
    def __init__(self) -> None:
        self._adapters: dict[str, AIProviderAdapter] = {}

    def register(self, adapter: AIProviderAdapter) -> None:
        self._adapters[adapter.provider_id] = adapter

    def get(self, provider_id: str) -> AIProviderAdapter | None:
        return self._adapters.get(provider_id)

    def list_providers(self) -> list[str]:
        return list(self._adapters.keys())


provider_registry = ProviderRegistry()