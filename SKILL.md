---
name: python-coding-style-skills
description: Write clean, idiomatic, PEP 8-compliant Python code with formatting and Pythonic idioms inspired by the requests library. Use whenever writing, editing, refactoring, or reviewing any Python (.py) file - covers indentation, line length, imports, naming, spacing, blank lines, docstrings, and Pythonic patterns (EAFP, comprehensions, context managers, truthiness). Prefers running black/ruff/isort when available.
---

# Python Style

## Overview

Produce Python that reads like prose: PEP 8-compliant formatting, Pythonic idioms, no clever one-liners that hurt clarity. The aesthetic to aim for is the `requests` library — readable, obvious, beautiful.

## Workflow

When writing or editing Python code, follow this order:

1. **Write code following the rules below** (formatting + idioms)
2. **After edits, try formatters** in this preference order:
   - `ruff format <file>` (preferred — fast, supersedes black)
   - `black <file>` (fallback)
   - `ruff check --fix <file>` and `isort <file>` for import order
3. **If no formatter is available**, the manual rules below already produce compliant code. Don't install tools without asking.
4. **Never run formatters across files you didn't touch** — the diff noise harms review.

Detection: try `ruff --version` / `black --version` quietly; absence is fine.

## Formatting rules

### 1. Indentation: 4 spaces, never tabs

```python
def process_line(line):
    if line:
        return line.strip()
```

Never mix tabs and spaces. If editing a file that uses tabs, match the file's existing convention rather than introducing inconsistency.

### 2. Line length: 88 characters

88 is the black/ruff default and the modern norm. PEP 8's 79 is acceptable in projects that pin it. Break long lines using implicit string concatenation or parentheses, not backslashes:

```python
url = (
    "https://api.example.com/data?"
    "sort=asc&limit=100"
)
```

Never use `\` line continuation when parentheses, brackets, or braces are available.

### 3. Imports: three groups, alphabetized within each

Order: standard library → third-party → local. One blank line between groups. One import per line for `import x`; multiple names allowed for `from x import a, b`.

```python
import os
import sys

import requests

