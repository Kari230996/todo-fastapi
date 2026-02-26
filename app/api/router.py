from fastapi import APIRouter

from app.api.endpoints import (
    project_router,
)

api_router = APIRouter(prefix="/api")

api_router.include_router(
    project_router,
    prefix="/projects",
    tags=["Проекты"]
)
