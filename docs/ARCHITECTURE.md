# Architecture

My Box is a monorepo with three deliverables sharing one REST contract.

```
                 ┌────────────────────┐
   Salariés ───► │  Mobile (Flutter)  │
                 └─────────┬──────────┘
                           │  HTTPS / JSON
                 ┌─────────▼──────────┐        ┌───────────────┐
   RH / Admin ─► │  Dashboard (Next)  │ ─────► │  Nginx (proxy)│
                 └─────────┬──────────┘        └───────┬───────┘
                           │                           │
                 ┌─────────▼───────────────────────────▼───────┐
                 │            Backend (FastAPI)                 │
                 │  api → application → domain ← infrastructure │
                 └───┬───────────────┬───────────────┬─────────┘
                     │               │               │
              ┌──────▼─────┐  ┌──────▼─────┐  ┌───────▼──────┐
              │ PostgreSQL │  │ Redis/Celery│ │  OpenAI API  │
              └────────────┘  └────────────┘  └──────────────┘
```

## Backend — Hexagonal (Ports & Adapters)

- **domain/** — pure business model: entities (`User`, `Message`), enums,
  and repository *ports* (abstract interfaces). No framework imports.
- **application/** — use cases (`AuthService`, `MessageService`,
  `AIReportService`) orchestrating the domain via ports.
- **infrastructure/** — adapters implementing the ports: SQLAlchemy models &
  repositories, DB session. Swappable (an in-memory adapter powers tests).
- **api/** — FastAPI delivery layer: routers, Pydantic schemas, DI wiring,
  auth & RBAC dependencies.
- **workers/** — Celery app and the weekly AI report task.

The dependency rule points inward: `api` and `infrastructure` depend on
`application`/`domain`, never the reverse.

## Mobile — Clean Architecture + MVVM

`presentation` (widgets + Riverpod view-models) → `domain` (repository
contracts) → `data` (Dio implementations). GoRouter handles navigation; DI is
provided by Riverpod providers.

## Dashboard — Next.js App Router

Server components by default, client components for interactivity (charts,
forms). A thin typed API client (`src/lib/api.ts`) talks to the backend.
