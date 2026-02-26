from typing import List, Optional

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.task import Task


class CRUDTask:

    async def create(
        self,
        db: AsyncSession,
        data: dict
    ) -> Task:
        task = Task(**data)
        db.add(task)
        await db.commit()
        await db.refresh(task)
        return task

    async def get_by_id(
        self,
        db: AsyncSession,
        task_id: int
    ) -> Optional[Task]:
        result = await db.execute(
            select(Task).where(Task.id == task_id)
        )
        return result.scalar_one_or_none()

    async def get_by_project(
        self,
        db: AsyncSession,
        project_id: int
    ) -> List[Task]:
        result = await db.execute(
            select(Task).where(Task.project_id == project_id)
        )
        return result.scalars().all()

    async def get_completed(
        self,
        db: AsyncSession,
        project_id: int
    ) -> List[Task]:
        result = await db.execute(
            select(Task).where(
                Task.project_id == project_id,
                Task.is_completed.is_(True),
            )
        )
        return result.scalars().all()

    async def update(
        self,
        db: AsyncSession,
        db_obj: Task,
        data: dict
    ) -> Task:
        for field, value in data.items():
            if value is not None:
                setattr(db_obj, field, value)

        await db.commit()
        await db.refresh(db_obj)
        return db_obj

    async def delete(
        self,
        db: AsyncSession,
        db_obj: Task
    ) -> None:
        await db.delete(db_obj)
        await db.commit()

    async def mark_completed(
        self,
        db: AsyncSession,
        db_obj: Task
    ) -> Task:
        db_obj.is_completed = True
        await db.commit()
        await db.refresh(db_obj)
        return db_obj


task_crud = CRUDTask()
