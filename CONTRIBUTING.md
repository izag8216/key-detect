# Contributing to key-detect

Thank you for your interest in contributing!

## Development Setup

```bash
git clone https://github.com/izag8216/key-detect.git
cd key-detect
python -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
```

## Running Tests

```bash
pytest -v
pytest --cov=key_detect --cov-report=term-missing
```

## Code Style

- Follow PEP 8
- Use type annotations on all function signatures
- Run `ruff check src/ tests/` before committing
- Maximum line length: 88

## Pull Request Process

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/my-feature`)
3. Add tests for new functionality
4. Ensure all tests pass (`pytest`)
5. Ensure ruff is clean (`ruff check src/ tests/`)
6. Commit with conventional commit format (`feat:`, `fix:`, `docs:`, etc.)
7. Open a Pull Request

## Reporting Issues

- Use GitHub Issues
- Include Python version, OS, and key-detect version
- Provide a minimal reproducible example when possible
