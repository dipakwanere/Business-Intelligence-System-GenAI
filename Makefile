.PHONY: help install run lint format test clean all

help:
	@echo "Available commands:"
	@echo "  make install      Install dependencies"
	@echo "  make run          Run FastAPI app locally"
	@echo "  make lint         Run linter (ruff)"
	@echo "  make format       Format code (black)"
	@echo "  make test         Run tests"
	@echo "  make clean        Clean cache and temp files"

install:
	python -m pip install --upgrade pip
	pip install -e .
	pip install -r requirements.txt

run:
	uvicorn intelli_ai.api.app:app --host 0.0.0.0 --port 8000 --reload

lint:
	ruff check src tests

format:
	black src tests

test:
	pytest tests -v

# train:
# 	python src/train.py

# docker-build:
# 	docker build -t business-intelligence-genai:latest .

# docker-run:
# 	docker run --rm -p 8000:8000 business-intelligence-genai:latest

clean:
	rm -rf __pycache__ .pytest_cache .ruff_cache

all: install lint format test
