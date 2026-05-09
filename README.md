# python-coding-style-skills

A [Claude Skill](https://docs.claude.com/en/docs/claude-code/skills) for writing clean, idiomatic, PEP 8-compliant Python — with the readability aesthetic of the [`requests`](https://github.com/psf/requests) library.

Use it whenever you write, edit, refactor, or review any `.py` file. It covers formatting (indentation, line length, imports, naming, spacing, blank lines, docstrings) and Pythonic idioms (EAFP, comprehensions, context managers, truthiness, f-strings, `pathlib`). When `ruff`, `black`, or `isort` is available, the skill prefers running them; otherwise the manual rules already produce compliant code.

## Install

### Claude Code

Drop the skill into your skills directory:

```bash
git clone https://github.com/coldfire-x/python-coding-style-skills.git \
  ~/.claude/skills/python-coding-style-skills
```

User-scoped skills live in `~/.claude/skills/<skill-name>/`. Project-scoped skills live in `<project>/.claude/skills/<skill-name>/`. Either way, the directory must contain a `SKILL.md` at its root.

Restart Claude Code (or start a new session) and the skill will be auto-discovered.

### Other harnesses

Any agent runtime that loads Anthropic-format skills (Gemini CLI, Codex, etc.) can use this skill — point your loader at the directory containing `SKILL.md`.

## Contents

```
.
├── SKILL.md                    # the skill itself — formatting + idiom rules
├── examples/
│   ├── 01_formatting.py        # indentation, naming, spacing, line length
│   ├── 02_imports.py           # three-group import ordering
│   ├── 03_blank_lines.py       # control-flow exits & multi-branch separation
│   └── 04_idioms.py            # EAFP, comprehensions, mutable defaults, etc.
└── references/
    ├── idioms.md               # extended idiom catalogue
    └── tooling.md              # ruff/black/isort detection & config
```

Each `examples/*.py` file shows a BAD version followed by a GOOD version of the same code, so the diff is concrete.

## Scope

In scope: formatting, naming, blank-line discipline, docstrings, Pythonic idioms.

Out of scope: type hints, test/pytest conventions, project structure & packaging, performance optimization.

## License

MIT
