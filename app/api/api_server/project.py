from fastapi import HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.crud.project import project_crud
from app.schemas.project import ProjectCreate, ProjectUpdate


class ProjectService:

    async def get_projects(
        self,
        *,
        session: AsyncSession,
        user_id: int,
    ):
        return await project_crud.get_by_owner(
            db=session,
            owner_id=user_id,
        )

    async def get_project(
        self,
        *,
        session: AsyncSession,
        project_id: int,
        user_id: int,
    ):
        project = await project_crud.get_by_id_and_owner(
            db=session,
            project_id=project_id,
            owner_id=user_id,
        )

        if not project:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Проект не найден",
            )

        return project

    async def create_project(
        self,
        *,
        session: AsyncSession,
        user_id: int,
        data: ProjectCreate,
    ):
        return await project_crud.create(
            db=session,
            data={
                **data.model_dump(),
                "owner_id": user_id,
            },
        )

    async def update_project(
        self,
        *,
        session: AsyncSession,
        project_id: int,
        user_id: int,
        data: ProjectUpdate,
    ):
        project = await self.get_project(
            session=session,
            project_id=project_id,
            user_id=user_id,
        )

        update_data = data.model_dump(
            exclude_unset=True,
            exclude_none=True,
        )

        if update_data:
            return await project_crud.update(
                db=session,
                db_obj=project,
                data=update_data,
            )

        return project

    async def delete_project(
        self,
        *,
        session: AsyncSession,
        project_id: int,
        user_id: int,
    ):
        project = await self.get_project(
            session=session,
            project_id=project_id,
            user_id=user_id,
        )

        await project_crud.delete(
            db=session,
            db_obj=project,
        )


project_service = ProjectService()
