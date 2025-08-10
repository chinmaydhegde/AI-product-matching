.PHONY: setup lint format test compose-up compose-down seed index e2e

setup: ; pre-commit install
lint: ; flake8
format: ; isort . && black .
test: ; pytest -q
compose-up: ; docker compose up -d
compose-down: ; docker compose down -v
seed: ; python scripts/seed.py
index: ; curl -s -X POST http://localhost:8080/index | cat
e2e: ; python scripts/e2e_demo.py
