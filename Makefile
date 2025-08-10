.PHONY: run compose-up compose-down test lint

run:
	python -m app.main

compose-up:
	docker-compose up --build -d

compose-down:
	docker-compose down

test:
	pytest tests/ -v

lint:
	black .
	flake8 .
