#!/bin/sh
set -e

echo "Menunggu database..."
python manage.py wait_for_db

echo "Menjalankan migrasi database..."
python manage.py migrate --noinput

echo "Menjalankan seeder content..."
python manage.py seed_content

echo "Menjalankan content service di port 8001..."
exec python manage.py runserver 0.0.0.0:8001
