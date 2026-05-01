# DIT Library

Système de gestion de bibliothèque universitaire en architecture microservices.

## Services

| Service | Framework | Port | Rôle |
|---|---|---|---|
| `users` | Django REST Framework | 8001 | Authentification, gestion des utilisateurs |
| `books` | Litestar + Piccolo | 8002 | Catalogue des livres, images via MinIO |
| `loans` | Litestar + Piccolo | 8003 | Gestion des emprunts |
| `recommendation` | FastAPI | 8004 | Recommandations ML (DVC pipeline) |
| `frontend` | TanStack Start (Bun) | 3000 | Interface utilisateur |

## Prérequis

- [Docker](https://www.docker.com/) + Docker Compose
- [Bun](https://bun.sh/) (frontend en dev local uniquement)
- [Python 3.13](https://www.python.org/) (pipeline ML uniquement)

## Démarrage rapide

```bash
# 1. Cloner le repo
git clone https://github.com/lumeida-tech/dit-library.git
cd dit-library

# 2. Créer le fichier d'environnement
cp .env.example .env
# Remplir les valeurs sensibles dans .env

# 3. Lancer en mode développement (hot reload)
make dev

# 4. Lancer en mode production (build)
make prod
```

## Variables d'environnement

Copier `.env.example` en `.env` et renseigner les champs vides :

| Variable | Description |
|---|---|
| `USERS_SECRET_KEY` | Clé JWT partagée entre tous les services |
| `USERS_POSTGRES_PASSWORD` | Mot de passe DB users |
| `USERS_ADMIN_EMAIL` | Email du superutilisateur créé au démarrage |
| `USERS_ADMIN_PASSWORD` | Mot de passe du superutilisateur |
| `BOOKS_POSTGRES_PASSWORD` | Mot de passe DB books |
| `LOANS_POSTGRES_PASSWORD` | Mot de passe DB loans |
| `MINIO_ACCESS_KEY` | Clé d'accès MinIO |
| `MINIO_SECRET_KEY` | Clé secrète MinIO |

> **Important** : `USERS_SECRET_KEY` doit être identique pour tous les services — ils partagent la même clé pour valider les JWT.

## Architecture

```
dit-library/
├── compose.yml               # Orchestration Docker (profils dev/prod)
├── Makefile
├── ml/                       # Pipeline ML — lancé localement par le data scientist
│   ├── preprocess.py
│   ├── train.py
│   ├── evaluate.py
│   ├── dvc.yaml              # Pipeline DVC : preprocess → train → evaluate
│   └── params.yaml
└── services/
    ├── users/                # Django REST Framework
    ├── books/                # Litestar + Piccolo + MinIO
    ├── loans/                # Litestar + Piccolo
    ├── recommendation/       # FastAPI (lit le modèle depuis ml/models/)
    └── frontend/             # TanStack Start
```

## Authentification

Le service `users` émet deux cookies HTTP-only à la connexion :

| Cookie | Durée | Usage |
|---|---|---|
| `access_token` | 1 jour | JWT lu par books, loans, recommendation |
| `refresh_token` | 7 jours | Renouvellement via `POST /api/auth/refresh` |

Tous les services valident le JWT avec la même `SECRET_KEY` — aucun appel inter-service n'est nécessaire pour l'authentification.

## Documentation API

La documentation de chaque service est protégée par Basic Auth :

- **Login** : `dit-library` / `libraryM2@2026`

| Service | URL |
|---|---|
| users | http://localhost:8001/docs/ |
| books | http://localhost:8002/docs |
| loans | http://localhost:8003/docs |
| recommendation | http://localhost:8004/docs |

Interface : **Scalar** (users : ReDoc).

## Profils Docker Compose

```bash
make dev    # Profil dev  : hot reload, volumes montés
make prod   # Profil prod : images buildées, mode production
make down   # Arrête tous les containers
make logs   # Logs en temps réel
make ps     # État des services
```

### Différences dev / prod

| | dev | prod |
|---|---|---|
| users | `runserver` | `gunicorn` |
| books / loans | `litestar run --reload` | `gunicorn + uvicorn worker` |
| recommendation | `uvicorn --reload` | `uvicorn --workers 2` |
| frontend | `vite dev` | build statique |

## Pipeline ML (DVC)

Le pipeline tourne **localement** — il produit le modèle dans `ml/models/` qui est monté en lecture dans le container `recommendation-api`.

```bash
cd ml
pip install -r requirements.txt

# Initialiser DVC (une seule fois)
dvc init

# Lancer le pipeline complet
dvc repro

# Voir les métriques
dvc metrics show
```

**Étapes du pipeline :**

```
preprocess → train → evaluate
```

1. `preprocess.py` — récupère les données de loans et books, construit la matrice user-book → `data/processed/matrix.csv`
2. `train.py` — entraîne le modèle → `models/recommender.pkl`
3. `evaluate.py` — calcule les métriques → `metrics/scores.json`

## Outils

| Outil | URL | Usage |
|---|---|---|
| Adminer | http://localhost:8080 | Interface DB (toutes les bases) |
| MinIO Console | http://localhost:9001 | Gestion des fichiers stockés |

## Format des erreurs

Tous les services retournent le même format pour les erreurs :

```json
{ "message": "Description de l'erreur" }
```
