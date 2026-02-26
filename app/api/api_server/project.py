from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from app.crud.project import project_crud
from app.schemas.project import ProjectCreate, ProjectUpdate


class ProjectService:

    def get_projects(
        self,
        *,
        session: Session,
        user_id: int,
    ):
        return project_crud.get_by_owner(
            db=session,
            owner_id=user_id,
        )

    def get_project(
        self,
        *,
        session: Session,
        project_id: int,
        user_id: int,
    ):
        project = project_crud.get_by_id(
            db=session,
            project_id=project_id,
        )

        if not project or project.owner_id != user_id:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Проект не найден",
            )

        return project

    def create_project(
        self,
        *,
        session: Session,
        user_id: int,
        data: ProjectCreate,
    ):
        return project_crud.create(
            db=session,
            data={
                **data.model_dump(),
                "owner_id": user_id,
            },
        )

    def update_project(
        self,
        *,
        session: Session,
        project_id: int,
        user_id: int,
        data: ProjectUpdate,
    ):
        project = self.get_project(
            session=session,
            project_id=project_id,
            user_id=user_id,
        )

        update_data = data.model_dump(
            exclude_unset=True,
            exclude_none=True,
        )

        if update_data:
            return project_crud.update(
                db=session,
                db_obj=project,
                data=update_data,
            )

        return project

    def delete_project(
        self,
        *,
        session: Session,
        project_id: int,
        user_id: int,
    ):
        project = self.get_project(
            session=session,
            project_id=project_id,
            user_id=user_id,
        )

        project_crud.delete(
            db=session,
            db_obj=project,
        )


project_service = ProjectService()
