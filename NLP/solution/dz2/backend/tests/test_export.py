import io
import zipfile

import pytest

from tests.conftest import auth_header


async def _seed(client):
    editor = await auth_header(client, "editor", "editor")
    assert (
        await client.post(
            "/api/pages",
            headers=editor,
            json={
                "path": "docs/nlp",
                "title": "NLP",
                "body_md": "hello",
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
                "title": "Notes",
                "body_md": "secret",
                "tags": ["internal"],
            },
        )
    ).status_code == 201


@pytest.mark.asyncio
async def test_export_admin_only(client):
    await _seed(client)
    editor = await auth_header(client, "editor", "editor")
    reader = await auth_header(client, "reader", "reader")
    admin = await auth_header(client, "admin", "admin-pass")

    assert (await client.get("/api/export", headers=editor)).status_code == 403
    assert (await client.get("/api/export", headers=reader)).status_code == 403

    client.cookies.clear()
    assert (await client.get("/api/export")).status_code == 401

    exported = await client.get("/api/export", headers=admin)
    assert exported.status_code == 200
    assert exported.headers["content-type"].startswith("application/zip")
    assert exported.content[:2] == b"PK"

    with zipfile.ZipFile(io.BytesIO(exported.content)) as zf:
        names = set(zf.namelist())
        assert names == {"docs/nlp.md", "private/notes.md"}
        nlp = zf.read("docs/nlp.md").decode("utf-8")
        assert "title: NLP" in nlp
        assert "hello" in nlp
        assert "# NLP" in nlp
