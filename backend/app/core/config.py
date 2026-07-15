from functools import lru_cache
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", case_sensitive=True)

    PROJECT_NAME: str = "Flexor"
    VERSION: str = "1.0.0"
    API_V1_PREFIX: str = "/api/v1"

    DATABASE_URL: str = "postgresql+asyncpg://flexor:flexor@localhost:5432/flexor"
    DATABASE_URL_SYNC: str = "postgresql://flexor:flexor@localhost:5432/flexor"
    REDIS_URL: str = "redis://localhost:6379/0"

    JWT_SECRET_KEY: str = "flexor-super-secret-key-change-in-production"
    JWT_ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 15
    REFRESH_TOKEN_EXPIRE_DAYS: int = 7

    GOOGLE_CLIENT_ID: str = ""
    GOOGLE_CLIENT_SECRET: str = ""
    GITHUB_CLIENT_ID: str = ""
    GITHUB_CLIENT_SECRET: str = ""
    MICROSOFT_CLIENT_ID: str = ""
    MICROSOFT_CLIENT_SECRET: str = ""

    CORS_ORIGINS: list[str] = ["*"]

    # NVIDIA NIM API (OpenAI-compatible)
    NVIDIA_API_KEY: str = ""
    NVIDIA_API_BASE_URL: str = "https://integrate.api.nvidia.com/v1"
    NVIDIA_MODEL: str = "z-ai/glm-5.2"

    # LLM Provider Configuration
    LLM_PROVIDER: str = "nvidia"  # nvidia, openai, ollama, local
    OPENAI_API_KEY: str = ""
    OPENAI_MODEL: str = "gpt-4o-mini"
    OLLAMA_BASE_URL: str = "http://localhost:11434"
    OLLAMA_MODEL: str = "llama3"

    RATE_LIMIT_PER_MINUTE: int = 100


@lru_cache()
def get_settings() -> Settings:
    return Settings()
