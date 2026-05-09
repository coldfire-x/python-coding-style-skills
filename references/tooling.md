# Python Formatting Tooling

How to detect and use `ruff`, `black`, and `isort`. Load when running formatters or configuring a project.

## Detection (do this silently before formatting)

```bash
ruff --version 2>/dev/null
black --version 2>/dev/null
isort --version 2>/dev/null
```

Pick the first one that's available. Don't install tools without asking the user.

## Tool preference order

1. **`ruff`** (preferred) — handles formatting AND linting AND import sorting in one tool. Fast (Rust). Drop-in replacement for black + isort + flake8.
2. **`black`** — formatter only. Use if the project uses it (check `pyproject.toml`).
3. **`isort`** — import sorting only. Often paired with black.

If a project has a `pyproject.toml` configuring `[tool.black]` or `[tool.ruff]`, use that tool to stay consistent with the project's choice — don't mix.

## Running ruff

```bash
# Format a single file in place
ruff format path/to/file.py

# Format a directory (only when intentional — never the whole repo on a small change)
ruff format src/

# Lint and auto-fix safe issues (includes import sorting)
ruff check --fix path/to/file.py

# Just check, don't modify
ruff check path/to/file.py
ruff format --check path/to/file.py
```

Combined workflow:

```bash
ruff format file.py && ruff check --fix file.py
```

## Running black + isort

```bash
black path/to/file.py
isort path/to/file.py
```

`isort` should run AFTER `black` if both are configured, since black may re-wrap import lines.

## Project configuration

### Adding ruff to a new project

`pyproject.toml`:

```toml
[tool.ruff]
line-length = 88
target-version = "py311"

[tool.ruff.lint]
select = [
    "E",   # pycodestyle errors
    "W",   # pycodestyle warnings
    "F",   # pyflakes
    "I",   # isort
    "B",   # bugbear
    "UP",  # pyupgrade
    "SIM", # flake8-simplify
]
ignore = []

[tool.ruff.format]
quote-style = "double"
indent-style = "space"
```

### Adding black + isort to a new project

`pyproject.toml`:

```toml
[tool.black]
line-length = 88
target-version = ["py311"]

[tool.isort]
profile = "black"
line_length = 88
```

The `profile = "black"` line is critical — without it, isort and black fight over import formatting.

## Pre-commit integration

If the project uses pre-commit, add to `.pre-commit-config.yaml`:

```yaml
repos:
  - repo: https://github.com/astral-sh/ruff-pre-commit
    rev: v0.6.0  # use latest tag
    hooks:
      - id: ruff
        args: [--fix]
      - id: ruff-format
```

## Editor / CI conventions

- **Don't reformat files you didn't touch in the same change.** Diff noise hurts review.
- **Don't introduce a new formatter to a project without asking.** A formatter switch reformats every file and creates a giant churn commit.
- **CI checks should use `--check` flags** (`ruff format --check`, `black --check`) to fail without modifying.

## When formatters disagree with the rules

The SKILL.md rules are written to match `ruff format` / `black` defaults. If a formatter produces output that differs from a rule (e.g., line-break placement), trust the formatter — it's deterministic and the team already agreed to it by configuring the tool. Manual rules are guidance for when no tool is available.

The two known divergences:

- **Blank-line after control-flow exit** (rule 6a in SKILL.md): formatters won't add these. Add them by hand.
- **Blank-line between long branch arms** (rule 6b): formatters won't add these. Add them by hand.

Run the formatter first, then add these blank lines on top.
