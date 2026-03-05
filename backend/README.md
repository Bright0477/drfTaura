Backend (Django + DRF) for AzonAgent

Stack
- Python 3.12+
- Django 5
- Django REST Framework
- PostgreSQL
- Redis (cache + Celery broker)
- Celery + Celery Beat
- JWT Auth via SimpleJWT
- django-filter
- django-cors-headers

Quick start (Docker)
1) Copy .env.example to .env and adjust values.
2) Build and start:
   docker compose up --build -d
3) Run initial migrations and create superuser:
   docker compose exec web python manage.py migrate
   docker compose exec web python manage.py createsuperuser
4) Open API root: http://localhost:8000/api/
5) Obtain JWT tokens:
   POST http://localhost:8000/api/auth/jwt/create/ {"email":"...","password":"..."}

Local (without Docker)
- Ensure PostgreSQL and Redis are running and env vars set (see .env.example)
- Create venv and install requirements:
  python -m venv .venv && . .venv/Scripts/activate
  pip install -r requirements.txt
- migrate and run:
  python manage.py migrate
  python manage.py runserver 0.0.0.0:8000
- start celery workers:
  celery -A config worker -l info
  celery -A config beat -l info

Project layout
backend/
  config/         # Django project settings
  core/           # Example app (Users/Books) with DRF endpoints
  requirements.txt
  manage.py
  docker-compose.yml
  Dockerfile
  .env.example

Key endpoints
- /api/auth/jwt/create/ (SimpleJWT)
- /api/auth/jwt/refresh/
- /api/books/ (CRUD with filtering + pagination)
- /api/books/{id}/
- /api/ping/ (health)

Celery example
- Periodic task logs number of books and caches the count in Redis.
