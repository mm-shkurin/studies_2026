import os

import pytest
from httpx import ASGITransport, AsyncClient

os.environ["DATABASE_URL"] = "sqlite+aiosqlite:///:memory:"
os.environ["SECRET_KEY"] = "test-secret"
os.environ["ADMIN_USERNAME"] = "admin"
os.environ["ADMIN_PASSWORD"] = "admin-pass"

from app.core.config import get_settings
from app.db import get_session_factory, init_db
from app.db.session import reset_db_state
from app.main import create_app
from app.services import users as users_service
import app.models  # noqa: F401

get_settings.cache_clear()
reset_db_state()


@pytest.fixture
async def client():
    get_settings.cache_clear()
    reset_db_state()
    await init_db()
    settings = get_settings()
    async with get_session_factory()() as session:
        await users_service.ensure_admin(
            session, settings.admin_username, settings.admin_password
        )
        await users_service.ensure_demo_users(session)
    app = create_app()
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as ac:
        yield ac
    reset_db_state()
    get_settings.cache_clear()


async def auth_header(client: AsyncClient, username: str, password: str) -> dict[str, str]:
    response = await client.post(
        "/api/auth/login",
        json={"username": username, "password": password},
    )
    assert response.status_code == 200, response.text
    token = response.json()["access_token"]
    return {"Authorization": f"Bearer {token}"}
