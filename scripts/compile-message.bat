@echo off

cd docker

docker compose exec django uv run python manage.py compilemessages

docker compose restart django
