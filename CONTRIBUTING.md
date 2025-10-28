# Contributing Guide

Thank you for your interest in contributing to AI Agent Attorney!

## Setup

1. Clone the repository
2. Create a virtual environment: `python -m venv venv`
3. Activate it: `source venv/bin/activate`
4. Install dependencies: `pip install -e ".[dev]"`

## Running Tests

```sh
python -m pytest tests/
```

## Code Style

- Follow PEP 8
- Use type hints where practical
- Add docstrings to public functions

## Commit Messages

- Use clear, descriptive commit messages
- Reference issue numbers when applicable
- Keep commits focused on a single logical change

## Pull Requests

- Include a clear description of changes
- Update documentation as needed
- Ensure all tests pass
