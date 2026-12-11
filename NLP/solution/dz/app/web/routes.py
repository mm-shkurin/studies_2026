from __future__ import annotations

from pathlib import Path

from fastapi import APIRouter, Depends, Form, HTTPException, Request, status
from fastapi.responses import HTMLResponse, RedirectResponse, Response
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session

from app import services
from app.auth import authenticate_user, create_session_token, get_current_user_optional
from app.config import Settings, get_settings
from app.db import get_db
from app.markdown_utils import render_markdown
from app.models import User
from app.schemas import PageCreate, PageUpdate

TEMPLATES_DIR = Path(__file__).resolve().parent / "templates"
templates = Jinja2Templates(directory=str(TEMPLATES_DIR))
router = APIRouter()


def _ctx(request: Request, user: User | None, **extra):
    db: Session = request.state.db
    pages = list(db.scalars(services.visible_pages_query(user)).unique().all())
    return {
        "request": request,
        "user": user,
        "tree": services.build_tree(pages),
        "can_write": services.user_can_write(user),
        "can_export": services.user_can_export(user),
        **extra,
    }


@router.get("/", response_class=HTMLResponse)
def home(
    request: Request,
    db: Session = Depends(get_db),
    user: User | None = Depends(get_current_user_optional),
):
    request.state.db = db
    return templates.TemplateResponse("home.html", _ctx(request, user))


@router.get("/login", response_class=HTMLResponse)
def login_form(
    request: Request,
    db: Session = Depends(get_db),
    user: User | None = Depends(get_current_user_optional),
):
    request.state.db = db
    return templates.TemplateResponse("login.html", _ctx(request, user, error=None))


@router.post("/login")
def login_submit(
    request: Request,
    username: str = Form(...),
    password: str = Form(...),
    db: Session = Depends(get_db),
    settings: Settings = Depends(get_settings),
):
    request.state.db = db
    user = authenticate_user(db, username, password)
    if user is None:
        return templates.TemplateResponse(
            "login.html",
            _ctx(request, None, error="Неверный логин или пароль"),
            status_code=status.HTTP_401_UNAUTHORIZED,
        )
    token = create_session_token(user.username, settings)
    response = RedirectResponse("/", status_code=status.HTTP_303_SEE_OTHER)
    response.set_cookie(
        key=settings.session_cookie,
        value=token,
        httponly=True,
        samesite="lax",
        max_age=settings.session_max_age,
    )
    return response


@router.post("/logout")
def logout(settings: Settings = Depends(get_settings)):
    response = RedirectResponse("/", status_code=status.HTTP_303_SEE_OTHER)
    response.delete_cookie(settings.session_cookie)
    return response


@router.get("/search", response_class=HTMLResponse)
def search_page(
    request: Request,
    q: str = "",
    db: Session = Depends(get_db),
    user: User | None = Depends(get_current_user_optional),
):
    request.state.db = db
    results = services.search_pages(db, q, user) if q else []
    return templates.TemplateResponse(
        "search.html",
        _ctx(request, user, query=q, results=results),
    )


@router.get("/pages/new", response_class=HTMLResponse)
def new_page_form(
    request: Request,
    db: Session = Depends(get_db),
    user: User | None = Depends(get_current_user_optional),
):
    request.state.db = db
    if not services.user_can_write(user):
        raise HTTPException(status.HTTP_403_FORBIDDEN, detail="write forbidden")
    return templates.TemplateResponse(
        "edit.html",
        _ctx(
            request,
            user,
            mode="create",
            path="",
            title="",
            body_md="",
            tags="",
            preview_html="",
            error=None,
        ),
    )


@router.post("/pages/new", response_class=HTMLResponse)
def new_page_submit(
    request: Request,
    path: str = Form(...),
    title: str = Form(...),
    body_md: str = Form(""),
    tags: str = Form(""),
    action: str = Form("save"),
    db: Session = Depends(get_db),
    user: User | None = Depends(get_current_user_optional),
):
    request.state.db = db
    if not services.user_can_write(user):
        raise HTTPException(status.HTTP_403_FORBIDDEN, detail="write forbidden")
    tag_list = [t.strip() for t in tags.split(",") if t.strip()]
    if action == "preview":
        return templates.TemplateResponse(
            "edit.html",
            _ctx(
                request,
                user,
                mode="create",
                path=path,
                title=title,
                body_md=body_md,
                tags=tags,
                preview_html=render_markdown(body_md),
                error=None,
            ),
        )
    try:
        page = services.create_page(
            db,
            PageCreate(path=path, title=title, body_md=body_md, tags=tag_list),
            user,  # type: ignore[arg-type]
        )
    except HTTPException as exc:
        return templates.TemplateResponse(
            "edit.html",
            _ctx(
                request,
                user,
                mode="create",
                path=path,
                title=title,
                body_md=body_md,
                tags=tags,
                preview_html=render_markdown(body_md),
                error=str(exc.detail),
            ),
            status_code=exc.status_code,
        )
    return RedirectResponse(f"/w/{page.path}", status_code=status.HTTP_303_SEE_OTHER)


