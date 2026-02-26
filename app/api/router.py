from fastapi import APIRouter

from app.api.endpoints import (
    project_router,
    task_router,
)

api_router = APIRouter(prefix="/api")

api_router.include_router(
    project_router,
    prefix="/projects",
    tags=["Проекты"]
)

api_router.include_router(
    task_router,
    prefix="/projects/{project_id}/tasks",
    tags=["Задачи"]
)
