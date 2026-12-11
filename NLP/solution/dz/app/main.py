from pathlib import Path

from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles

from app.api import api_router
from app.config import get_settings
from app.db import get_session_factory, init_db
from app.services import ensure_admin, ensure_demo_users
from app.web.routes import router as web_router

STATIC_DIR = Path(__file__).resolve().parent / "web" / "static"


def create_app() -> FastAPI:
    settings = get_settings()
    app = FastAPI(
        title="MiniWiki API",
        description=(
            "Упрощённый аналог Wiki.js: страницы с иерархическими путями, "
            "Markdown, роли admin/editor/reader, поиск, теги, дерево и экспорт."
        ),
        version="1.0.0",
    )

    @app.on_event("startup")
    def _startup() -> None:
        Path("data").mkdir(parents=True, exist_ok=True)
        init_db()
        db = get_session_factory()()
        try:
            ensure_admin(db, settings.admin_username, settings.admin_password)
            ensure_demo_users(db)
        finally:
            db.close()

    @app.get("/health")
    def health() -> dict[str, str]:
        return {"status": "ok"}

    app.include_router(api_router)
    app.include_router(web_router)
    app.mount("/static", StaticFiles(directory=str(STATIC_DIR)), name="static")
    return app


app = create_app()
