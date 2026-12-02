@echo off

cd docker

docker compose down django

docker compose up django --build -d
