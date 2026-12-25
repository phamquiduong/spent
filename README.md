## Install Python and Dependencies

> Install Python UV: https://docs.astral.sh/uv/getting-started/installation/
>
> ```bash
> uv sync
> ```

<br>

## Run Docker compose

> Install Docker Desktop: https://www.docker.com/products/docker-desktop/

> Change directory to docker folder
>
> ```bash
> cd docker
> ```

> Setup `.env` file from [.env.example](https://github.com/phamquiduong/spent/blob/main/docker/.env.example) file

> Run PostgreSQL and Redis
>
> ```bash
> docker compose up postgresql redis -d
> ```

> Run Django web, Celery worker and Nginx
>
> ```bash
> docker compose up django celery nginx --build -d
> ```

> Migrate
>
> ```bash
> docker compose run --rm alembic uv run alembic upgrade head
> docker compose exec django uv run python manage.py migrate
> ```

> Collect static
>
> ```bash
> docker compose exec django uv run --no-sync python manage.py collectstatic --noinput
> ```

> Create migration
>
> ```
> alembic revision -m "create user table"
> ```
