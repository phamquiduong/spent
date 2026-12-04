@echo off

cd docker

docker compose exec django uv run python manage.py makemessages -l vi
docker compose exec django uv run python manage.py makemessages -l en
docker compose exec django uv run python manage.py makemessages -l ja
