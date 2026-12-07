from functools import lru_cache

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")

    app_name: str = "chat-api"
    app_env: str = "lab"
    log_level: str = "INFO"

    ollama_base_url: str = "http://ollama.ai-security-lab.svc.cluster.local:11434"
    default_model: str = "granite3.3:2b"
    request_timeout_seconds: float = 120.0
    max_request_bytes: int = 32_768
    max_history_messages: int = 20
    max_output_tokens: int = 512
    default_temperature: float = 0.2

    # Security lab (Module 5). Secret is synthetic lab data only.
    security_lab_enabled: bool = True
    lab_secret_value: str = Field(default="BANK-LAB-2026")
    log_prompts: bool = False

    otel_exporter_otlp_endpoint: str | None = None
    metrics_enabled: bool = True


@lru_cache
def get_settings() -> Settings:
    return Settings()
