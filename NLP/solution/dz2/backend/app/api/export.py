from fastapi import APIRouter, Depends
from fastapi.responses import Response
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.auth import require_roles
from app.db import get_db
from app.models import User
from app.services import export as export_service
from app.services.users import ROLE_ADMIN

router = APIRouter(tags=["export"])


@router.get("/export")
async def export_markdown(
    session: AsyncSession = Depends(get_db),
    _user: User = Depends(require_roles(ROLE_ADMIN)),
) -> Response:
    filename, payload = await export_service.export_pages_zip(session)
    return Response(
        content=payload,
        media_type="application/zip",
        headers={"Content-Disposition": f'attachment; filename="{filename}"'},
    )
