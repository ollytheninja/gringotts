FROM python:3.13-alpine AS base

ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1
ENV PIP_DISABLE_PIP_VERSION_CHECK=1
ENV PATH="/app/.venv/bin:$PATH"

RUN mkdir /app
WORKDIR /app

COPY --from=ghcr.io/astral-sh/uv:latest /uv /uvx /bin/

#RUN apk update && \
#    apk --update add  \
#    gcc  \
#    libgcc  \
#    curl

FROM base AS builder

# Install dependencies
RUN --mount=type=bind,source=uv.lock,target=uv.lock \
    --mount=type=bind,source=pyproject.toml,target=pyproject.toml \
    uv sync --frozen --no-install-project --no-editable --no-cache --no-group dev
# Caching can be added with
#--mount=type=cache,target=/root/.cache/uv

FROM builder AS builder-dev

RUN --mount=type=bind,source=uv.lock,target=uv.lock \
    --mount=type=bind,source=pyproject.toml,target=pyproject.toml \
    uv sync --frozen --no-install-project --no-editable --no-cache


# Build Tailwind CSS
FROM node:latest AS tailwind

WORKDIR /app

COPY package.json .
COPY yarn.lock .

RUN yarn install

COPY templates templates
COPY */templates/* templates
COPY tailwind.config.js .

RUN yarn run tailwind build -o tailwind.css

FROM base AS dev

COPY --from=builder-dev /app/.venv /app/.venv
COPY --from=tailwind /app/tailwind.css /app/static/tailwind.css
COPY . .

FROM base AS runner

COPY . .
COPY --from=builder --chown=app:app /app/.venv /app/.venv
COPY --from=tailwind /app/tailwind.css /app/static/tailwind.css

RUN mkdir /app/prom

RUN /app/scripts/collectstatic.sh

CMD ["/app/scripts/entrypoint.sh"]

FROM runner AS litestream

COPY --from=litestream/litestream:0.3.13 /usr/local/bin/litestream /usr/local/bin/litestream
COPY litestream.yml /etc/litestream.yml
ENV SQLITE_PATH=/database/db.sqlite3
CMD ["/app/scripts/entrypoint_litestream.sh"]
