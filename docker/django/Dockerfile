FROM python:3.15-slim
COPY --from=docker.io/astral/uv:latest /uv /uvx /bin/

ENV PYTHONUNBUFFERED=1

RUN apt-get update \
    && apt-get install -y --no-install-recommends gettext \
    && rm -rf /var/lib/apt/lists/*

COPY pyproject.toml uv.lock ./
RUN uv sync --frozen --no-dev --no-install-project --no-cache

WORKDIR /src
COPY /src /src

EXPOSE 8000

CMD ["uv", "run", "gunicorn", "main.asgi:application", "--worker-class", "asgi", "--bind", "0.0.0.0:8000"]
