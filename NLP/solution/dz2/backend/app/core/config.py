from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")

    app_name: str = "MiniWiki"
    secret_key: str = "dev-secret-change-me"
    database_url: str = "sqlite+aiosqlite:///./data/miniwiki.db"
    admin_username: str = "admin"
    admin_password: str = "admin"
    session_cookie: str = "miniwiki_session"
    session_max_age: int = 60 * 60 * 24 * 7
    cors_origins: str = "http://127.0.0.1:5173,http://localhost:5173,http://127.0.0.1,http://localhost"


@lru_cache
def get_settings() -> Settings:
    return Settings()
