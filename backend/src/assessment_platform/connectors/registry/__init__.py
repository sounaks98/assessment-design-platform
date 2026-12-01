from assessment_platform.connectors.contracts.base import ConnectorAdapter, ConnectorManifest


class ConnectorRegistry:
    def __init__(self) -> None:
        self._connectors: dict[str, ConnectorAdapter] = {}

    def register(self, adapter: ConnectorAdapter) -> None:
        self._connectors[adapter.manifest.id] = adapter

    def get(self, connector_id: str) -> ConnectorAdapter | None:
        return self._connectors.get(connector_id)

    def list_manifests(self) -> list[ConnectorManifest]:
        return [a.manifest for a in self._connectors.values()]


connector_registry = ConnectorRegistry()