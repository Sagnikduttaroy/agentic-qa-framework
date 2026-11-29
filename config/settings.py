from pydantic import Field, SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore"
    )

    api_base_url: str = "https://jsonplaceholder.typicode.com"
    request_timeout: float = 10.0

    gemini_api_key: SecretStr | None = None
    gemini_model: str = "gemini-2.5-flash"
    gemini_api_version: str = "v1"
    gemini_temperature: float = Field(default=0.0, ge=0.0, le=2.0)
    gemini_timeout: float = Field(default=60.0, gt=0.0)
    gemini_retry_attempts: int = Field(default=4, ge=1, le=10)


settings = Settings()
