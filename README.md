# my-project

One-line description.

## Setup

Install [uv](https://github.com/astral-sh/uv), then:

```bash
make setup
```

This installs the dependencies and the git hooks (with [prek](https://github.com/j178/prek)).

## Development

```bash
make check      # Lint, type check and tests (same as CI)
make help       # All commands
```

## Start a new project from this template

1. Click **Use this template** on GitHub, or copy the files.
2. Replace `my_project` / `my-project` with your name in these places:
   - `pyproject.toml` (project name, wheel package path, version file path)
   - `src/my_project/` (folder name)
   - `Makefile` (`PACKAGE`)
   - `CLAUDE.md` and `README.md`
3. Run `make setup`.
4. Initialize HAC with the `hac-init` skill.

## License

MIT
