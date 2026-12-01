from assessment_platform.connectors.registry import connector_registry


class ConnectorManager:
    """Orchestrates connector lifecycle, health, and scoped execution (placeholder)."""

    async def health_check_all(self) -> list[dict]:
        results = []
        for manifest in connector_registry.list_manifests():
            adapter = connector_registry.get(manifest.id)
            if adapter:
                results.append(await adapter.test_connection())
        return results