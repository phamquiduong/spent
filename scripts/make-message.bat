@echo off

cd docker

docker compose exec django uv run python manage.py makemessages -l vi --no-wrap --no-location
docker compose exec django uv run python manage.py makemessages -l en --no-wrap --no-location
docker compose exec django uv run python manage.py makemessages -l ja --no-wrap --no-location
