.PHONY: help install download build query server clean

help:
	@echo "RAG LangChain Makefile"
	@echo ""
	@echo "Available targets:"
	@echo "  install     - Install dependencies"
	@echo "  download    - Download research papers"
	@echo "  build       - Build vector store"
	@echo "  query       - Run interactive query mode"
	@echo "  server      - Start FastAPI server"
	@echo "  clean       - Clean generated files"
	@echo "  tutorial    - Show quick start tutorial"
	@echo ""

install:
	@echo "Installing dependencies..."
	pip install -r requirements.txt

download:
	@echo "Downloading research papers..."
	cd data_source/generative_ai && python download.py

build:
	@echo "Building vector store..."
	python -m src.rag.offline_rag

build-faiss:
	@echo "Building FAISS vector store..."
	python -m src.rag.offline_rag --vector-store faiss

query:
	@echo "Starting interactive query mode..."
	python -m src.rag.main

query-single:
	@echo "Single query mode..."
	@read -p "Enter your question: " question; \
	python -m src.rag.main --question "$$question"

server:
	@echo "Starting FastAPI server..."
	python -m src.app

server-dev:
	@echo "Starting FastAPI server in development mode..."
	python -m src.app --reload

clean:
	@echo "Cleaning generated files..."
	rm -rf vectorstore/
	rm -rf __pycache__/
	rm -rf src/__pycache__/
	rm -rf src/base/__pycache__/
	rm -rf src/rag/__pycache__/
	find . -type d -name "*.egg-info" -exec rm -rf {} + 2>/dev/null || true
	find . -type f -name "*.pyc" -delete
	find . -type d -name "__pycache__" -exec rm -rf {} + 2>/dev/null || true

clean-data:
	@echo "Cleaning downloaded PDFs..."
	rm -f data_source/generative_ai/*.pdf

tutorial:
	@python quickstart.py

setup: install download build
	@echo "Setup complete! Run 'make query' to start querying."

all: setup query
