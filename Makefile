# Makefile for Interview Practice Project

.PHONY: help install test test-fast test-coverage test-parallel clean lint format type-check

# Default target
help:
	@echo "Interview Practice Project - Available Commands"
	@echo "=============================================="
	@echo ""
	@echo "Setup:"
	@echo "  make install        - Install dependencies"
	@echo "  make install-dev    - Install dev dependencies"
	@echo ""
	@echo "Testing:"
	@echo "  make test           - Run all tests"
	@echo "  make test-fast      - Run fast tests only"
	@echo "  make test-coverage  - Run with coverage report"
	@echo "  make test-parallel  - Run tests in parallel"
	@echo "  make test-easy      - Run easy problems"
	@echo "  make test-medium    - Run medium problems"
	@echo "  make test-watch     - Run tests in watch mode"
	@echo ""
	@echo "Allure Reports:"
	@echo "  make test-allure    - Run tests and generate Allure report"
	@echo "  make allure-serve   - Generate and serve Allure report"
	@echo "  make allure-report  - Generate Allure report from results"
	@echo ""
	@echo "Code Quality:"
	@echo "  make lint           - Run linters"
	@echo "  make format         - Format code"
	@echo "  make type-check     - Run type checker"
	@echo ""
	@echo "Cleanup:"
	@echo "  make clean          - Remove test artifacts"
	@echo "  make clean-all      - Remove all generated files"

# Installation
install:
	pip install -r requirements.txt

install-dev:
	pip install -r requirements.txt
	pip install black flake8 isort mypy pytest-watch

# Testing
test:
	pytest -v

test-fast:
	pytest -m "not slow" -v

test-coverage:
	pytest --cov=problems --cov=data_structures \
	       --cov-report=html --cov-report=term-missing

test-parallel:
	pytest -n auto -v

test-easy:
	pytest -m easy -v

test-medium:
	pytest -m medium -v

test-watch:
	pytest-watch -- -v

# Allure Reporting
test-allure:
	pytest --alluredir=allure-results
	allure generate allure-results -o allure-report --clean

allure-serve:
	pytest --alluredir=allure-results
	allure serve allure-results

allure-report:
	allure generate allure-results -o allure-report --clean

# Code Quality
lint:
	flake8 problems data_structures tests
	black --check problems data_structures tests
	isort --check-only problems data_structures tests

format:
	black problems data_structures tests
	isort problems data_structures tests

type-check:
	mypy problems data_structures --ignore-missing-imports

# Cleanup
clean:
	rm -rf .pytest_cache htmlcov .coverage coverage.xml allure-results allure-report
	find . -type d -name __pycache__ -exec rm -rf {} + 2>/dev/null || true
	find . -type f -name "*.pyc" -delete

clean-all: clean
	rm -rf venv .mypy_cache .tox dist build *.egg-info
