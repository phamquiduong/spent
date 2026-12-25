FROM python:3.15-slim

# Set environment variable to ensure Python output is not buffered
ENV PYTHONUNBUFFERED=1

# Copy uv binary from the uv image
COPY --from=docker.io/astral/uv:latest /uv /uvx /bin/

# Install Python package
COPY migration/pyproject.toml migration/uv.lock ./
RUN uv sync --frozen --no-dev --no-install-project --no-cache

# Copy source code
WORKDIR /src
COPY /migration/alembic.ini /src/alembic.ini
COPY /migration/alembic /src/alembic

# Run migrate
CMD ["uv", "run", "alembic", "upgrade", "head"]
