from fastapi import Depends
from fastapi_users.db import SQLAlchemyUserDatabase
from sqlalchemy.orm import Session

from app.models.user import User
from app.core.dep import get_db


def get_user_db(db: Session = Depends(get_db)):
    yield SQLAlchemyUserDatabase(db, User)
