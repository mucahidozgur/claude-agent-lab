"""Application configuration, loaded from environment variables or a .env file."""

from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Runtime settings for the lab."""

    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8")

    anthropic_api_key: str
    claude_model: str = "claude-opus-5-5"


@lru_cache(maxsize=1)
def get_settings() -> Settings:
    """Return the process-wide settings, creating them on first call.

    Lazy so that importing this module never fails; the validation error only
    surfaces when settings are actually used (e.g. in tests without a key).
    """
    return Settings()
