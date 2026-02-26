from typing import List

from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.auth.fastapi_users import fastapi_users
from app.core.dep import get_db
from app.schemas.task import (
    TaskCreate,
    TaskUpdate,
    TaskRead,
)
from app.api.api_server.task import task_service
from app.models.user import User


router = APIRouter()

current_user = fastapi_users.current_user()


@router.get(
    "/completed",
    response_model=List[TaskRead],
)
async def get_completed_tasks(
    project_id: int,
    db: AsyncSession = Depends(get_db),
    user: User = Depends(current_user),
):
    return await task_service.get_completed(
        db=db,
        project_id=project_id,
        user=user,
    )

@router.get(
    "/{task_id}",
    response_model=TaskRead,
)
async def get_task(
    project_id: int,
    task_id: int,
    db: AsyncSession = Depends(get_db),
    user: User = Depends(current_user),
):
    return await task_service.get(
        db=db,
        project_id=project_id,
        task_id=task_id,
        user=user,
    )


@router.get(
    "/",
    response_model=List[TaskRead],
)
async def get_tasks_by_project(
    project_id: int,
    db: AsyncSession = Depends(get_db),
    user: User = Depends(current_user),
):
    return await task_service.get_by_project(
        db=db,
        project_id=project_id,
        user=user,
    )





@router.post(
    "/",
    response_model=TaskRead,
    status_code=201,
)
async def create_task(
    project_id: int,
    data: TaskCreate,
    db: AsyncSession = Depends(get_db),
    user: User = Depends(current_user),
):
    return await task_service.create(
        db=db,
        project_id=project_id,
        data=data,
        user=user,
    )


@router.patch(
    "/{task_id}",
    response_model=TaskRead,
)
async def update_task(
    project_id: int,
    task_id: int,
    data: TaskUpdate,
    db: AsyncSession = Depends(get_db),
    user: User = Depends(current_user),
):
    return await task_service.update(
        db=db,
        project_id=project_id,
        task_id=task_id,
        data=data,
        user=user,
    )


@router.delete(
    "/{task_id}",
    status_code=204,
)
async def delete_task(
    project_id: int,
    task_id: int,
    db: AsyncSession = Depends(get_db),
    user: User = Depends(current_user),
):
    await task_service.delete(
        db=db,
        project_id=project_id,
        task_id=task_id,
        user=user,
    )
    return None


@router.patch(
    "/{task_id}/complete",
    response_model=TaskRead,
)
async def complete_task(
    project_id: int,
    task_id: int,
    db: AsyncSession = Depends(get_db),
    user: User = Depends(current_user),
):
    return await task_service.complete(
        db=db,
        project_id=project_id,
        task_id=task_id,
        user=user,
    )
