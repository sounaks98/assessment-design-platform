from abc import ABC, abstractmethod
from enum import StrEnum
from typing import Any

from pydantic import BaseModel, Field


class ModelCapability(StrEnum):
    TEXT = "text"
    REASONING = "reasoning"
    STRUCTURED_OUTPUT = "structured_output"
    EMBEDDING = "embedding"
    VISION = "vision"
    TRANSLATION = "translation"
    MATH_VERIFICATION = "math_verification"


class ModelProfile(StrEnum):
    FAST_TEXT = "fast-text"
    REASONING = "reasoning"
    STRUCTURED_OUTPUT = "structured-output"
    EMBEDDING = "embedding"
    VISION = "vision"
    TRANSLATION = "translation"
    MATH_VERIFY = "math-verify"


class AIInvocationRequest(BaseModel):
    task: str
    model_profile: ModelProfile = ModelProfile.FAST_TEXT
    messages: list[dict[str, Any]] = Field(default_factory=list)
    output_schema: dict[str, Any] | None = None
    stream: bool = False
    constraints: dict[str, Any] = Field(default_factory=dict)
    allowed_providers: list[str] | None = None


class AIInvocationResponse(BaseModel):
    content: str | dict[str, Any]
    provider: str
    model: str
    usage: dict[str, int] = Field(default_factory=dict)


class AIProviderAdapter(ABC):
    provider_id: str

    @abstractmethod
    async def invoke(self, request: AIInvocationRequest) -> AIInvocationResponse:
        """Invoke the provider. Adapters must not be called from domain entities."""
        raise NotImplementedError

    @abstractmethod
    async def health(self) -> dict[str, Any]:
        raise NotImplementedError