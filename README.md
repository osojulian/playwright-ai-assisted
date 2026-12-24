# playwright-ai-assisted

[![Smoke tests](https://github.com/osojulian/playwright-ai-assisted/actions/workflows/smoke-tests.yml/badge.svg?branch=main)](https://github.com/osojulian/playwright-ai-assisted/actions/workflows/smoke-tests.yml)

UI and API test automation for [Toolshop](https://practicesoftwaretesting.com), a practice e-commerce application, built with Python, pytest and Playwright.

## Tech stack

- **Language and test runner:** Python 3.14, pytest
- **UI tests:** Playwright (`pytest-playwright`) with the Page Object Model
- **API tests:** `requests`
- **Linting and formatting:** Ruff
- **CI:** GitHub Actions

## Project structure

```
.github/workflows/   GitHub Actions workflow
pages/               Page objects: selectors and actions for each page
tests/api/           API tests
tests/ui/            UI tests
pyproject.toml       pytest and Ruff configuration
requirements.txt     Pinned dependencies
CLAUDE.md            Working rules for Claude Code
```

## Getting started

Run these commands from the project root, using Git Bash on Windows:

```bash
python -m venv .venv
source .venv/Scripts/activate
pip install -r requirements.txt
playwright install chromium
```

## Running the tests

```bash
# API tests
pytest tests/api

# UI tests
pytest tests/ui

# UI tests with a visible browser
pytest tests/ui --headed

# Lint and format checks
ruff check .
ruff format --check .
```

## CI

The [smoke tests workflow](.github/workflows/smoke-tests.yml) runs the API smoke test and the Ruff checks on every pull request and every push to `main`.

UI tests run locally only, because Cloudflare blocks the GitHub runners before they reach the store. Running them in CI against a local Toolshop instance is tracked in [issue #3](https://github.com/osojulian/playwright-ai-assisted/issues/3).

## AI-assisted development

This project is built with [Claude Code](https://claude.com/claude-code) as a development assistant, following the rules in [CLAUDE.md](CLAUDE.md). I review and approve every change, and I run and verify the tests myself.
