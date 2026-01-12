from pydantic_settings import BaseSettings
from typing import Optional


class Settings(BaseSettings):
    """Application settings loaded from environment variables."""

    # API Keys
    openai_api_key: Optional[str] = None
    anthropic_api_key: Optional[str] = None
    cohere_api_key: Optional[str] = None
    replicate_api_token: Optional[str] = None
    gemini_api_key: Optional[str] = None
    azure_api_key: Optional[str] = None
    azure_api_base: Optional[str] = None
    azure_api_version: Optional[str] = None

    # App configuration
    host: str = "0.0.0.0"
    port: int = 8000
    debug: bool = True
    default_model: str = "gemini/gemini-2.5-flash"

    class Config:
        env_file = ".env"
        case_sensitive = False


settings = Settings()
