import pytest

from tests.conftest import auth_header


@pytest.mark.asyncio
async def test_crud_pages(client):
    headers = await auth_header(client, "editor", "editor")
    created = await client.post(
        "/api/pages",
        headers=headers,
        json={
            "path": "docs/nlp",
            "title": "NLP",
            "body_md": "Hello **world**",
            "tags": ["public", "course"],
        },
    )
    assert created.status_code == 201, created.text
    body = created.json()
    assert body["path"] == "docs/nlp"
    assert "<strong>world</strong>" in body["body_html"]
    assert "public" in body["tags"]

    listed = await client.get("/api/pages", headers=headers)
    assert listed.status_code == 200
    assert any(p["path"] == "docs/nlp" for p in listed.json())

    got = await client.get("/api/pages/docs/nlp", headers=headers)
    assert got.status_code == 200
    assert got.json()["title"] == "NLP"

    updated = await client.put(
        "/api/pages/docs/nlp",
        headers=headers,
        json={"title": "NLP updated", "body_md": "Updated"},
    )
    assert updated.status_code == 200
    assert updated.json()["title"] == "NLP updated"

    conflict = await client.post(
        "/api/pages",
        headers=headers,
        json={"path": "docs/nlp", "title": "dup", "body_md": ""},
    )
    assert conflict.status_code == 409

    deleted = await client.delete("/api/pages/docs/nlp", headers=headers)
    assert deleted.status_code == 204
    assert (await client.get("/api/pages/docs/nlp", headers=headers)).status_code == 404


@pytest.mark.asyncio
async def test_rename_path_conflict(client):
    headers = await auth_header(client, "editor", "editor")
    await client.post(
        "/api/pages",
        headers=headers,
        json={"path": "a/one", "title": "One", "body_md": ""},
    )
    await client.post(
        "/api/pages",
        headers=headers,
        json={"path": "a/two", "title": "Two", "body_md": ""},
    )
    response = await client.put(
        "/api/pages/a/one",
        headers=headers,
        json={"path": "a/two"},
    )
    assert response.status_code == 409
