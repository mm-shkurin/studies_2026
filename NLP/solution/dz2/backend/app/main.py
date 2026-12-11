from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api import auth, export, health, pages
from app.core.config import get_settings
from app.db import get_session_factory, init_db
from app.services import users as users_service


@asynccontextmanager
async def lifespan(_app: FastAPI):
    # Register models on metadata before create_all.
    import app.models  # noqa: F401

    await init_db()
    settings = get_settings()
    async with get_session_factory()() as session:
        await users_service.ensure_admin(
            session, settings.admin_username, settings.admin_password
        )
        await users_service.ensure_demo_users(session)
    yield


def create_app() -> FastAPI:
    settings = get_settings()
    app = FastAPI(
        title=settings.app_name,
        description=(
            "Упрощённый аналог Wiki.js: страницы с иерархическими путями, "
            "Markdown, роли admin/editor/reader, поиск, теги, дерево и экспорт."
        ),
        version="0.4.0",
        lifespan=lifespan,
    )

    origins = [o.strip() for o in settings.cors_origins.split(",") if o.strip()]
    if origins:
        app.add_middleware(
            CORSMiddleware,
            allow_origins=origins,
            allow_credentials=True,
            allow_methods=["*"],
            allow_headers=["*"],
        )

    # Probes on root and under /api (gateway / Compose).
    app.include_router(health.router)
    app.include_router(health.router, prefix="/api")
    # REST only under /api.
    app.include_router(auth.router, prefix="/api")
    app.include_router(pages.router, prefix="/api")
    app.include_router(export.router, prefix="/api")
    return app


app = create_app()
