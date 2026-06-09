"""Application configuration — aligned with Plan/Phoenix_AI_Motor_Underwriting_Approach.md."""

from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")

    app_name: str = "Phoenix Motor Underwriting API"
    app_version: str = "1.0.0"
    debug: bool = True

    database_url: str = "sqlite+aiosqlite:///./phoenix_underwriting.db"

    risk_threshold_stp: int = 30
    risk_threshold_investigation: int = 70

    model_version: str = "risk-motor-v1.0.0"
    pricing_model_version: str = "pricing-motor-v1.0.0"

    friss_api_url: str = ""
    friss_api_key: str = ""
    pas_api_url: str = ""
    pas_api_key: str = ""

    api_key: str = "phoenix-dev-key-change-me"


@lru_cache
def get_settings() -> Settings:
    return Settings()
