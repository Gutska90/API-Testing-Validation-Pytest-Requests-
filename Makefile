.PHONY: help install test test-html test-verbose test-mock clean lint format run-all view-report

# Default target
help:
	@echo "QA API Testing - Makefile Commands"
	@echo "=================================="
	@echo "make install      - Install dependencies"
	@echo "make test         - Run all tests (uses real API)"
	@echo "make test-mock    - Run all tests with mock API (recommended)"
	@echo "make test-html    - Run tests and generate HTML report"
	@echo "make test-verbose - Run tests with verbose output"
	@echo "make view-report  - View formatted test report summary"
	@echo "make clean        - Clean generated files and cache"
	@echo "make lint         - Run linting checks"
	@echo "make format       - Format code (if formatter configured)"
	@echo "make run-all      - Run all tests with HTML report"

# Install dependencies
install:
	pip install -r requirements.txt

# Run all tests (uses real API - may fail if API is blocked)
test:
	python3 -m pytest tests/ -v

# Run all tests with mock API (recommended - always works)
test-mock:
	USE_MOCK_API=1 python3 -m pytest tests/ -v

# Run tests with HTML report
test-html:
	mkdir -p reports
	python3 -m pytest tests/ -v --html=reports/report.html --self-contained-html --json-report --json-report-file=reports/report.json
	@echo "HTML report generated at reports/report.html"
	@echo "JSON report generated at reports/report.json"

# Run tests with verbose output
test-verbose:
	python3 -m pytest tests/ -vv -s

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

# View test report
view-report:
	python3 scripts/view_report.py

# Run all tests with HTML report (convenience command)
run-all: test-html

