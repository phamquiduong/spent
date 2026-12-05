FROM python:3.15-slim
COPY --from=docker.io/astral/uv:latest /uv /uvx /bin/

ENV PYTHONUNBUFFERED=1

COPY pyproject.toml uv.lock ./
RUN uv sync --frozen --no-dev --no-install-project --no-cache

WORKDIR /src
COPY /src /src

CMD ["uv", "run", "celery", "-A", "main", "worker", "-l", "INFO"]
