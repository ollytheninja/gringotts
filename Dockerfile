FROM python:3.15-alpine AS base

ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1
ENV PIP_DISABLE_PIP_VERSION_CHECK=1
ENV PATH="/app/.venv/bin:$PATH"

RUN mkdir /app
WORKDIR /app

COPY --from=ghcr.io/astral-sh/uv:0.14.0 /uv /uvx /bin/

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
FROM node:26-alpine AS tailwind

WORKDIR /app

COPY package.json .
COPY yarn.lock .

# Node images no longer bundle Yarn
RUN npm install --global yarn@1.22.22 && yarn install --frozen-lockfile

COPY templates templates
COPY */templates/* templates
COPY tailwind.config.js tailwind.input.css ./

RUN yarn run tailwindcss -i tailwind.input.css -o tailwind.css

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

COPY --from=litestream/litestream:0.5.21 /usr/local/bin/litestream /usr/local/bin/litestream
COPY litestream.yml /etc/litestream.yml
ENV SQLITE_PATH=/database/db.sqlite3
CMD ["/app/scripts/entrypoint_litestream.sh"]
