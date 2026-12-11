import io
import zipfile
from pathlib import PurePosixPath

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload

from app.models import Page


async def export_pages_zip(session: AsyncSession) -> tuple[str, bytes]:
    """Build ZIP where each page path becomes a nested `.md` file."""
    pages = list(
        await session.scalars(
            select(Page).options(selectinload(Page.tags)).order_by(Page.path)
        )
    )
    buffer = io.BytesIO()
    with zipfile.ZipFile(buffer, "w", compression=zipfile.ZIP_DEFLATED) as zf:
        for page in pages:
            rel = PurePosixPath(page.path).with_suffix(".md")
            tags_line = ", ".join(t.name for t in page.tags)
            content = (
                f"---\n"
                f"title: {page.title}\n"
                f"path: {page.path}\n"
                f"tags: [{tags_line}]\n"
                f"---\n\n"
                f"# {page.title}\n\n"
                f"{page.body_md}\n"
            )
            zf.writestr(str(rel), content)
    return "miniwiki-export.zip", buffer.getvalue()
