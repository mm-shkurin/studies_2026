from tests.conftest import auth_header


def test_search_by_title_and_body(client):
    headers = auth_header(client, "editor", "editor")
    client.post(
        "/api/pages",
        headers=headers,
        json={
            "path": "docs/alpha",
            "title": "Transformer notes",
            "body_md": "attention is all you need",
            "tags": ["public"],
        },
    )
    client.post(
        "/api/pages",
        headers=headers,
        json={
            "path": "docs/beta",
            "title": "Other",
            "body_md": "unrelated",
            "tags": ["public"],
        },
    )

    by_title = client.get("/api/search", params={"q": "Transformer"}, headers=headers)
    assert by_title.status_code == 200
    assert [r["path"] for r in by_title.json()["results"]] == ["docs/alpha"]

    by_body = client.get("/api/search", params={"q": "attention"}, headers=headers)
    assert [r["path"] for r in by_body.json()["results"]] == ["docs/alpha"]
