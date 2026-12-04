@echo off

cd docker

docker compose down django

docker compose up django --build -d

docker compose exec django uv run python manage.py migrate

docker compose exec django uv run python manage.py collectstatic --noinput
