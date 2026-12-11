from datetime import datetime

from pydantic import BaseModel, Field, field_validator


def normalize_path(path: str) -> str:
    path = (path or "").strip().strip("/")
    parts = [p for p in path.split("/") if p]
    if not parts:
        raise ValueError("path must not be empty")
    for part in parts:
        if part in {".", ".."} or any(c in part for c in " \\?#%"):
            raise ValueError(f"invalid path segment: {part!r}")
    return "/".join(parts)


class TokenOut(BaseModel):
    access_token: str
    token_type: str = "bearer"
    role: str
    username: str


class UserOut(BaseModel):
    id: int
    username: str
    role: str

    model_config = {"from_attributes": True}


class LoginIn(BaseModel):
    username: str
    password: str


class PageCreate(BaseModel):
    path: str
    title: str = Field(min_length=1, max_length=256)
    body_md: str = ""
    tags: list[str] = Field(default_factory=list)

    @field_validator("path")
    @classmethod
    def _path(cls, value: str) -> str:
        return normalize_path(value)

    @field_validator("tags")
    @classmethod
    def _tags(cls, value: list[str]) -> list[str]:
        cleaned = []
        for tag in value:
            name = tag.strip().lower()
            if name and name not in cleaned:
                cleaned.append(name)
        return cleaned


class PageUpdate(BaseModel):
    title: str | None = Field(default=None, min_length=1, max_length=256)
    body_md: str | None = None
    tags: list[str] | None = None
    path: str | None = None

    @field_validator("path")
    @classmethod
    def _path(cls, value: str | None) -> str | None:
        if value is None:
            return None
        return normalize_path(value)

    @field_validator("tags")
    @classmethod
    def _tags(cls, value: list[str] | None) -> list[str] | None:
        if value is None:
            return None
        cleaned = []
        for tag in value:
            name = tag.strip().lower()
            if name and name not in cleaned:
                cleaned.append(name)
        return cleaned


class PageOut(BaseModel):
    id: int
    path: str
    title: str
    body_md: str
    body_html: str
    tags: list[str]
    author: str | None
    created_at: datetime | None
    updated_at: datetime | None


class PageSummary(BaseModel):
    id: int
    path: str
    title: str
    tags: list[str]
    updated_at: datetime | None


class SearchOut(BaseModel):
    query: str
    results: list[PageSummary]


class TreeNode(BaseModel):
    name: str
    path: str | None = None
    title: str | None = None
    children: list["TreeNode"] = Field(default_factory=list)


class ExportOut(BaseModel):
    filename: str
    files: list[str]
