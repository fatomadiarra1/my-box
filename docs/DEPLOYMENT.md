# Déploiement

## Local / staging (Docker Compose)

```bash
cp backend/.env.example backend/.env
docker compose up --build
```

Services : `db` (PostgreSQL), `redis`, `api` (FastAPI), `worker` (Celery),
`dashboard` (Next.js), `nginx` (reverse proxy sur le port 80).

## Migrations de base de données

```bash
docker compose exec api alembic upgrade head
```

## Production avec HTTPS (Nginx + certbot)

1. Pointez un domaine vers le serveur.
2. Ajoutez un service `certbot` ou terminez TLS via un load-balancer managé.
3. Dans `infra/nginx/nginx.conf`, ajoutez un bloc `listen 443 ssl;` avec les
   certificats (`ssl_certificate`, `ssl_certificate_key`) et une redirection
   80 → 443.
4. Renseignez les secrets de production (`SECRET_KEY`, `OPENAI_API_KEY`,
   identifiants DB) via le gestionnaire de secrets de votre plateforme.

## CI/CD

Trois workflows GitHub Actions (`.github/workflows/`) s'exécutent par package
sur push / pull request :

- `backend.yml` — ruff + pytest
- `dashboard.yml` — eslint + build Next.js
- `mobile.yml` — flutter analyze + flutter test

Étape suivante (Roadmap) : build et push des images Docker vers un registry,
puis déploiement automatisé.
