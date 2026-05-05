#!/bin/sh
set -e

until mysqladmin ping -h "$DATABASE_HOST" -P "$DATABASE_PORT" -u "$DATABASE_USER" -p"$DATABASE_PASSWORD" --ssl=0 --silent; do
  echo "Waiting for database..."
  sleep 2
done

python manage.py migrate --noinput
python manage.py collectstatic --noinput
python manage.py seed_data || true

exec "$@"
