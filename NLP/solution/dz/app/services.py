from __future__ import annotations

import io
import zipfile
from pathlib import PurePosixPath

from fastapi import HTTPException, status
from sqlalchemy import or_, select
from sqlalchemy.orm import Session, selectinload

from app.markdown_utils import render_markdown
from app.models import Page, Tag, User
from app.schemas import PageCreate, PageOut, PageSummary, PageUpdate, TreeNode, normalize_path
from app.security import hash_password


ROLE_ADMIN = "admin"
ROLE_EDITOR = "editor"
ROLE_READER = "reader"
PUBLIC_TAG = "public"


def ensure_admin(db: Session, username: str, password: str) -> User:
    user = db.scalar(select(User).where(User.username == username))
    if user is None:
        user = User(username=username, password_hash=hash_password(password), role=ROLE_ADMIN)
        db.add(user)
        db.commit()
        db.refresh(user)
        return user
    if user.role != ROLE_ADMIN:
        user.role = ROLE_ADMIN
        db.commit()
        db.refresh(user)
    return user


def ensure_demo_users(db: Session) -> None:
    """Создаёт editor/reader для демонстрации ролей, если их ещё нет."""
    defaults = [
        ("editor", "editor", ROLE_EDITOR),
        ("reader", "reader", ROLE_READER),
    ]
    for username, password, role in defaults:
        exists = db.scalar(select(User).where(User.username == username))
        if exists is None:
            db.add(User(username=username, password_hash=hash_password(password), role=role))
    db.commit()


def get_or_create_tags(db: Session, names: list[str]) -> list[Tag]:
    tags: list[Tag] = []
    for name in names:
        tag = db.scalar(select(Tag).where(Tag.name == name))
        if tag is None:
            tag = Tag(name=name)
            db.add(tag)
            db.flush()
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
        author=page.author.username if page.author else None,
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


def user_can_read(user: User | None, page: Page) -> bool:
    if user is None:
        return any(t.name == PUBLIC_TAG for t in page.tags)
    if user.role in {ROLE_ADMIN, ROLE_EDITOR}:
        return True
    if user.role == ROLE_READER:
        return any(t.name == PUBLIC_TAG for t in page.tags)
    return False


def user_can_write(user: User | None) -> bool:
    return user is not None and user.role in {ROLE_ADMIN, ROLE_EDITOR}


def user_can_export(user: User | None) -> bool:
    return user is not None and user.role == ROLE_ADMIN


def visible_pages_query(user: User | None):
    stmt = select(Page).options(selectinload(Page.tags), selectinload(Page.author)).order_by(Page.path)
    if user is None or user.role == ROLE_READER:
        stmt = stmt.join(Page.tags).where(Tag.name == PUBLIC_TAG).distinct()
    return stmt


def get_page_by_path(db: Session, path: str) -> Page | None:
    path = normalize_path(path)
    return db.scalar(
        select(Page)
        .options(selectinload(Page.tags), selectinload(Page.author))
        .where(Page.path == path)
    )


def create_page(db: Session, data: PageCreate, author: User) -> Page:
    if not user_can_write(author):
        raise HTTPException(status.HTTP_403_FORBIDDEN, detail="write forbidden")
    if get_page_by_path(db, data.path) is not None:
        raise HTTPException(status.HTTP_409_CONFLICT, detail="page already exists")
    page = Page(
        path=data.path,
        title=data.title,
        body_md=data.body_md,
        author_id=author.id,
        tags=get_or_create_tags(db, data.tags),
    )
    db.add(page)
    db.commit()
    db.refresh(page)
    return get_page_by_path(db, page.path)  # type: ignore[return-value]


def update_page(db: Session, page: Page, data: PageUpdate, user: User) -> Page:
    if not user_can_write(user):
        raise HTTPException(status.HTTP_403_FORBIDDEN, detail="write forbidden")
    if data.path is not None and data.path != page.path:
        if get_page_by_path(db, data.path) is not None:
            raise HTTPException(status.HTTP_409_CONFLICT, detail="page already exists")
        page.path = data.path
    if data.title is not None:
        page.title = data.title
    if data.body_md is not None:
        page.body_md = data.body_md
    if data.tags is not None:
        page.tags = get_or_create_tags(db, data.tags)
    db.commit()
    db.refresh(page)
    return get_page_by_path(db, page.path)  # type: ignore[return-value]


def delete_page(db: Session, page: Page, user: User) -> None:
    if not user_can_write(user):
        raise HTTPException(status.HTTP_403_FORBIDDEN, detail="write forbidden")
    db.delete(page)
    db.commit()


def search_pages(db: Session, query: str, user: User | None) -> list[Page]:
    q = (query or "").strip()
    if not q:
        return []
    like = f"%{q}%"
    stmt = visible_pages_query(user).where(or_(Page.title.ilike(like), Page.body_md.ilike(like)))
    return list(db.scalars(stmt).unique().all())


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


def export_pages_zip(db: Session, user: User) -> tuple[str, bytes]:
    if not user_can_export(user):
        raise HTTPException(status.HTTP_403_FORBIDDEN, detail="export forbidden")
    pages = list(db.scalars(select(Page).options(selectinload(Page.tags)).order_by(Page.path)).all())
    buffer = io.BytesIO()
    files: list[str] = []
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
            files.append(str(rel))
    return "miniwiki-export.zip", buffer.getvalue()
