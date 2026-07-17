# My Box — Backend (FastAPI)

Employee listening platform API, built with **hexagonal architecture**
(ports & adapters) so the domain stays independent from frameworks and I/O.

## Layers

```
app/
├── domain/          # Entities, enums, repository ports (no framework imports)
├── application/     # Use cases / services orchestrating the domain
├── infrastructure/  # Adapters: SQLAlchemy models & repositories, DB session
├── api/             # FastAPI delivery layer: routers, schemas, dependencies
├── workers/         # Celery app + background tasks (weekly AI report)
└── core/            # Config (pydantic-settings) and security (JWT, hashing)
```

## Features scaffolded

- JWT auth (access + refresh) with bcrypt password hashing
- RBAC via `require_roles(...)` dependency and a `Role` enum
- Employee messages (complaint, idea, incident, ...) CRUD
- AI service skeleton (sentiment + weekly summary) with offline heuristic fallback
- Alembic migrations, Celery/Redis wiring, Swagger docs at `/docs`

## Local development

```bash
python -m venv .venv && source .venv/bin/activate
pip install -e ".[dev]"
cp .env.example .env
uvicorn app.main:app --reload
```

API docs: http://localhost:8000/docs

## Quality

```bash
ruff check app tests      # lint
pytest -q                 # tests (run without a database, in-memory repos)
```

## Migrations

```bash
alembic revision --autogenerate -m "message"
alembic upgrade head
```
