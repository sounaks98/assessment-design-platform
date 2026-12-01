from abc import ABC, abstractmethod


class ObjectStorePort(ABC):
    @abstractmethod
    async def put(self, key: str, data: bytes, content_type: str | None = None) -> str:
        raise NotImplementedError

    @abstractmethod
    async def get(self, key: str) -> bytes:
        raise NotImplementedError


# Placeholder implementations: S3, Azure Blob, GCS, S3-compatible — see infrastructure adapters.