from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session

from app.auth import get_current_user_optional
from app.db import get_db
from app.models import User
from app.schemas import SearchOut
from app import services

router = APIRouter()


@router.get("/search", response_model=SearchOut)
def search(
    q: str = Query(..., min_length=1),
    db: Session = Depends(get_db),
    user: User | None = Depends(get_current_user_optional),
) -> SearchOut:
    pages = services.search_pages(db, q, user)
    return SearchOut(query=q, results=[services.page_to_summary(p) for p in pages])
