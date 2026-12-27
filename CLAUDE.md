# CLAUDE.md

## Project Context

- QA test automation portfolio project.
- Application under test: [Practice Software Testing ("Toolshop")](https://practicesoftwaretesting.com), which has a web UI and a REST API with Swagger documentation.
- API base URL: https://api.practicesoftwaretesting.com
- API specification: https://api.practicesoftwaretesting.com/docs/api-docs.json
- The author is a junior QA Automation engineer learning to work with AI agents. **Understanding every change matters more than speed.**

## Tech Stack

- **Language and test runner:** Python + pytest
- **UI tests:** Playwright (`pytest-playwright`), using the Page Object Model
- **API tests:** `requests`
- **Linting and formatting:** Ruff
- **CI:** GitHub Actions
- **Credentials:** `python-dotenv`

## Working Rules

### Collaboration

- Explain each change before making it.
- Work step by step and wait for approval before moving on to the next step.
- Do not add new dependencies without asking first.
- Keep explanations short. Explain more only when I ask.

### Git

- Never commit or push unless explicitly asked to.
- Follow Conventional Commits: `feat:`, `fix:`, `chore:`, `docs:`, `refactor:`, `test:`, `ci:`, `style:`.
- Name branches like `feature/...`, `fix/...`, `chore/...`.

### Security

- Never write credentials in the code. Always use environment variables.

### Language

- Write all code, comments and documentation in English.
- Explain things to the user in Spanish.
