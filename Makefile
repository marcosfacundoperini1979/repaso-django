.PHONY: help install run migrate test lint format clean

help: ## Show this help message
	@echo "Available commands:"
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | awk 'BEGIN {FS = ":.*?## "}; {printf "  \033[36m%-15s\033[0m %s\n", $$1, $$2}'

install: ## Install dependencies and setup virtual environment
	python -m venv venv
	source venv/bin/activate && pip install -r requirements.txt

run: ## Run Django development server
	python manage.py runserver

migrate: ## Apply database migrations
	python manage.py migrate

makemigrations: ## Create new migrations
	python manage.py makemigrations

test: ## Run tests
	python manage.py test

lint: ## Run code linter (flake8)
	flake8 . --exclude=venv,*/migrations/*

format: ## Format code with black and isort
	black . --exclude=venv
	isort . --skip=venv

clean: ## Clean up cache files and build artifacts
	find . -type d -name __pycache__ -exec rm -rf {} +
	find . -type f -name "*.pyc" -delete
	find . -type f -name "*.pyo" -delete
	find . -type d -name "*.egg-info" -exec rm -rf {} +
	rm -rf build/ dist/ .pytest_cache/ .coverage htmlcov/

createsuperuser: ## Create Django superuser
	python manage.py createsuperuser

shell: ## Open Django shell
	python manage.py shell

dbshell: ## Open database shell
	python manage.py dbshell
