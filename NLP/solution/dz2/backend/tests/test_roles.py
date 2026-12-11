import pytest

from tests.conftest import auth_header


async def _create_pages(client):
    editor = await auth_header(client, "editor", "editor")
    assert (
        await client.post(
            "/api/pages",
            headers=editor,
            json={
                "path": "public/home",
                "title": "Public home",
                "body_md": "visible",
                "tags": ["public"],
            },
        )
    ).status_code == 201
    assert (
        await client.post(
            "/api/pages",
            headers=editor,
            json={
                "path": "private/notes",
                "title": "Private notes",
                "body_md": "secret",
                "tags": ["internal"],
            },
        )
    ).status_code == 201
    return editor


@pytest.mark.asyncio
async def test_reader_sees_only_public(client):
    await _create_pages(client)
    reader = await auth_header(client, "reader", "reader")
    listing = await client.get("/api/pages", headers=reader)
    assert listing.status_code == 200
    paths = {p["path"] for p in listing.json()}
    assert paths == {"public/home"}

    assert (await client.get("/api/pages/public/home", headers=reader)).status_code == 200
    assert (await client.get("/api/pages/private/notes", headers=reader)).status_code == 404

    search = await client.get("/api/search", params={"q": "secret"}, headers=reader)
    assert search.status_code == 200
    assert search.json() == []


@pytest.mark.asyncio
async def test_editor_can_write_reader_cannot(client):
    reader = await auth_header(client, "reader", "reader")
    denied = await client.post(
        "/api/pages",
        headers=reader,
        json={"path": "x/y", "title": "Nope", "body_md": "", "tags": ["public"]},
    )
    assert denied.status_code == 403

    client.cookies.clear()
    anon = await client.post(
        "/api/pages",
        json={"path": "x/z", "title": "Nope", "body_md": "", "tags": ["public"]},
    )
    assert anon.status_code == 401


@pytest.mark.asyncio
async def test_admin_sees_private(client):
    await _create_pages(client)
    admin = await auth_header(client, "admin", "admin-pass")
    listing = await client.get("/api/pages", headers=admin)
    assert listing.status_code == 200
    paths = {p["path"] for p in listing.json()}
    assert paths == {"private/notes", "public/home"}