from my_project.tools import normalize_data
```

No wildcard imports (`from x import *`). No relative imports beyond a single dot unless the project already uses them.

### 4. Naming

| Kind | Convention | Example |
|---|---|---|
| Variables, functions, methods | `snake_case` | `user_count`, `fetch_data()` |
| Classes, exceptions | `PascalCase` | `HttpClient`, `ConfigError` |
| Constants | `UPPER_SNAKE_CASE` | `MAX_RETRIES` |
| "Private" / internal | leading `_` | `_internal_cache` |
| Modules, packages | `lowercase` (short) | `requests`, `urllib` |

Avoid single-letter names except for short loop variables (`i`, `x`) or math (`x, y`). Never use `l`, `O`, `I` (look like `1` and `0`).

### 5. Whitespace around operators

One space around binary operators and after commas. No space inside parentheses/brackets, and no space before the `(` of a call or `[` of a subscript.

```python
total = price + tax
items = [1, 2, 3]
result = func(arg1, arg2)
```

Exception: no space around `=` in keyword arguments and default parameter values.

```python
def connect(host, port=8080, timeout=30):
    return open_socket(host=host, port=port)
```

### 6. Blank lines

**Baseline (PEP 8):**
- **Two blank lines** between top-level functions and classes
- **One blank line** between methods inside a class
- **One blank line** inside a function to separate logical groups (use sparingly)

```python
def fetch_data():
    pass


def transform_data():
    pass


class Pipeline:
    def run(self):
        pass

    def stop(self):
        pass
```

**Additional rules (project preference):**

**6a. Blank line after a control-flow exit statement when more code follows in the same block.** This applies to `return`, `raise`, `break`, `continue`, and similar terminators inside a conditional. The blank line visually separates "the exit path" from "the main path. [THIS IS IMPORTANT]"

```python
# No
for item in items:
    if item.broken:
        continue
    process(item)

def get_user(user_id):
    if not user_id:
        return None
    user = db.fetch(user_id)
    return user

# Yes
for item in items:
    if item.broken:
        continue

    process(item)

def get_user(user_id):
    if not user_id:
        return None

    user = db.fetch(user_id)
    return user
```

Skip the blank line when the exit is the only statement in the function or when the next line is also an exit (an early-return chain reads better tight).

**6b. Blank line between branches when an `if/elif` chain or `match/case` has 3+ arms, or any arm spans multiple statements.** Branch separation makes long dispatch blocks scannable.

```python
# Short two-branch — no blank lines needed
if status == "ok":
    return value
else:
    return None

# 3+ branches — separate with blank lines
if status == "pending":
    schedule(item)

elif status == "active":
    update_metrics(item)
    do_active_work(item)

elif status == "done":
    archive(item)

else:
    raise ValueError(f"unknown status: {status!r}")

# match with multi-statement arms — separate
match event:
    case Click(x, y):
        record_click(x, y)
        emit("clicked")

    case Scroll(dy):
        viewport.shift(dy)

    case _:
        log.debug("ignored event: %r", event)
```

### 7. Docstrings

Every public module, class, and function gets a docstring. Use triple double-quotes. One-line docstrings stay on one line. Multi-line docstrings start with a one-line summary, blank line, then details.

```python
def scale_number(x, lo=0, hi=100):
    """Return x scaled into the [lo, hi] range."""
    return lo + (hi - lo) * x


def parse_response(response):
    """Parse a JSON response into a dict.

    Raises ValueError if the response body is not valid JSON
    or does not decode to an object.
    """
    ...
```

A good function name does most of the work — don't restate it. Document the *why* and *invariants*, not the *what*.

### 8. Clarity over cleverness

Don't compress logic onto one line just because Python allows it.

```python
# Avoid
if condition: do_something()
result = [x for x in data if x and x.valid and x.score > threshold and not x.archived]

# Prefer
if condition:
    do_something()

result = [
    x for x in data
    if x and x.valid and x.score > threshold and not x.archived
]
```

If a comprehension needs more than two clauses or a nested condition, write a loop.

## Pythonic idioms

These come from PEP 20 (`import this`) and from reading well-loved libraries (`requests`, `flask`, `httpx`).

### Truthiness over explicit comparison

```python
# No
if len(items) > 0:
if value == None:
if flag == True:

# Yes
if items:
if value is None:
if flag:
```

Use `is` / `is not` only for `None`, `True`, `False`, and singletons. Use `==` for value equality.

### EAFP, not LBYL

"Easier to Ask Forgiveness than Permission." Try the operation; catch the specific exception.

```python
# No (LBYL — race-prone, verbose)
if key in d:
    value = d[key]
else:
    value = default

if os.path.exists(path):
    with open(path) as f:
        data = f.read()

# Yes (EAFP)
value = d.get(key, default)

try:
    with open(path) as f:
        data = f.read()
except FileNotFoundError:
    data = None
```

Catch the *narrowest* exception that fits. Bare `except:` is forbidden; `except Exception:` only at process boundaries.

### Context managers for resources

Anything with `acquire`/`release` semantics (files, locks, connections, transactions) goes through `with`.

```python
with open(path) as f:
    data = f.read()

with lock:
    counter += 1
```

### Comprehensions for transformation, loops for side effects

```python
# Yes — building a new collection
squares = [x * x for x in numbers]
by_id = {user.id: user for user in users}

# No — comprehension used for side effects
[print(x) for x in items]

# Yes
for x in items:
    print(x)
```

### Unpacking and multiple assignment

```python
first, *rest = items
a, b = b, a
for index, value in enumerate(items):
    ...
for key, value in mapping.items():
    ...
```

### f-strings for formatting

f-strings are the default. Use `%` formatting only inside logging calls (`log.info("got %s", x)`) so the formatter can defer work when the level is suppressed.

```python
# Yes
message = f"User {user.name} has {count} items"

# Logging exception
log.info("processed %d records in %.2fs", count, elapsed)
```

### Default argument values: never mutable

```python
# No — the list is shared across all calls
def append_item(item, items=[]):
    items.append(item)
    return items

# Yes
def append_item(item, items=None):
    if items is None:
        items = []
    items.append(item)
    return items
```

### Prefer `pathlib` over `os.path` for new code

```python
from pathlib import Path

config = Path.home() / ".config" / "app.toml"
if config.exists():
    text = config.read_text()
```

## Examples

Each file in `examples/` shows a BAD version followed by a GOOD version of the same code, so the diff is concrete. Read the example matching the rule you're applying when the SKILL.md text alone is ambiguous:

- **[examples/01_formatting.py](examples/01_formatting.py)** — indentation, naming, operator spacing, line length, breaking long URLs
- **[examples/02_imports.py](examples/02_imports.py)** — three-group import ordering and what wildcard/multi-module imports look like
- **[examples/03_blank_lines.py](examples/03_blank_lines.py)** — the project-specific 6a (control-flow exit) and 6b (3+ branch) blank-line rules
- **[examples/04_idioms.py](examples/04_idioms.py)** — truthiness, EAFP, comprehensions, mutable defaults, context managers, f-strings, pathlib

## Deeper references

Load these only if the task needs them:

- **[references/idioms.md](references/idioms.md)** — extended idiom catalogue (dataclasses, generators, `match`, `enumerate`/`zip` patterns, function design)
- **[references/tooling.md](references/tooling.md)** — ruff/black/isort detection, configuration snippets, and how to integrate into projects

## What this skill does NOT do

- Type hints, typing patterns → out of scope (separate concern)
- Test style, pytest conventions → out of scope
- Project structure, packaging → out of scope
- Performance optimization → out of scope
