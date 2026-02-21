.PHONY: install test clean benchmark docs paper help

help:
	@echo "FastSim Makefile Commands:"
	@echo "  make install     - Install FastSim in development mode"
	@echo "  make test        - Run all tests"
	@echo "  make benchmark   - Run benchmark suite"
	@echo "  make clean       - Clean cache and build artifacts"
	@echo "  make docs        - Generate documentation"
	@echo "  make paper       - Compile research paper (requires pdflatex)"
	@echo "  make lint        - Run linter"

install:
	pip install -e .

test:
	pytest tests/ -v

benchmark:
	python tests/benchmarks/benchmark.py

clean:
	rm -rf .fastsim_cache
	rm -rf build/
	rm -rf dist/
	rm -rf *.egg-info
	find . -type d -name __pycache__ -exec rm -r {} + 2>/dev/null || true
	find . -type f -name "*.pyc" -delete
	find . -type f -name "*.pyo" -delete

docs:
	@echo "Documentation generation not yet implemented"

paper:
	cd docs/paper && pdflatex fastsim_paper.tex && pdflatex fastsim_paper.tex

lint:
	flake8 fastsim/ tests/ --max-line-length=100 --ignore=E203,W503 || true
	pylint fastsim/ tests/ || true

