from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.auth import get_current_user_optional, require_roles
from app.db import get_db
from app.models import User
from app.schemas import PageCreate, PageOut, PageSummary, PageUpdate, TreeNode
from app import services

router = APIRouter()


@router.get("/pages", response_model=list[PageSummary])
def list_pages(
    db: Session = Depends(get_db),
    user: User | None = Depends(get_current_user_optional),
) -> list[PageSummary]:
    pages = list(db.scalars(services.visible_pages_query(user)).unique().all())
    return [services.page_to_summary(p) for p in pages]


@router.get("/pages/tree", response_model=list[TreeNode])
def pages_tree(
    db: Session = Depends(get_db),
    user: User | None = Depends(get_current_user_optional),
) -> list[TreeNode]:
    pages = list(db.scalars(services.visible_pages_query(user)).unique().all())
    return services.build_tree(pages)


@router.get("/pages/{path:path}", response_model=PageOut)
def get_page(
    path: str,
    db: Session = Depends(get_db),
    user: User | None = Depends(get_current_user_optional),
) -> PageOut:
    page = services.get_page_by_path(db, path)
    if page is None or not services.user_can_read(user, page):
        raise HTTPException(status.HTTP_404_NOT_FOUND, detail="page not found")
    return services.page_to_out(page)


@router.post("/pages", response_model=PageOut, status_code=status.HTTP_201_CREATED)
def create_page(
    payload: PageCreate,
    db: Session = Depends(get_db),
    user: User = Depends(require_roles(services.ROLE_ADMIN, services.ROLE_EDITOR)),
) -> PageOut:
    page = services.create_page(db, payload, user)
    return services.page_to_out(page)


@router.put("/pages/{path:path}", response_model=PageOut)
def update_page(
    path: str,
    payload: PageUpdate,
    db: Session = Depends(get_db),
    user: User = Depends(require_roles(services.ROLE_ADMIN, services.ROLE_EDITOR)),
) -> PageOut:
    page = services.get_page_by_path(db, path)
    if page is None:
        raise HTTPException(status.HTTP_404_NOT_FOUND, detail="page not found")
    page = services.update_page(db, page, payload, user)
    return services.page_to_out(page)


@router.delete("/pages/{path:path}", status_code=status.HTTP_204_NO_CONTENT)
def delete_page(
    path: str,
    db: Session = Depends(get_db),
    user: User = Depends(require_roles(services.ROLE_ADMIN, services.ROLE_EDITOR)),
) -> None:
    page = services.get_page_by_path(db, path)
    if page is None:
        raise HTTPException(status.HTTP_404_NOT_FOUND, detail="page not found")
    services.delete_page(db, page, user)
