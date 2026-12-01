.PHONY: help install-web install-backend dev-backend test-backend lint-backend fmt-backend docker-up docker-down

help:
	@echo "Assessment Design Platform — development commands"
	@echo "  make install-backend   Install Python dependencies"
	@echo "  make install-web       Install frontend dependencies"
	@echo "  make dev-backend       Run API locally"
	@echo "  make test-backend      Run backend tests"
	@echo "  make lint-backend      Ruff check"
	@echo "  make docker-up         Start Docker Compose stack"
	@echo "  make docker-down       Stop Docker Compose stack"

install-backend:
	cd backend && pip install -e ".[dev]"

install-web:
	cd apps/web && npm ci

dev-backend:
	cd backend && uvicorn assessment_platform.main:app --reload --host 0.0.0.0 --port 8000 --app-dir src

test-backend:
	cd backend && pytest

lint-backend:
	cd backend && ruff check src tests

fmt-backend:
	cd backend && ruff format src tests

docker-up:
	docker compose up -d postgres redis

docker-down:
	docker compose down