from fastapi import HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.crud.task import task_crud
from app.crud.project import project_crud
from app.models.task import Task
from app.models.project import Project
from app.models.user import User
from app.schemas.task import TaskCreate, TaskUpdate


class TaskService:

    async def _get_project_or_404(
        self,
        db: AsyncSession,
        project_id: int,
        user: User,
    ) -> Project:

        project = await project_crud.get_by_id_and_owner(
            db, project_id,
            owner_id=user.id
        )

        if not project:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Проект не найден",
            )

        return project

    def _check_task_belongs_to_project(
        self,
        task: Task,
        project_id: int,
    ) -> None:
        if task.project_id != project_id:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Задача не найдена в этом проекте",
            )

    async def _get_task_or_404(
        self,
        db: AsyncSession,
        project_id: int,
        task_id: int,
        user: User,
    ) -> Task:

        # проверяем проект
        await self._get_project_or_404(db, project_id, user)

        task = await task_crud.get_by_id(db, task_id)

        if not task:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Задача не найдена",
            )

        self._check_task_belongs_to_project(task, project_id)

        return task

    async def get(
        self,
        db: AsyncSession,
        project_id: int,
        task_id: int,
        user: User,
    ) -> Task:

        return await self._get_task_or_404(
            db,
            project_id,
            task_id,
            user,
        )

    async def get_by_project(
        self,
        db: AsyncSession,
        project_id: int,
        user: User,
    ):

        await self._get_project_or_404(db, project_id, user)

        return await task_crud.get_by_project(db, project_id)



    async def create(
        self,
        db: AsyncSession,
        project_id: int,
        data: TaskCreate,
        user: User,
    ) -> Task:

        await self._get_project_or_404(db, project_id, user)

        task_data = data.model_dump()
        task_data["project_id"] = project_id

        return await task_crud.create(db, task_data)

    async def update(
        self,
        db: AsyncSession,
        project_id: int,
        task_id: int,
        data: TaskUpdate,
        user: User,
    ) -> Task:

        task = await self._get_task_or_404(
            db,
            project_id,
            task_id,
            user,
        )

        update_data = data.model_dump(exclude_unset=True)

        if "is_completed" in update_data:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Используй эндпойнт /complete",
            )

        return await task_crud.update(db, task, update_data)

    async def delete(
        self,
        db: AsyncSession,
        project_id: int,
        task_id: int,
        user: User,
    ) -> None:

        task = await self._get_task_or_404(
            db,
            project_id,
            task_id,
            user,
        )

        await task_crud.delete(db, task)


    async def get_completed(
        self,
        db: AsyncSession,
        project_id: int,
        user: User,
    ):

        await self._get_project_or_404(db, project_id, user)

        return await task_crud.get_completed(db, project_id)

        
    async def complete(
        self,
        db: AsyncSession,
        project_id: int,
        task_id: int,
        user: User,
    ) -> Task:

        task = await self._get_task_or_404(
            db,
            project_id,
            task_id,
            user,
        )

        if task.is_completed:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Задача уже выполнена",
            )

        return await task_crud.mark_completed(db, task)


task_service = TaskService()
