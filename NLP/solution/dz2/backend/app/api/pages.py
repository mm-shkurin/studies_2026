from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.auth import get_current_user_optional, require_roles
from app.db import get_db
from app.models import User
from app.schemas.page import PageCreate, PageOut, PageSummary, PageUpdate, TagOut, TreeNode
from app.services import pages as pages_service
from app.services.errors import PageConflictError, PageError, PageNotFoundError
from app.services.users import ROLE_ADMIN, ROLE_EDITOR

router = APIRouter(tags=["pages"])


def _http_for_page_error(exc: PageError) -> HTTPException:
    if isinstance(exc, PageNotFoundError):
        return HTTPException(status.HTTP_404_NOT_FOUND, detail=exc.message)
    if isinstance(exc, PageConflictError):
        return HTTPException(status.HTTP_409_CONFLICT, detail=exc.message)
    return HTTPException(status.HTTP_400_BAD_REQUEST, detail=exc.message)


@router.get("/pages", response_model=list[PageSummary])
async def list_pages(
    session: AsyncSession = Depends(get_db),
    user: User | None = Depends(get_current_user_optional),
) -> list[PageSummary]:
    items = await pages_service.list_pages(session, user)
    return [pages_service.page_to_summary(p) for p in items]


@router.get("/pages/tree", response_model=list[TreeNode])
async def pages_tree(
    session: AsyncSession = Depends(get_db),
    user: User | None = Depends(get_current_user_optional),
) -> list[TreeNode]:
    items = await pages_service.list_pages(session, user)
    return pages_service.build_tree(items)


@router.get("/search", response_model=list[PageSummary])
async def search_pages(
    q: str = "",
    session: AsyncSession = Depends(get_db),
    user: User | None = Depends(get_current_user_optional),
) -> list[PageSummary]:
    items = await pages_service.search_pages(session, q, user)
    return [pages_service.page_to_summary(p) for p in items]


@router.get("/tags", response_model=list[TagOut])
async def list_tags(
    session: AsyncSession = Depends(get_db),
    user: User | None = Depends(get_current_user_optional),
) -> list[TagOut]:
    # Counts from pages visible to the current role (reader/anon → public only).
    visible = await pages_service.list_pages(session, user)
    counts: dict[str, int] = {}
    for page in visible:
        for tag in page.tags:
            counts[tag.name] = counts.get(tag.name, 0) + 1
    return [TagOut(name=name, pages_count=count) for name, count in sorted(counts.items())]


@router.get("/pages/{path:path}", response_model=PageOut)
async def get_page(
    path: str,
    session: AsyncSession = Depends(get_db),
    user: User | None = Depends(get_current_user_optional),
) -> PageOut:
    page = await pages_service.get_readable_page(session, path, user)
    if page is None:
        raise HTTPException(status.HTTP_404_NOT_FOUND, detail="page not found")
    return pages_service.page_to_out(page)


@router.post("/pages", response_model=PageOut, status_code=status.HTTP_201_CREATED)
async def create_page(
    payload: PageCreate,
    session: AsyncSession = Depends(get_db),
    _user: User = Depends(require_roles(ROLE_ADMIN, ROLE_EDITOR)),
) -> PageOut:
    try:
        page = await pages_service.create_page(session, payload)
    except PageError as exc:
        raise _http_for_page_error(exc) from exc
    return pages_service.page_to_out(page)


@router.put("/pages/{path:path}", response_model=PageOut)
async def update_page(
    path: str,
    payload: PageUpdate,
    session: AsyncSession = Depends(get_db),
    _user: User = Depends(require_roles(ROLE_ADMIN, ROLE_EDITOR)),
) -> PageOut:
    try:
        page = await pages_service.update_page(session, path, payload)
    except PageError as exc:
        raise _http_for_page_error(exc) from exc
    return pages_service.page_to_out(page)


@router.delete("/pages/{path:path}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_page(
    path: str,
    session: AsyncSession = Depends(get_db),
    _user: User = Depends(require_roles(ROLE_ADMIN, ROLE_EDITOR)),
) -> None:
    try:
        await pages_service.delete_page(session, path)
    except PageError as exc:
        raise _http_for_page_error(exc) from exc
