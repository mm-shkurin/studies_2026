from tests.conftest import auth_header


def _create_pages(client):
    editor = auth_header(client, "editor", "editor")
    assert (
        client.post(
            "/api/pages",
            headers=editor,
            json={
                "path": "public/home",
                "title": "Public home",
                "body_md": "visible",
                "tags": ["public"],
            },
        ).status_code
        == 201
    )
    assert (
        client.post(
            "/api/pages",
            headers=editor,
            json={
                "path": "private/notes",
                "title": "Private notes",
                "body_md": "secret",
                "tags": ["internal"],
            },
        ).status_code
        == 201
    )


def test_reader_sees_only_public(client):
    _create_pages(client)
    reader = auth_header(client, "reader", "reader")
    listing = client.get("/api/pages", headers=reader)
    assert listing.status_code == 200
    paths = {p["path"] for p in listing.json()}
    assert paths == {"public/home"}

    assert client.get("/api/pages/public/home", headers=reader).status_code == 200
    assert client.get("/api/pages/private/notes", headers=reader).status_code == 404


def test_editor_can_write_reader_cannot(client):
    reader = auth_header(client, "reader", "reader")
    denied = client.post(
        "/api/pages",
        headers=reader,
        json={"path": "x/y", "title": "Nope", "body_md": "", "tags": ["public"]},
    )
    assert denied.status_code == 403


def test_export_admin_only(client):
    _create_pages(client)
    editor = auth_header(client, "editor", "editor")
    reader = auth_header(client, "reader", "reader")
    admin = auth_header(client, "admin", "admin-pass")

    assert client.get("/api/export", headers=editor).status_code == 403
    assert client.get("/api/export", headers=reader).status_code == 403
    exported = client.get("/api/export", headers=admin)
    assert exported.status_code == 200
    assert exported.headers["content-type"].startswith("application/zip")
    assert exported.content[:2] == b"PK"
