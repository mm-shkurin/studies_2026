from sqlalchemy import or_, select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload

from app.models import Page, Tag, User
from app.schemas.page import PageCreate, PageOut, PageSummary, PageUpdate, TreeNode, normalize_path
from app.services.errors import PageConflictError, PageNotFoundError
from app.services.markdown import render_markdown
from app.services.users import PUBLIC_TAG, ROLE_ADMIN, ROLE_EDITOR, user_can_read


def _needs_public_filter(user: User | None) -> bool:
    return user is None or user.role not in {ROLE_ADMIN, ROLE_EDITOR}


def _visible_stmt(user: User | None):
    stmt = select(Page).options(selectinload(Page.tags)).order_by(Page.path)
    if _needs_public_filter(user):
        stmt = stmt.join(Page.tags).where(Tag.name == PUBLIC_TAG).distinct()
    return stmt


async def get_or_create_tags(session: AsyncSession, names: list[str]) -> list[Tag]:
    tags: list[Tag] = []
    for name in names:
        tag = await session.scalar(select(Tag).where(Tag.name == name))
        if tag is None:
            tag = Tag(name=name)
            session.add(tag)
            await session.flush()
        tags.append(tag)
    return tags


def page_to_out(page: Page) -> PageOut:
    return PageOut(
        id=page.id,
        path=page.path,
        title=page.title,
        body_md=page.body_md,
        body_html=render_markdown(page.body_md),
        tags=[t.name for t in page.tags],
        created_at=page.created_at,
        updated_at=page.updated_at,
    )


def page_to_summary(page: Page) -> PageSummary:
    return PageSummary(
        id=page.id,
        path=page.path,
        title=page.title,
        tags=[t.name for t in page.tags],
        updated_at=page.updated_at,
    )


async def list_pages(session: AsyncSession, user: User | None = None) -> list[Page]:
    result = await session.scalars(_visible_stmt(user))
    return list(result.all())


async def get_page_by_path(session: AsyncSession, path: str) -> Page | None:
    try:
        path = normalize_path(path)
    except ValueError:
        return None
    return await session.scalar(
        select(Page).options(selectinload(Page.tags)).where(Page.path == path)
    )


async def get_readable_page(
    session: AsyncSession, path: str, user: User | None
) -> Page | None:
    page = await get_page_by_path(session, path)
    if page is None:
        return None
    if not user_can_read(user, [t.name for t in page.tags]):
        return None
    return page


async def create_page(session: AsyncSession, data: PageCreate) -> Page:
    if await get_page_by_path(session, data.path) is not None:
        raise PageConflictError(data.path)
    page = Page(
        path=data.path,
        title=data.title,
        body_md=data.body_md,
        tags=await get_or_create_tags(session, data.tags),
    )
    session.add(page)
    await session.commit()
    loaded = await get_page_by_path(session, page.path)
    assert loaded is not None
    return loaded


async def update_page(session: AsyncSession, path: str, data: PageUpdate) -> Page:
    page = await get_page_by_path(session, path)
    if page is None:
        raise PageNotFoundError(path)
    if data.path is not None and data.path != page.path:
        if await get_page_by_path(session, data.path) is not None:
            raise PageConflictError(data.path)
        page.path = data.path
    if data.title is not None:
        page.title = data.title
    if data.body_md is not None:
        page.body_md = data.body_md
    if data.tags is not None:
        page.tags = await get_or_create_tags(session, data.tags)
    await session.commit()
    loaded = await get_page_by_path(session, page.path)
    assert loaded is not None
    return loaded


async def delete_page(session: AsyncSession, path: str) -> None:
    page = await get_page_by_path(session, path)
    if page is None:
        raise PageNotFoundError(path)
    await session.delete(page)
    await session.commit()


async def search_pages(
    session: AsyncSession, query: str, user: User | None = None
) -> list[Page]:
    q = (query or "").strip()
    if not q:
        return []
    like = f"%{q}%"
    stmt = _visible_stmt(user).where(
        or_(Page.title.ilike(like), Page.body_md.ilike(like))
    )
    result = await session.scalars(stmt)
    return list(result.all())


def build_tree(pages: list[Page]) -> list[TreeNode]:
    root: dict = {}
    for page in pages:
        parts = page.path.split("/")
        node = root
        for i, part in enumerate(parts):
            node = node.setdefault(part, {"__children__": {}, "__page__": None})
            if i == len(parts) - 1:
                node["__page__"] = page
            node = node["__children__"]

    def walk(mapping: dict, prefix: str = "") -> list[TreeNode]:
        items: list[TreeNode] = []
        for name, payload in sorted(mapping.items()):
            path = f"{prefix}/{name}".strip("/")
            page = payload.get("__page__")
            items.append(
                TreeNode(
                    name=name,
                    path=page.path if page else None,
                    title=page.title if page else None,
                    children=walk(payload["__children__"], path),
                )
            )
        return items

    return walk(root)


async def list_tags(session: AsyncSession) -> list[tuple[str, int]]:
    tags = list(await session.scalars(select(Tag).options(selectinload(Tag.pages)).order_by(Tag.name)))
    return [(t.name, len(t.pages)) for t in tags]
