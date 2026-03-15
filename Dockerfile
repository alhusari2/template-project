FROM python:3.12

ARG DOCKER_PORTS
ARG DOCKER_WORKER_COUNT
ENV DOCKER_PORTS=${DOCKER_PORTS}
ENV DOCKER_WORKER_COUNT=${DOCKER_WORKER_COUNT}

WORKDIR /app

# Install uv
COPY --from=ghcr.io/astral-sh/uv:latest /uv /uvx /bin/

# Copy dependency files
COPY pyproject.toml uv.lock* ./

# Install dependencies using uv sync
RUN uv sync --frozen --no-dev --no-install-project

COPY ./ /app/

HEALTHCHECK --interval=30s --timeout=10s --start-period=5s --retries=3 \
  CMD curl --fail http://localhost:${DOCKER_PORTS}/ || exit 1  

CMD ["/bin/sh", "-c", "uv run gunicorn -w ${DOCKER_WORKER_COUNT} -k uvicorn.workers.UvicornWorker main:app --bind 0.0.0.0:${DOCKER_PORTS}"]