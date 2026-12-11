from fastapi import APIRouter, Depends, HTTPException, Response, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.auth import create_session_token, get_current_user
from app.core.config import Settings, get_settings
from app.db import get_db
from app.models import User
from app.schemas.auth import LoginIn, TokenOut, UserOut
from app.services import users as users_service

router = APIRouter(tags=["auth"])


@router.post("/auth/login", response_model=TokenOut)
async def login(
    payload: LoginIn,
    response: Response,
    session: AsyncSession = Depends(get_db),
    settings: Settings = Depends(get_settings),
) -> TokenOut:
    user = await users_service.authenticate_user(session, payload.username, payload.password)
    if user is None:
        raise HTTPException(status.HTTP_401_UNAUTHORIZED, detail="invalid credentials")
    token = create_session_token(user.username, settings)
    response.set_cookie(
        key=settings.session_cookie,
        value=token,
        httponly=True,
        samesite="lax",
        max_age=settings.session_max_age,
    )
    return TokenOut(access_token=token, username=user.username, role=user.role)


@router.post("/auth/logout", status_code=status.HTTP_204_NO_CONTENT)
async def logout(response: Response, settings: Settings = Depends(get_settings)) -> None:
    response.delete_cookie(settings.session_cookie)


@router.get("/auth/me", response_model=UserOut)
async def me(user: User = Depends(get_current_user)) -> UserOut:
    return UserOut(username=user.username, role=user.role)
