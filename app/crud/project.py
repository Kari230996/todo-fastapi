from sqlalchemy.orm import Session

from app.models.project import Project


class CRUDProject:
    def create(self, db: Session, data: dict) -> Project:
        project = Project(**data)
        db.add(project)
        db.commit()
        db.refresh(project)
        return project

    def get_by_owner(self, db: Session, owner_id: int):
        return db.query(Project).filter(Project.owner_id == owner_id).all()

    def get_by_id(self, db: Session, project_id: int):
        return db.query(Project).filter(Project.id == project_id).first()

    def update(self, db: Session, db_obj: Project, data: dict):
        for field, value in data.items():
            if value is not None:
                setattr(db_obj, field, value)
        db.commit()
        db.refresh(db_obj)
        return db_obj

    def delete(self, db: Session, db_obj: Project):
        db.delete(db_obj)
        db.commit()


project_crud = CRUDProject(Project)
