import pytest

from tests.conftest import auth_header


async def _seed(client):
    headers = await auth_header(client, "editor", "editor")
    await client.post(
        "/api/pages",
        headers=headers,
        json={
            "path": "docs/nlp",
            "title": "Обработка языка",
            "body_md": "Токенизация и эмбеддинги",
            "tags": ["public", "nlp"],
        },
    )
    await client.post(
        "/api/pages",
        headers=headers,
        json={
            "path": "docs/db",
            "title": "Базы данных",
            "body_md": "SQLite и индексы",
            "tags": ["course"],
        },
    )
    return headers


@pytest.mark.asyncio
async def test_search_by_title_and_body(client):
    headers = await _seed(client)

    by_title = await client.get("/api/search", params={"q": "языка"}, headers=headers)
    assert by_title.status_code == 200
    assert any(p["path"] == "docs/nlp" for p in by_title.json())

    by_body = await client.get("/api/search", params={"q": "эмбеддинги"}, headers=headers)
    assert by_body.status_code == 200
    assert any(p["path"] == "docs/nlp" for p in by_body.json())

    empty = await client.get("/api/search", params={"q": ""}, headers=headers)
    assert empty.status_code == 200
    assert empty.json() == []


@pytest.mark.asyncio
async def test_tree_and_tags(client):
    headers = await _seed(client)

    tree = await client.get("/api/pages/tree", headers=headers)
    assert tree.status_code == 200
    data = tree.json()
    assert data[0]["name"] == "docs"
    child_paths = {c.get("path") for c in data[0]["children"]}
    assert "docs/nlp" in child_paths
    assert "docs/db" in child_paths

    tags = await client.get("/api/tags", headers=headers)
    assert tags.status_code == 200
    names = {t["name"] for t in tags.json()}
    assert {"public", "nlp", "course"} <= names
