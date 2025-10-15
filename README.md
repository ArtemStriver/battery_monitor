# Battery Monitor — тестовое задание

Стек: FastAPI, SQLAlchemy, PostgreSQL, Alembic, Docker

## Быстрый старт (docker-compose)

1. Клонируй репозиторий

2. Создай `.env` на основе `.env-example`

```bash
    cat .env-example > .env
```

3. Запусти сервисы:

```bash
    docker-compose up --build
```

4. После старта:
- API: http://localhost:8000
- OpenAPI / Swagger: http://localhost:8000/docs
- UI: http://localhost:8000/frontend


## Запуск приложения на локальной машине (Python 3.13)

1. Клонируй репозиторий

2. Создай `.env` на основе `.env-example`, при необходимости, внеси изменения для подключения к PostgreSQL

```bash
    cat .env-example > .env
```

3. Создай виртуальное окружение и установи пакеты:

```bash
    python3 -m venv .venv
    source .venv/bin/activate 
```
```bash
    pip install -r requirements.txt
```

4. Настрой миграций (при необходимости):

```bash
    alembic init alembic
```
```bash
    alembic revision --autogenerate -m "initial"
```

5. Обнови миграции:

```bash
    alembic upgrade head
```
6. Запусти сервер:

```bash
    uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload 
```

7. После старта:
- API: http://localhost:8000
- OpenAPI / Swagger: http://localhost:8000/docs
- UI: http://localhost:8000/frontend


