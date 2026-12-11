from fastapi import APIRouter

from app.api import auth, export, pages, search

api_router = APIRouter(prefix="/api")
api_router.include_router(auth.router, tags=["auth"])
api_router.include_router(pages.router, tags=["pages"])
api_router.include_router(search.router, tags=["search"])
api_router.include_router(export.router, tags=["export"])
