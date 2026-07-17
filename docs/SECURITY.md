# Sécurité

My Box est conçu selon une approche *security by design*, alignée sur l'OWASP
Top 10.

## Authentification & autorisation

- **JWT** access token (courte durée) + **refresh token** (longue durée).
- Mots de passe hachés avec **bcrypt** (`passlib`).
- **RBAC** : rôles `employee`, `manager`, `hr`, `executive`, `super_admin`,
  `auditor`, appliqués via la dépendance `require_roles(...)`.
- MFA et connexions Google/Microsoft : prévus (voir Roadmap).

## Protection des données

- Validation serveur systématique via **Pydantic**.
- SQL Injection : requêtes paramétrées via **SQLAlchemy** (jamais de SQL brut).
- XSS : React/Next échappent le rendu par défaut ; en-têtes `X-Content-Type-Options`,
  `X-Frame-Options`, `Referrer-Policy` ajoutés côté Nginx.
- CSRF : API stateless basée sur des tokens `Authorization: Bearer`.
- Chiffrement AES des champs sensibles : à implémenter dans la couche
  infrastructure (voir Roadmap).

## Réseau & exploitation

- HTTPS terminé par Nginx (certbot en production, cf. DEPLOYMENT.md).
- Rate limiting : à activer au niveau Nginx / middleware (Roadmap).
- Audit logs & journalisation structurée : table `audit_logs` prévue.
- Secrets fournis exclusivement par variables d'environnement (`.env`),
  jamais commités.

## Checklist avant production

- [ ] `SECRET_KEY` fort et unique (≥ 32 octets aléatoires).
- [ ] `DEBUG=false`, `ENVIRONMENT=production`.
- [ ] CORS restreint aux domaines réels.
- [ ] Sauvegardes PostgreSQL planifiées.
- [ ] Monitoring / alerting configuré.
