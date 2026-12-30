# Makefile: one short command per job, the same for Jack and CI. Run `make` alone to list them.
# It starts small on purpose: each card adds its own part, so a listed command always works.
# Recipe lines start with a real tab.

.PHONY: help dev dev-backend dev-frontend services migrate admin down \
	check check-tools check-backend lint-backend types-backend layers-backend test-backend \
	check-frontend install-frontend lint-frontend format-frontend types-frontend test-frontend build-frontend \
	test fmt hooks
.DEFAULT_GOAL := help

help: ## list the commands
	@grep -E '^[a-z0-9-]+:.*## ' $(MAKEFILE_LIST) | awk 'BEGIN {FS = ":.*## "} {printf "  make %-15s %s\n", $$1, $$2}'

COMPOSE := docker compose -f compose.dev.yml

# The containers first, then Django and Next.js side by side in this terminal. Ctrl+C stops those two.
# --wait: go on when the containers answer, not when they have only been started.
dev: ## start everything at http://localhost:8090
	$(COMPOSE) up -d --wait
	$(MAKE) --no-print-directory -j2 dev-backend dev-frontend

# 0.0.0.0 in both: Caddy comes from its container, over Docker's network, not from this laptop's own address.
# So on plain Ubuntu, others on the same Wi-Fi can open these two ports: work on a network you trust.
dev-backend:
	$(UV_RUN) python manage.py runserver 0.0.0.0:8001

# On 127.0.0.1, Next.js would also send the Swahili home page to itself forever.
dev-frontend: install-frontend
	cd frontend && pnpm dev --hostname 0.0.0.0 --port 3001

services: ## start only the database and Redis
	$(COMPOSE) up -d --wait postgres redis

migrate: services ## bring the database's tables up to date
	$(UV_RUN) python manage.py migrate

admin: services ## make an account that may open /admin/
	$(UV_RUN) python manage.py createsuperuser

# Never `down -v` here: that deletes the database too.
down: ## stop the containers; the data stays
	$(COMPOSE) down

# CI runs these three parts too, each as a job of its own (.github/workflows/ci.yml).
# The parts don't depend on each other: `make -j4 -O check` runs them side by side and keeps their output apart.
check: check-tools check-backend check-frontend ## run every check; it must pass before any PR

check-tools: ## only the guard, the message checks, the plan and the docs
	python3 -m unittest discover -s .claude/hooks
	python3 -m unittest discover -s scripts
	python3 scripts/check_docs.py

check-backend: lint-backend types-backend layers-backend test-backend ## only the backend: lint, types, layers and tests

# --locked: stop when uv.lock no longer matches pyproject.toml, instead of quietly changing it.
# A .env, when there is one, moves the ports for Django as it does for Compose.
UV_RUN := cd backend && uv run --locked $(if $(wildcard .env),--env-file ../.env)

lint-backend:
	$(UV_RUN) ruff check .
	$(UV_RUN) ruff format --check .

types-backend:
	$(UV_RUN) mypy

# ADR-0002: no app imports from a layer above it. The layers are listed in backend/pyproject.toml.
layers-backend:
	$(UV_RUN) lint-imports

# The tests use the real database and Redis, so they start them first. Already running? That takes a second.
test-backend: services
	$(UV_RUN) pytest

check-frontend: lint-frontend format-frontend types-frontend test-frontend build-frontend ## only the frontend: lint, layout, types, tests and build

# --frozen-lockfile: stop when pnpm-lock.yaml no longer matches package.json, instead of quietly changing it.
install-frontend:
	cd frontend && pnpm install --frozen-lockfile

lint-frontend: install-frontend
	cd frontend && pnpm lint

format-frontend: install-frontend
	cd frontend && pnpm format:check

types-frontend: install-frontend
	cd frontend && pnpm typecheck

test-frontend: install-frontend
	cd frontend && pnpm test

# After the types, never beside them: both write to frontend/.next.
build-frontend: types-frontend
	cd frontend && pnpm build

test: test-backend test-frontend ## run the tests

# --exit-zero: a mistake that ruff can't fix is listed, but doesn't stop the layout from being fixed.
fmt: install-frontend ## fix the layout of the code, and the mistakes a tool can fix safely
	$(UV_RUN) ruff check --fix --exit-zero .
	$(UV_RUN) ruff format .
	cd frontend && pnpm format

# chmod: unzipping on Windows can drop the "may run" mark, and git then skips a hook with only a warning.
# commit.cleanup=strip: git drops `#` lines from every message, so it stores what the check read.
hooks: ## check each commit message (once per clone)
	chmod +x .githooks/commit-msg
	git config core.hooksPath .githooks
	git config commit.cleanup strip
	@echo "Done: every commit in this clone now needs a type and a Why: line."
