from fastapi import Depends
from fastapi_users import BaseUserManager, IntegerIDMixin
from app.models.user import User
from app.auth.db import get_user_db
from app.core.settings import settings


class UserManager(IntegerIDMixin, BaseUserManager[User, int]):
    reset_password_token_secret = settings.SECRET_KEY
    verification_token_secret = settings.SECRET_KEY


def get_user_manager(user_db=Depends(get_user_db)):
    yield UserManager(user_db)
