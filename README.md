# IoT Garden

IoT Garden is a plug-and-play smart garden kit backed by a hosted Django dashboard. The first milestone establishes the backend foundation: Django, Postgres, Redis, app structure, Django admin, and an example Nginx deployment config.

## Milestone 1 foundation

This repo currently includes:

- Django project configuration in `config/`.
- Initial Django apps: `accounts`, `devices`, `sensors`, `actuators`, and `dashboard`.
- Postgres configuration through `DATABASE_URL`.
- Redis cache configuration through `REDIS_URL`.
- A placeholder dashboard landing page and Django admin route.
- `docker-compose.yml` for local Postgres and Redis.
- Example Nginx site config in `deploy/nginx/iot-garden.conf`.

## Local setup

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
docker compose up -d postgres redis
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver 0.0.0.0:8000
```

Open the dashboard at <http://localhost:8000/> and Django admin at <http://localhost:8000/admin/>.

## Environment variables

| Variable | Purpose |
| --- | --- |
| `DJANGO_SECRET_KEY` | Secret key used by Django. Set a strong unique value in production. |
| `DJANGO_DEBUG` | Enables Django debug mode when set to `True`. Keep `False` in production. |
| `DJANGO_ALLOWED_HOSTS` | Comma-separated hostnames allowed to serve the app. |
| `DATABASE_URL` | Postgres connection string. |
| `REDIS_URL` | Redis connection string for caching and future Channels work. |
| `DJANGO_CSRF_TRUSTED_ORIGINS` | Comma-separated trusted HTTPS origins for production forms/admin. |

## Deployment notes

1. Create a production `.env` with the real domain, secret key, Postgres URL, and Redis URL.
2. Install dependencies in a virtual environment on the Dell host.
3. Run `python manage.py migrate` and `python manage.py collectstatic`.
4. Run Gunicorn on a local port, for example:

   ```bash
   gunicorn config.wsgi:application --bind 127.0.0.1:8001
   ```

5. Copy or symlink `deploy/nginx/iot-garden.conf` into Nginx `sites-available`, update the domain/path values, enable it, and reload Nginx.
