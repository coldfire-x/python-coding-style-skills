"""Pythonic idioms — truthiness, EAFP, comprehensions, mutable defaults,
context managers, f-strings, pathlib.
"""

import json
import logging
import os
from pathlib import Path

log = logging.getLogger(__name__)


# ============================================================
# 1. Truthiness — don't compare against None/True/False with ==
#    and don't ask len() > 0 just to check non-empty.
# ============================================================

# BAD
def first_or_default_bad(items, default):
    if len(items) > 0:
        if items[0] == None:
            return default
        return items[0]
    return default


# GOOD
def first_or_default(items, default):
    """Return the first item, or `default` if empty/None-leading."""
    if not items:
        return default

    if items[0] is None:
        return default

    return items[0]


# ============================================================
# 2. EAFP, not LBYL — try the operation, catch the narrow exception.
# ============================================================

# BAD
def load_config_bad(path):
    if os.path.exists(path):
        f = open(path)
        text = f.read()
        f.close()
        if text != "":
            return json.loads(text)
    return {}


# GOOD
def load_config(path):
    """Return parsed config, or {} if the file is missing or empty."""
    try:
        text = Path(path).read_text()
    except FileNotFoundError:
        return {}

    if not text:
        return {}

    return json.loads(text)


# ============================================================
# 3. Comprehensions for transformation, loops for side effects.
# ============================================================

# BAD
def squared_bad(numbers):
    out = []
    for n in numbers:
        out.append(n * n)
    return out


def print_all_bad(items):
    [print(x) for x in items]   # comprehension used only for side effects


# GOOD
def squared(numbers):
    """Return a list of each number squared."""
    return [n * n for n in numbers]


def print_all(items):
    """Print every item."""
    for item in items:
        print(item)


# ============================================================
# 4. Mutable default arguments — never use [] or {} as a default.
# ============================================================

# BAD — the same list is shared across all calls
def add_tag_bad(tag, tags=[]):
    tags.append(tag)
    return tags


# GOOD — sentinel default, build inside the function
def add_tag(tag, tags=None):
    """Return `tags` with `tag` appended; create a new list if needed."""
    if tags is None:
        tags = []

    tags.append(tag)
    return tags


# ============================================================
# 5. Context managers for resources.
# ============================================================

# BAD — manual open/close, leaks if read() raises
def read_lines_bad(path):
    f = open(path)
    lines = f.readlines()
    f.close()
    return lines


# GOOD — `with` always closes, even on exception
def read_lines(path):
    """Return all lines from the file at `path`."""
    with open(path) as f:
        return f.readlines()


# ============================================================
# 6. f-strings, with one principled exception for logging.
# ============================================================

# BAD
def greet_bad(name, count):
    return "Hello, " + name + ", you have " + str(count) + " items."


def trace_bad(user, n):
    log.info(f"processed {n} items for {user}")     # f-string in log call


# GOOD
def greet(name, count):
    """Return a friendly greeting."""
    return f"Hello, {name}, you have {count} items."


def trace(user, n):
    """Log how many items were processed for `user`."""
    # %-format defers stringification when the log level is suppressed
    log.info("processed %d items for %s", n, user)


# ============================================================
# 7. pathlib over os.path for new code.
# ============================================================

# BAD
def config_path_bad():
    home = os.path.expanduser("~")
    return os.path.join(home, ".config", "app.toml")


# GOOD
def config_path():
    """Return the path to the user's app config file."""
    return Path.home() / ".config" / "app.toml"
