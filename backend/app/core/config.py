from functools import lru_cache

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", case_sensitive=False, extra="ignore")

    app_env: str = "development"
    database_url: str = "sqlite:///./app.db"
    cors_origins: list[str] = Field(default_factory=lambda: ["http://localhost:3000"])
    openai_api_key: str | None = None
    gemini_api_key: str | None = None
    groq_api_key: str | None = None
    llm_provider: str = "openai"
    ocr_language: str = "en"
    max_upload_size_mb: int = 10
    storage_root: str = "storage"
    rate_limit_per_minute: int = 60
    secret_key: str = "change-me"


@lru_cache
def get_settings() -> Settings:
    return Settings()

