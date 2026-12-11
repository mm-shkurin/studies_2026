import pytest

from tests.conftest import auth_header


@pytest.mark.asyncio
async def test_xss_script_stripped(client):
    headers = await auth_header(client, "editor", "editor")
    response = await client.post(
        "/api/pages",
        headers=headers,
        json={
            "path": "security/xss",
            "title": "XSS",
            "body_md": "Safe text <script>alert(1)</script> and [link](javascript:alert(1))",
            "tags": ["public"],
        },
    )
    assert response.status_code == 201, response.text
    html = response.json()["body_html"]
    assert "<script>" not in html.lower()
    assert "javascript:" not in html.lower()
    assert "Safe text" in html
