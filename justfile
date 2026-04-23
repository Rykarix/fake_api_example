export ENVIRONMENT := "unittest"

gitignore:
    curl -sL https://raw.githubusercontent.com/github/gitignore/main/Python.gitignore -o .gitignore

test:
    uv run pytest

format:
    uv run ruff format src tests

lint:
    uv run ruff check --fix --unsafe-fixes src tests

type:
    uv run mypy

prep: format lint type test

declutter:
    rm -rf .mypy_cache && rm -rf .venv && uv run pyclean . --debris