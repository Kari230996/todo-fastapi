from fastapi import APIRouter, Depends, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.api.api_server.project import project_service
from app.core.dep import get_db
from app.schemas.project import (
    ProjectCreate,
    ProjectRead,
    ProjectUpdate
)
from app.auth.fastapi_users import fastapi_users
from app.models.user import User


router = APIRouter()

current_user = fastapi_users.current_user()


@router.get(
    "/",
    response_model=list[ProjectRead],
)
async def get_projects(
    db: AsyncSession = Depends(get_db),
    user: User = Depends(current_user),
):
    return await project_service.get_projects(
        session=db,
        user_id=user.id,
    )


@router.get(
    "/{project_id}",
    response_model=ProjectRead,
)
async def get_project(
    project_id: int,
    db: AsyncSession = Depends(get_db),
    user: User = Depends(current_user),
):
    return await project_service.get_project(
        session=db,
        project_id=project_id,
        user_id=user.id,
    )


@router.post(
    "/",
    response_model=ProjectRead,
    status_code=status.HTTP_201_CREATED,
)
async def create_project(
    data: ProjectCreate,
    db: AsyncSession = Depends(get_db),
    user: User = Depends(current_user),
):
    return await project_service.create_project(
        session=db,
        user_id=user.id,
        data=data,
    )


@router.patch(
    "/{project_id}",
    response_model=ProjectRead,
)
async def update_project(
    project_id: int,
    data: ProjectUpdate,
    db: AsyncSession = Depends(get_db),
    user: User = Depends(current_user),
):
    return await project_service.update_project(
        session=db,
        project_id=project_id,
        user_id=user.id,
        data=data,
    )


@router.delete(
    "/{project_id}",
    status_code=status.HTTP_204_NO_CONTENT,
)
async def delete_project(
    project_id: int,
    db: AsyncSession = Depends(get_db),
    user: User = Depends(current_user),
):
    await project_service.delete_project(
        session=db,
        project_id=project_id,
        user_id=user.id,
    )