@router.get("/pages/edit/{path:path}", response_class=HTMLResponse)
def edit_page_form(
    path: str,
    request: Request,
    db: Session = Depends(get_db),
    user: User | None = Depends(get_current_user_optional),
):
    request.state.db = db
    if not services.user_can_write(user):
        raise HTTPException(status.HTTP_403_FORBIDDEN, detail="write forbidden")
    page = services.get_page_by_path(db, path)
    if page is None:
        raise HTTPException(status.HTTP_404_NOT_FOUND, detail="page not found")
    return templates.TemplateResponse(
        "edit.html",
        _ctx(
            request,
            user,
            mode="edit",
            path=page.path,
            title=page.title,
            body_md=page.body_md,
            tags=", ".join(t.name for t in page.tags),
            preview_html=render_markdown(page.body_md),
            error=None,
        ),
    )


@router.post("/pages/edit/{path:path}", response_class=HTMLResponse)
def edit_page_submit(
    path: str,
    request: Request,
    title: str = Form(...),
    body_md: str = Form(""),
    tags: str = Form(""),
    new_path: str = Form(...),
    action: str = Form("save"),
    db: Session = Depends(get_db),
    user: User | None = Depends(get_current_user_optional),
):
    request.state.db = db
    if not services.user_can_write(user):
        raise HTTPException(status.HTTP_403_FORBIDDEN, detail="write forbidden")
    page = services.get_page_by_path(db, path)
    if page is None:
        raise HTTPException(status.HTTP_404_NOT_FOUND, detail="page not found")
    tag_list = [t.strip() for t in tags.split(",") if t.strip()]
    if action == "preview":
        return templates.TemplateResponse(
            "edit.html",
            _ctx(
                request,
                user,
                mode="edit",
                path=new_path,
                title=title,
                body_md=body_md,
                tags=tags,
                preview_html=render_markdown(body_md),
                error=None,
            ),
        )
    try:
        page = services.update_page(
            db,
            page,
            PageUpdate(title=title, body_md=body_md, tags=tag_list, path=new_path),
            user,  # type: ignore[arg-type]
        )
    except HTTPException as exc:
        return templates.TemplateResponse(
            "edit.html",
            _ctx(
                request,
                user,
                mode="edit",
                path=new_path,
                title=title,
                body_md=body_md,
                tags=tags,
                preview_html=render_markdown(body_md),
                error=str(exc.detail),
            ),
            status_code=exc.status_code,
        )
    return RedirectResponse(f"/w/{page.path}", status_code=status.HTTP_303_SEE_OTHER)


@router.post("/pages/delete/{path:path}")
def delete_page_web(
    path: str,
    db: Session = Depends(get_db),
    user: User | None = Depends(get_current_user_optional),
):
    if not services.user_can_write(user):
        raise HTTPException(status.HTTP_403_FORBIDDEN, detail="write forbidden")
    page = services.get_page_by_path(db, path)
    if page is None:
        raise HTTPException(status.HTTP_404_NOT_FOUND, detail="page not found")
    services.delete_page(db, page, user)  # type: ignore[arg-type]
    return RedirectResponse("/", status_code=status.HTTP_303_SEE_OTHER)


@router.get("/export")
def export_web(
    db: Session = Depends(get_db),
    user: User | None = Depends(get_current_user_optional),
):
    if not services.user_can_export(user):
        raise HTTPException(status.HTTP_403_FORBIDDEN, detail="export forbidden")
    filename, payload = services.export_pages_zip(db, user)  # type: ignore[arg-type]
    return Response(
        content=payload,
        media_type="application/zip",
        headers={"Content-Disposition": f'attachment; filename="{filename}"'},
    )


@router.get("/w/{path:path}", response_class=HTMLResponse)
def view_page(
    path: str,
    request: Request,
    db: Session = Depends(get_db),
    user: User | None = Depends(get_current_user_optional),
):
    request.state.db = db
    page = services.get_page_by_path(db, path)
    if page is None or not services.user_can_read(user, page):
        raise HTTPException(status.HTTP_404_NOT_FOUND, detail="page not found")
    return templates.TemplateResponse(
        "page.html",
        _ctx(request, user, page=page, body_html=render_markdown(page.body_md)),
    )
