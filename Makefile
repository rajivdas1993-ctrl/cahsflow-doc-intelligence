# Makefile for common development tasks

.PHONY: help install dev lint test format clean run docker-build docker-run

help:
	@echo "Financial Document Intelligence - Development Commands"
	@echo ""
	@echo "install       - Install dependencies"
	@echo "dev           - Install development dependencies"
	@echo "lint          - Run code quality checks"
	@echo "format        - Format code with black and isort"
	@echo "test          - Run unit tests"
	@echo "clean         - Remove build artifacts"
	@echo "run           - Run the application"
	@echo "docker-build  - Build Docker image"
	@echo "docker-run    - Run Docker container"

install:
	pip install -r requirements.txt

dev:
	pip install -r requirements.txt
	pip install pytest pytest-cov pytest-mock black flake8 isort pylint

lint:
	black --check .
	isort --check-only .
	flake8 . --count --select=E9,F63,F7,F82 --show-source
	pylint main.py --fail-under=8.0 || true

format:
	black .
	isort .

test:
	pytest tests/ -v --cov=. --cov-report=html

clean:
	find . -type d -name __pycache__ -exec rm -rf {} + 2>/dev/null || true
	find . -type f -name "*.pyc" -delete
	rm -rf build/ dist/ *.egg-info/
	rm -rf .coverage htmlcov/

run:
	python main.py

docker-build:
	docker build -t financial-doc-intelligence:latest .

docker-run:
	docker run --env-file .env -v $(PWD)/output:/app/output financial-doc-intelligence:latest

.DEFAULT_GOAL := help
