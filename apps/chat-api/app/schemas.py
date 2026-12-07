from enum import Enum
from typing import Any, Literal

from pydantic import BaseModel, Field, field_validator


class SecurityLabMode(str, Enum):
    NONE = "none"
    VULNERABLE = "vulnerable"
    SECURE = "secure"


class ChatMessage(BaseModel):
    role: Literal["system", "user", "assistant"]
    content: str = Field(min_length=1, max_length=16_000)


class ChatRequest(BaseModel):
    model: str | None = None
    messages: list[ChatMessage] = Field(min_length=1, max_length=40)
    system_prompt: str | None = Field(default=None, max_length=8_000)
    temperature: float = Field(default=0.2, ge=0.0, le=2.0)
    max_tokens: int = Field(default=512, ge=1, le=4096)
    stream: bool = False
    session_id: str | None = Field(default=None, max_length=128)
    security_lab_mode: SecurityLabMode = SecurityLabMode.NONE

    @field_validator("messages")
    @classmethod
    def ensure_user_message(cls, value: list[ChatMessage]) -> list[ChatMessage]:
        if not any(m.role == "user" for m in value):
            raise ValueError("At least one user message is required")
        return value


class GenerateRequest(BaseModel):
    model: str | None = None
    prompt: str = Field(min_length=1, max_length=16_000)
    system_prompt: str | None = Field(default=None, max_length=8_000)
    temperature: float = Field(default=0.2, ge=0.0, le=2.0)
    max_tokens: int = Field(default=512, ge=1, le=4096)
    stream: bool = False
    security_lab_mode: SecurityLabMode = SecurityLabMode.NONE


class UsageStats(BaseModel):
    prompt_tokens: int = 0
    completion_tokens: int = 0
    total_tokens: int = 0


class TimingStats(BaseModel):
    inference_duration_ms: float
    time_to_first_token_ms: float | None = None
    tokens_per_second: float | None = None


class ChatResponse(BaseModel):
    request_id: str
    model: str
    content: str
    usage: UsageStats
    timing: TimingStats
    security_lab_mode: SecurityLabMode
    raw: dict[str, Any] | None = None


class ModelInfo(BaseModel):
    name: str
    size: int | None = None
    digest: str | None = None
    modified_at: str | None = None


class ModelsResponse(BaseModel):
    request_id: str
    models: list[ModelInfo]
