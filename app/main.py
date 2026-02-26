from fastapi import FastAPI
from app.auth.fastapi_users import fastapi_users, auth_backend
from app.schemas.user import UserRead, UserCreate, UserUpdate
from app.api.router import api_router

app = FastAPI(title="Todo-FastAPI")

app.include_router(
    fastapi_users.get_auth_router(auth_backend),
    prefix="/auth/jwt",
    tags=["Авторизация"],
)

app.include_router(
    fastapi_users.get_register_router(UserRead, UserCreate),
    prefix="/auth",
    tags=["Регистрация"],
)

app.include_router(
    fastapi_users.get_users_router(UserRead, UserUpdate),
    prefix="/users",
    tags=["Пользователи"],
)

app.include_router(api_router)
