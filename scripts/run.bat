@echo off

cd docker

if not exist .env (
    echo [INFO] Creating environment configuration...
    copy .env.example .env
    echo.
)

echo [INFO] Starting database services...
docker compose --profile database up -d
echo.

echo [INFO] Stopping existing application services...
docker compose --profile backend --profile worker down
echo.

echo [INFO] Building and starting application services...
docker compose --profile backend --profile worker up --build -d
echo.

echo [INFO] Applying database migrations...
docker compose exec django uv run python manage.py migrate
echo.

echo [INFO] Collecting static files...
docker compose exec django uv run python manage.py collectstatic --noinput
echo.

echo [SUCCESS] Deployment completed successfully.
