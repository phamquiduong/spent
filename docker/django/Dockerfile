FROM python:3.15-slim

# Set environment variable to ensure Python output is not buffered
ENV PYTHONUNBUFFERED=1

# Copy uv binary from the uv image
COPY --from=docker.io/astral/uv:latest /uv /uvx /bin/

# Expose port for the application
EXPOSE 8000

# Install i18n support tools
RUN apt-get update \
    && apt-get install -y --no-install-recommends gettext \
    && rm -rf /var/lib/apt/lists/*

# Install Python package
COPY web/pyproject.toml web/uv.lock ./
RUN uv sync --frozen --no-dev --no-install-project --no-cache

# Copy source code
WORKDIR /src
COPY web/src /src

# Run the application using Gunicorn
CMD ["uv", "run", "gunicorn", "main.wsgi:application", "--bind", "0.0.0.0:8000"]
