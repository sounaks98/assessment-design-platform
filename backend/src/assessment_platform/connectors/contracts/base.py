from abc import ABC, abstractmethod
from enum import StrEnum
from typing import Any

from pydantic import BaseModel, Field


class ConnectorCapability(StrEnum):
    DISCOVER_METADATA = "discover_metadata"
    LIST_OBJECTS = "list_objects"
    DESCRIBE_OBJECT = "describe_object"
    QUERY = "query"
    WRITE = "write"
    STREAM = "stream"
    TEST_CONNECTION = "test_connection"
    PAGINATION = "pagination"
    INCREMENTAL_SYNC = "incremental_sync"
    SCHEMA_MAPPING = "schema_mapping"


class ConnectorManifest(BaseModel):
    id: str
    name: str
    version: str
    connector_type: str
    capabilities: list[ConnectorCapability] = Field(default_factory=list)
    config_schema: dict[str, Any] = Field(default_factory=dict)


class ConnectorAdapter(ABC):
    manifest: ConnectorManifest

    @abstractmethod
    async def test_connection(self) -> dict[str, Any]:
        raise NotImplementedError

    @abstractmethod
    async def discover_metadata(self) -> dict[str, Any]:
        raise NotImplementedError