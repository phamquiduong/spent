FROM python:3.15-slim

# Set environment variable to ensure Python output is not buffered
ENV PYTHONUNBUFFERED=1

# Copy uv binary from the uv image
COPY --from=docker.io/astral/uv:latest /uv /uvx /bin/

# Install Python package
COPY web/pyproject.toml web/uv.lock ./
RUN uv sync --frozen --no-dev --no-install-project --no-cache

# Copy source code
WORKDIR /src
COPY web/src /src

# Run Celery worker
CMD ["uv", "run", "celery", "-A", "main", "worker", "-l", "INFO"]
