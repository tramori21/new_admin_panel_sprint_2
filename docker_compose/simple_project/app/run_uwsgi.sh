#!/bin/sh
set -eu

echo "Waiting for Postgres at ${DB_HOST}:${DB_PORT}..."
until nc -z "$DB_HOST" "$DB_PORT"; do
  sleep 1
done
echo "Postgres is up."

echo "Apply migrations"
python manage.py migrate --noinput --fake-initial

echo "Collect static"
python manage.py collectstatic --noinput

echo "Start uWSGI"
uwsgi --ini uwsgi/uwsgi.ini
