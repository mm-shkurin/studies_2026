from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    secret_key: str = "dev-secret-change-me-please"
    admin_username: str = "admin"
    admin_password: str = "admin"
    database_url: str = "sqlite:///./data/miniwiki.db"
    host: str = "0.0.0.0"
    port: int = 8000
    session_cookie: str = "miniwiki_session"
    session_max_age: int = 60 * 60 * 24 * 7


@lru_cache
def get_settings() -> Settings:
    return Settings()
