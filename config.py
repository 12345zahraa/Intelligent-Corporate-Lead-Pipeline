import os
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """System-wide configuration settings managed via Pydantic."""

    # API Configuration for LLMs and Agent Orchestration
    OPENAI_API_KEY: str = os.getenv("OPENAI_API_KEY", "not-needed-for-local")
    OLLAMA_BASE_URL: str = os.getenv("OLLAMA_BASE_URL", "http://localhost:11434")
    LOCAL_LLM_MODEL: str = "gemma2:2b"  # Explicitly using your local Gemma2 model

    # Scraper & Crawler Settings
    CONCURRENT_REQUESTS: int = 5
    REQUEST_TIMEOUT: int = 30
    USER_AGENT: str = (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
    )

    class Config:
        env_file = ".env"


settings = Settings()