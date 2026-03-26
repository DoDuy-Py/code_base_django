"""
Makefile for common development tasks.
Usage: make <target>
"""

.PHONY: help
help:
	@echo "Available targets:"
	@echo "  make install       - Install dependencies"
	@echo "  make migrate       - Run database migrations"
	@echo "  make superuser     - Create superuser"
	@echo "  make runserver     - Run development server"
	@echo "  make test          - Run tests"
	@echo "  make test-cov      - Run tests with coverage"
	@echo "  make black         - Format code with black"
	@echo "  make flake8        - Check code style"
	@echo "  make celery        - Run celery worker"
	@echo "  make clean         - Clean temporary files"

.PHONY: install
install:
	pip install -r requirements.txt

.PHONY: migrate
migrate:
	python manage.py migrate

.PHONY: makemigrations
makemigrations:
	python manage.py makemigrations

.PHONY: superuser
superuser:
	python manage.py createsuperuser

.PHONY: runserver
runserver:
	python manage.py runserver

.PHONY: test
test:
	pytest

.PHONY: test-cov
test-cov:
	pytest --cov=src --cov-report=html

.PHONY: black
black:
	black src/ tests/

.PHONY: flake8
flake8:
	flake8 src/ tests/

.PHONY: format
format: black flake8

.PHONY: celery
celery:
	celery -A src.config worker -l info

.PHONY: celery-beat
celery-beat:
	celery -A src.config beat -l info

.PHONY: clean
clean:
	find . -type f -name '*.pyc' -delete
	find . -type d -name '__pycache__' -delete
	find . -type d -name '.pytest_cache' -delete
	find . -type d -name '.coverage' -delete
	find . -type d -name 'htmlcov' -delete

.PHONY: db-reset
db-reset:
	rm -f db.sqlite3
	python manage.py migrate
	python manage.py createsuperuser
