# My Box — Plateforme d'écoute intelligente des salariés

> Communiquez avec votre entreprise de manière simple, confidentielle et
> sécurisée. My Box collecte les messages des salariés (réclamations, idées,
> alertes...) et les analyse avec l'IA pour améliorer le climat social.

⚠️ **État : squelette (Phase 0).** Ce dépôt fournit une fondation Enterprise
propre, modulaire et testée. Les fonctionnalités métier sont ajoutées par
phases (voir [docs/ROADMAP.md](docs/ROADMAP.md)).

## Monorepo

| Dossier      | Stack                                                        | Rôle |
|--------------|--------------------------------------------------------------|------|
| `backend/`   | Python, FastAPI, SQLAlchemy, Alembic, Celery, Redis          | API REST, auth JWT/RBAC, IA |
| `dashboard/` | Next.js, TypeScript, TailwindCSS, shadcn-style UI, Recharts  | Dashboard RH premium |
| `mobile/`    | Flutter, Riverpod, GoRouter, Material 3                      | App salarié (Android/iOS) |
| `infra/`     | Nginx, Docker Compose                                        | Reverse proxy & orchestration |
| `docs/`      | Markdown                                                      | Architecture, sécurité, déploiement |

## Démarrage rapide (Docker)

```bash
cp backend/.env.example backend/.env   # ajustez SECRET_KEY, OPENAI_API_KEY...
docker compose up --build
```

- Dashboard : http://localhost:3000
- API + Swagger : http://localhost:8000/docs
- Via Nginx : http://localhost

## Développement par package

Voir les README dédiés : [`backend/`](backend/README.md),
[`dashboard/`](dashboard/README.md), [`mobile/`](mobile/README.md).

## Documentation

- [Architecture](docs/ARCHITECTURE.md)
- [Sécurité](docs/SECURITY.md)
- [Déploiement](docs/DEPLOYMENT.md)
- [Roadmap](docs/ROADMAP.md)

## Rôles (RBAC)

`employee`, `manager`, `hr`, `executive`, `super_admin`, `auditor`.
