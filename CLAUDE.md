# CLAUDE.md

Guidance for Claude Code in this repository.

## Project

my_project: one-line description. Package code is in `src/my_project/`. Tests are in `tests/`.

## Commands

```bash
make setup        # Install dependencies and git hooks
make check        # Lint, type check and tests (same as CI)
make test         # All tests
make test-cov     # Tests with coverage
make lint         # All git hooks on all files (prek)
make format       # Format with ruff
make typecheck    # Pyright
uv run pytest tests/unit/test_x.py -xvs   # One test file
```

## Conventions

- Python 3.14+, type hints on all functions in `src/`, pyright standard mode.
- `src/` layout: one package in `src/my_project/`, flat modules.
- Google-style docstrings where they help (not required). Ruff for lint and format, line length 100.
- uv for packages. Add packages with `uv add`, dev tools with `uv add --group dev`.
- Tests: pytest, with `tests/unit/` and `tests/integration/`.
- Git hooks: use `prek`, never `pre-commit`. The config file stays `.pre-commit-config.yaml`.
- Secrets go in `.env` (see `.env.sample`). Never commit `.env`.

## Architecture

Describe the main modules here when the project has them.

## HAC — Human-Agent Context

This repo uses `.hac/` as shared working memory. It is tracked in git.
Use the `hac-init` skill for all HAC work (`/plugin install hac-init@pytholic-skills`).

- **Session start:** read `.hac/tasks.md`, then the task file of your task.
- **New non-trivial work:** add a task line to `.hac/tasks.md`. For multi-step work, also create a task file in `.hac/tasks/`.
- **Task done:** append a record to `.hac/log/YYYY-MM.md`, remove the task line and delete the task file.
- **Design decisions:** append to `.hac/decisions.md`.
