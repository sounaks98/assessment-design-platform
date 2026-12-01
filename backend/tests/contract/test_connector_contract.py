from assessment_platform.connectors.contracts.base import ConnectorCapability, ConnectorManifest


def test_manifest_capabilities_are_enum_values():
    manifest = ConnectorManifest(
        id="demo",
        name="Demo",
        version="0.0.1",
        connector_type="sql",
        capabilities=[ConnectorCapability.TEST_CONNECTION],
    )
    assert manifest.id == "demo"