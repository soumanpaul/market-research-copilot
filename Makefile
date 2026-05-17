"""Makefile for Market Research Copilot development."""

.PHONY: help install install-dev test lint format clean run mcp-server

help:
	@echo "Market Research Copilot - Development Commands"
	@echo "=============================================="
	@echo "make install       - Install production dependencies"
	@echo "make install-dev   - Install development dependencies"
	@echo "make test          - Run tests"
	@echo "make lint          - Run code linting"
	@echo "make format        - Format code with black"
	@echo "make clean         - Clean up build artifacts"
	@echo "make run           - Run the copilot"
	@echo "make mcp-server    - Run the MCP server"

install:
	pip install -r requirements.txt

install-dev:
	pip install -e ".[dev]"

test:
	pytest tests/ -v

lint:
	ruff check src/ mcp/ tests/

format:
	black src/ mcp/ tests/ --line-length=100

type-check:
	mypy src/ mcp/

clean:
	find . -type d -name __pycache__ -exec rm -rf {} + 2>/dev/null || true
	find . -type f -name "*.pyc" -delete
	rm -rf build/ dist/ *.egg-info
	rm -rf .pytest_cache .mypy_cache .ruff_cache

run:
	python -m src.main

mcp-server:
	python -m mcp.server

dev:
	make install-dev
	make format
	make lint
	make test
