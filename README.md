## Install Python and Dependencies

> Install Python UV: https://docs.astral.sh/uv/getting-started/installation/
>
> ```bash
> uv sync
> ```

<br>

## Run Docker compose

> Install Docker Desktop: https://www.docker.com/products/docker-desktop/
>
> ```powershell
> .\scripts\run.bat
> ```

<br>

## Deploying

> Clone docker compose production file
>
> ```bash
> curl -L -o docker-compose.yml "https://raw.githubusercontent.com/phamquiduong/spent/refs/heads/release/docker/docker-compose.prod.yml"
> ```

> Setup `.env` file from [.env.example](https://github.com/phamquiduong/spent/blob/main/docker/.env.example) file

> Run PostgreSQL and Redis
>
> ```bash
> docker compose --profile database up -d
> ```

> Pull and run Django, Nginx and Worker
>
> ```bash
> docker compose --profile backend --profile worker up -d --pull always
> ```

> Run tunnel
>
> ```bash
> docker compose --profile tunnel up -d
> ```

> Run migrate
>
> ```bash
> docker compose exec django uv run python manage.py migrate
> ```

> After .env file, re-run the Django service
>
> ```bash
> docker compose up django -d
> ```
