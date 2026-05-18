.PHONY: help install dev test lint format clean docker-build docker-up docker-down seed

help:
	@echo "Available commands: install dev test lint format clean docker-build docker-up docker-down seed"

install:
	pip install -r requirements.txt

dev:
	uvicorn app.main:app --reload --host 0.0.0.0 --port 8000

test:
	pytest tests/ --cov=app --cov-report=html

lint:
	flake8 app tests

format:
	black app tests
	isort app tests

clean:
	find . -type d -name __pycache__ -exec rm -rf {} +
	find . -type f -name "*.pyc" -delete
	rm -rf .pytest_cache .coverage htmlcov

docker-build:
	docker-compose -f docker/docker-compose.yml build

docker-up:
	docker-compose -f docker/docker-compose.yml up

docker-down:
	docker-compose -f docker/docker-compose.yml down

seed:
	python scripts/seed_db.py
