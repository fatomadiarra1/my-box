# Roadmap

Le dépôt actuel est le **squelette (Phase 0)** : structure, DI, auth JWT/RBAC,
CRUD messages minimal, IA en fallback heuristique, Docker, CI/CD, docs.

## Phase 1 — Cœur fonctionnel
- Pièces jointes (photo, vidéo, doc, audio, PDF) via Firebase Storage.
- Niveaux de confidentialité, priorité, mode anonyme (UI mobile complète).
- Messagerie sécurisée RH ↔ salarié (conversations, statuts).
- Notifications (push FCM, email, interne).

## Phase 2 — Intelligence artificielle
- Intégration OpenAI réelle : analyse de sentiment, classification, thèmes.
- Rapport hebdomadaire automatique (résumé exécutif, risques, recommandations).
- Génération PDF + envoi email aux dirigeants + notification managers.

## Phase 3 — Analytics & administration
- Dashboard RH complet : heatmap, filtres avancés, exports PDF/Excel/CSV.
- Statistiques par service, département, manager, site, ancienneté.
- Panneau d'administration : utilisateurs, services, permissions, logs, IA.

## Phase 4 — Durcissement
- MFA, SSO Google/Microsoft, chiffrement AES des champs sensibles.
- Rate limiting, audit logs complets, monitoring.
- Déploiement production (registry Docker, HTTPS, sauvegardes).
