from typing import List, Optional

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.project import Project


class CRUDProject:

    async def create(
        self,
        db: AsyncSession,
        data: dict
    ) -> Project:
        project = Project(**data)
        db.add(project)
        await db.commit()
        await db.refresh(project)
        return project

    async def get_by_owner(
        self,
        db: AsyncSession,
        owner_id: int
    ) -> List[Project]:
        result = await db.execute(
            select(Project).where(Project.owner_id == owner_id)
        )
        return result.scalars().all()

    async def get_by_id_and_owner(
        self,
        db: AsyncSession,
        project_id: int,
        owner_id: int
    ) -> Optional[Project]:
        result = await db.execute(
            select(Project).where(
                Project.id == project_id,
                Project.owner_id == owner_id
            )
        )
        return result.scalar_one_or_none()

    async def update(
        self,
        db: AsyncSession,
        db_obj: Project,
        data: dict
    ) -> Project:
        for field, value in data.items():
            if value is not None:
                setattr(db_obj, field, value)

        await db.commit()
        await db.refresh(db_obj)
        return db_obj

    async def delete(
        self,
        db: AsyncSession,
        db_obj: Project
    ) -> None:
        await db.delete(db_obj)
        await db.commit()


project_crud = CRUDProject()
