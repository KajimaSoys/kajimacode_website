#!/bin/bash
set -e

# Migrations are created in development and committed to the repository,
# the container only applies them
python manage.py migrate --noinput
python manage.py collectstatic --noinput

# Runs as root up to here: the project directory is bind-mounted from the host,
# so the folders the app writes to are handed over to the unprivileged user
mkdir -p /app/media /app/static /app/kajimasoys_portfolio/cache
chown -R app:app /app/media /app/static /app/kajimasoys_portfolio/cache

export HOME=/home/app
exec setpriv --reuid=app --regid=app --init-groups \
    gunicorn kajimasoys_portfolio.wsgi:application --bind 0.0.0.0:8000
