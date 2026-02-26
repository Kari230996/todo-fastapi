# Project Management API

REST API для управления проектами и задачами.

## Стек

* FastAPI
* PostgreSQL
* SQLAlchemy (Async)
* Alembic
* FastAPI Users (JWT auth)
* Docker / Docker Compose

---

# Функциональность

### Аутентификация

* Регистрация пользователя
* Авторизация по JWT
* Защищённые эндпойнты

### Проекты

* Создание проекта
* Получение списка проектов пользователя
* Обновление проекта
* Удаление проекта

### Задачи

* Создание задачи внутри проекта
* Получение задач проекта
* Получение выполненных задач
* Обновление задачи
* Удаление задачи
* Завершение задачи через отдельный endpoint

---

# Запуск проекта

## 1 Подготовка

Создайте файл `.env` в корне проекта.

Пример:

```env
POSTGRES_USER=postgres
POSTGRES_PASSWORD=postgres
POSTGRES_DB=app
POSTGRES_HOST=db
POSTGRES_PORT=5432

SECRET=supersecretkeythatismorethan32byteslong
```

---

## 2️ Запуск через Docker

```bash
cd infra
docker compose --env-file ../.env up -d --build
```

После запуска API будет доступен:

```
http://localhost:8000
```

Swagger документация:

```
http://localhost:8000/docs
```

---

# Работа с миграциями (Alembic)

## Создание миграции

```bash
cd infra
docker compose --env-file ../.env exec app \
alembic revision --autogenerate -m "initial"
```

## Применение миграций

```bash
cd infra
docker compose --env-file ../.env exec app \
alembic upgrade head
```

---

# Авторизация

1. Зарегистрируйтесь:

```
POST /auth/register
```

2. Авторизуйтесь:

```
POST /auth/jwt/login
```

3. Используйте полученный access_token:

```
Authorization: Bearer <token>
```

---

# Архитектура

Проект разделён на слои:

* `api` — эндпойнты
* `service` — бизнес-логика
* `crud` — работа с БД
* `models` — SQLAlchemy модели
* `schemas` — Pydantic схемы

---

# Примеры эндпойнтов

### Создание проекта

```
POST /api/projects/
```

### Создание задачи

```
POST /api/projects/{project_id}/tasks/
```

### Завершение задачи

```
PATCH /api/projects/{project_id}/tasks/{task_id}/complete
```

---

# Остановка контейнеров

```bash
cd infra
docker compose down
```

---

# Полная пересборка

```bash
cd infra
docker compose down -v
docker compose --env-file ../.env up -d --build
```

---

