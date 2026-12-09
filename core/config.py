from typing import List

from pydantic_settings import BaseSettings, SettingsConfigDict
from pydantic import PostgresDsn, computed_field

class Settings(BaseSettings):
    # App
    APP_NAME: str = "payment-webhook-gateway"
    VERSION: str = "1.0.0"
    SERVICE_NAME: str = "payment-webhook-gateway"

    # CORS
    ALLOWED_ORIGINS: List[str] = [
        "http://localhost:3000",
        "http://localhost:4000",
    ]

    # Database
    DATABASE_URL_SYNC: PostgresDsn

    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8")

    @computed_field
    @property
    def DATABASE_URL(self) -> str:
        """Return the database URL with the asyncpg driver."""
        url = str(self.DATABASE_URL_SYNC)
        if url.startswith("postgresql://"):
            url = url.replace("postgresql://", "postgresql+asyncpg://")
        if "?sslmode=require&channel_binding=require" in url:
            url = url.replace("?sslmode=require&channel_binding=require", "")
        elif "sslmode=require" in url:
            url = url.split("?")[0]
        return url


settings = Settings()  # type: ignore
