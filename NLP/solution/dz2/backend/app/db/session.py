from collections.abc import AsyncGenerator
from pathlib import Path

from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker, create_async_engine
from sqlalchemy.pool import StaticPool

from app.core.config import get_settings
from app.db.base import Base

_engine = None
_session_factory: async_sessionmaker[AsyncSession] | None = None


def _ensure_sqlite_dir(url: str) -> None:
    if not url.startswith("sqlite") or ":memory:" in url:
        return
    # sqlite+aiosqlite:///./data/x.db → ./data/x.db; ////data/x.db → /data/x.db
    raw = url.split(":///", 1)[-1]
    path = Path(raw)
    if path.parent.as_posix() not in ("", "."):
        path.parent.mkdir(parents=True, exist_ok=True)


def reset_db_state() -> None:
    """Drop cached engine/session (tests)."""
    global _engine, _session_factory
    _engine = None
    _session_factory = None


def get_engine():
    global _engine
    if _engine is None:
        settings = get_settings()
        _ensure_sqlite_dir(settings.database_url)
        connect_args = {}
        engine_kwargs: dict = {"future": True}
        if settings.database_url.startswith("sqlite"):
            connect_args["check_same_thread"] = False
            # :memory: must share one connection or each checkout is empty.
            if ":memory:" in settings.database_url:
                engine_kwargs["poolclass"] = StaticPool
        _engine = create_async_engine(
            settings.database_url,
            connect_args=connect_args,
            **engine_kwargs,
        )
    return _engine


def get_session_factory() -> async_sessionmaker[AsyncSession]:
    global _session_factory
    if _session_factory is None:
        _session_factory = async_sessionmaker(
            bind=get_engine(),
            class_=AsyncSession,
            expire_on_commit=False,
            autoflush=False,
        )
    return _session_factory


async def init_db() -> None:
    engine = get_engine()
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)


async def get_db() -> AsyncGenerator[AsyncSession, None]:
    async with get_session_factory()() as session:
        yield session
