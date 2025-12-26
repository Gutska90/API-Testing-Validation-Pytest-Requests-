.PHONY: help install test test-html test-verbose clean lint format run-all

# Default target
help:
	@echo "QA API Testing - Makefile Commands"
	@echo "=================================="
	@echo "make install      - Install dependencies"
	@echo "make test         - Run all tests"
	@echo "make test-html    - Run tests and generate HTML report"
	@echo "make test-verbose - Run tests with verbose output"
	@echo "make clean        - Clean generated files and cache"
	@echo "make lint         - Run linting checks"
	@echo "make format       - Format code (if formatter configured)"
	@echo "make run-all      - Run all tests with HTML report"

# Install dependencies
install:
	pip install -r requirements.txt

# Run all tests
test:
	pytest tests/ -v

# Run tests with HTML report
test-html:
	mkdir -p reports
	pytest tests/ -v --html=reports/report.html --self-contained-html
	@echo "HTML report generated at reports/report.html"

# Run tests with verbose output
test-verbose:
	pytest tests/ -vv -s

# Clean generated files
clean:
	rm -rf __pycache__/
	rm -rf .pytest_cache/
	rm -rf reports/*.html
	rm -rf reports/*.xml
	rm -rf reports/*.json
	find . -type d -name "*.egg-info" -exec rm -rf {} +
	find . -type f -name "*.pyc" -delete
	find . -type f -name "*.pyo" -delete

# Lint code (placeholder - add your preferred linter)
lint:
	@echo "Linting not configured. Consider adding flake8, pylint, or black."

# Format code (placeholder - add your preferred formatter)
format:
	@echo "Formatter not configured. Consider adding black or autopep8."

# Run all tests with HTML report (convenience command)
run-all: test-html

