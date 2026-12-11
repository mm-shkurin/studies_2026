from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.security import hash_password
from app.models import User

ROLE_ADMIN = "admin"
ROLE_EDITOR = "editor"
ROLE_READER = "reader"
PUBLIC_TAG = "public"


async def ensure_admin(session: AsyncSession, username: str, password: str) -> User:
    user = await session.scalar(select(User).where(User.username == username))
    if user is None:
        user = User(
            username=username,
            password_hash=hash_password(password),
            role=ROLE_ADMIN,
        )
        session.add(user)
        await session.commit()
        await session.refresh(user)
        return user
    if user.role != ROLE_ADMIN:
        user.role = ROLE_ADMIN
        await session.commit()
        await session.refresh(user)
    return user


async def ensure_demo_users(session: AsyncSession) -> None:
    """Create editor/reader demo accounts if missing (passwords match usernames)."""
    defaults = [
        ("editor", "editor", ROLE_EDITOR),
        ("reader", "reader", ROLE_READER),
    ]
    for username, password, role in defaults:
        exists = await session.scalar(select(User).where(User.username == username))
        if exists is None:
            session.add(
                User(username=username, password_hash=hash_password(password), role=role)
            )
    await session.commit()


async def authenticate_user(
    session: AsyncSession, username: str, password: str
) -> User | None:
    from app.core.security import verify_password

    user = await session.scalar(select(User).where(User.username == username))
    if user is None:
        return None
    if not verify_password(password, user.password_hash):
        return None
    return user


def user_can_write(user: User | None) -> bool:
    return user is not None and user.role in {ROLE_ADMIN, ROLE_EDITOR}


def user_can_export(user: User | None) -> bool:
    return user is not None and user.role == ROLE_ADMIN


def user_can_read(user: User | None, tags: list[str]) -> bool:
    if user is not None and user.role in {ROLE_ADMIN, ROLE_EDITOR}:
        return True
    return PUBLIC_TAG in tags
