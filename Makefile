.PHONY: install test test-type1 test-type2 test-type3 format lint help

# Default target
help:
	@echo "Available commands:"
	@echo "  make install     - Install all dependencies"
	@echo "  make test        - Run all tests"
	@echo "  make test-type1  - Run Type 1 DSA tests only"
	@echo "  make test-type2  - Run Type 2 Complete-the-code tests"
	@echo "  make test-type3  - Run Type 3 End-to-end task tests"
	@echo "  make format      - Format code with black"
	@echo "  make lint        - Run linting checks"
	@echo "  make coverage    - Run tests with coverage report"

# Install dependencies
install:
	pip install -r requirements.txt
	pip install -r requirements-dev.txt

# Run all tests
test:
	pytest tests/ -v

# Run specific test types
test-type1:
	pytest tests/test_type1_dsa/ -v

test-type2:
	pytest tests/test_type2_complete/ -v

test-type3:
	pytest tests/test_type3_tasks/ -v

# Format code
format:
	black problems/ tests/
	isort problems/ tests/

# Lint code
lint:
	flake8 problems/ tests/
	mypy problems/

# Coverage
coverage:
	pytest --cov=problems --cov-report=html --cov-report=term-missing

# Clean
clean:
	find . -type d -name __pycache__ -exec rm -rf {} +
	find . -type f -name "*.pyc" -delete
	rm -rf .pytest_cache htmlcov .coverage
