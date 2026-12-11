from fastapi import APIRouter, Depends
from fastapi.responses import Response
from sqlalchemy.orm import Session

from app.auth import require_roles
from app.db import get_db
from app.models import User
from app import services

router = APIRouter()


@router.get("/export")
def export_markdown(
    db: Session = Depends(get_db),
    user: User = Depends(require_roles(services.ROLE_ADMIN)),
) -> Response:
    filename, payload = services.export_pages_zip(db, user)
    return Response(
        content=payload,
        media_type="application/zip",
        headers={"Content-Disposition": f'attachment; filename="{filename}"'},
    )
