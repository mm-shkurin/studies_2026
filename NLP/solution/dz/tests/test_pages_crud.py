from tests.conftest import auth_header


def test_crud_pages(client):
    headers = auth_header(client, "editor", "editor")
    created = client.post(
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

    got = client.get("/api/pages/docs/nlp", headers=headers)
    assert got.status_code == 200
    assert got.json()["title"] == "NLP"

    updated = client.put(
        "/api/pages/docs/nlp",
        headers=headers,
        json={"title": "NLP updated", "body_md": "Updated"},
    )
    assert updated.status_code == 200
    assert updated.json()["title"] == "NLP updated"

    deleted = client.delete("/api/pages/docs/nlp", headers=headers)
    assert deleted.status_code == 204
    assert client.get("/api/pages/docs/nlp", headers=headers).status_code == 404
