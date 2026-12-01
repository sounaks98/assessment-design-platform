# Connector contract

Connectors implement `ConnectorAdapter` with a `ConnectorManifest` declaring:

- `id`, `name`, `version`, `connector_type`
- `capabilities` (discover metadata, query, test connection, …)
- `config_schema` for UI and validation

Required methods: `test_connection`, `discover_metadata` (expand per capability).

Secrets are **references** to a secret manager, never plain text in configuration.