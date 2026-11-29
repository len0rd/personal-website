# ---- base: python + locked site dependencies ---------------------------------
FROM python:3.13-slim-bookworm AS base

COPY --from=ghcr.io/astral-sh/uv:0.13.0 /uv /uvx /bin/

# git needed for some package deps
RUN apt-get update \
    && apt-get install -y --no-install-recommends git \
    && rm -rf /var/lib/apt/lists/*

# install the venv outside the source tree so a bind-mounted /website
# (devcontainer) doesn't hide it
ENV UV_PROJECT_ENVIRONMENT=/opt/venv \
    UV_COMPILE_BYTECODE=1 \
    UV_LINK_MODE=copy \
    PATH="/opt/venv/bin:$PATH"

WORKDIR /website
COPY pyproject.toml uv.lock ./
RUN --mount=type=cache,target=/root/.cache/uv \
    uv sync --locked --no-dev --no-install-project

# ---- dev: adds sphinx-autobuild (used by .devcontainer) ----------------------
FROM base AS dev
RUN --mount=type=cache,target=/root/.cache/uv \
    uv sync --locked --no-install-project
EXPOSE 8090

# ---- build: render the static site -------------------------------------------
FROM base AS build
COPY . .
RUN ablog build

# ---- prod: serve only the rendered html --------------------------------------
FROM python:3.13-slim-bookworm AS prod
COPY --from=build /website/_website /website
EXPOSE 8090
CMD [ "python", "-m", "http.server", "--directory", "/website", "8090" ]
