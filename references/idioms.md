# Extended Pythonic Idioms

Reference for patterns beyond the core SKILL.md. Load when writing code that touches dataclasses, generators, structural pattern matching, function design, or string/collection manipulation.

## Table of contents

- [Function design](#function-design)
- [Dataclasses and named records](#dataclasses-and-named-records)
- [Generators and iteration](#generators-and-iteration)
- [Structural pattern matching (`match`)](#structural-pattern-matching-match)
- [`enumerate`, `zip`, `itertools`](#enumerate-zip-itertools)
- [String building](#string-building)
- [Collection access patterns](#collection-access-patterns)
- [Exceptions](#exceptions)
- [Boolean logic shortcuts](#boolean-logic-shortcuts)
- [Sentinel values](#sentinel-values)

## Function design

**Keep functions short and single-purpose.** A function that does one thing is easy to name. If the name needs "and" or a comma, split it.

**Return early, return often.** Inverted guards beat nested `if`:

```python
# No
def charge(user, amount):
    if user is not None:
        if user.is_active:
            if amount > 0:
                user.balance -= amount
                return True
    return False

# Yes
def charge(user, amount):
    if user is None:
        return False

    if not user.is_active:
        return False

    if amount <= 0:
        return False

    user.balance -= amount
    return True
```

**Prefer keyword arguments at call sites for booleans and overloaded ints.** `connect(host, retry=True, timeout=30)` is self-documenting; `connect(host, True, 30)` is not.

**Use `*` to force keyword-only arguments** when a function takes options that should never be positional:

```python
def render(template, *, strict=False, escape=True):
    ...
```

## Dataclasses and named records

For "a bag of fields with no behavior", use a `@dataclass` over a dict or tuple. Frozen dataclasses are great for value objects.

```python
from dataclasses import dataclass

@dataclass(frozen=True)
class Point:
    x: float
    y: float

@dataclass
class User:
    id: int
    name: str
    is_active: bool = True
```

Use `dataclass(slots=True)` when the class will be instantiated in large numbers.

For dict-like data with fixed keys at module/file boundaries, prefer `TypedDict`. For runtime-validated data from outside the system (HTTP, files), use `pydantic` if the project already uses it.

## Generators and iteration

Use generators (`yield`) for streaming and pipeline-style code instead of building intermediate lists:

```python
def lines_matching(path, needle):
    with open(path) as f:
        for line in f:
            if needle in line:
                yield line.rstrip()

for hit in lines_matching("server.log", "ERROR"):
    print(hit)
```

Generator expressions look like list comprehensions with `()` instead of `[]` and avoid materializing the whole sequence:

```python
total = sum(item.cost for item in cart)
```

`yield from` delegates to a sub-iterator:

```python
def walk(node):
    yield node
    for child in node.children:
        yield from walk(child)
```

## Structural pattern matching (`match`)

Available in Python 3.10+. Use for sum-type dispatch, structural unpacking, and protocol-like cases — not as a glorified `if/elif` chain on a single value (use a dict dispatch for that).

```python
match event:
    case Click(x=x, y=y) if x >= 0 and y >= 0:
        record_click(x, y)

    case KeyPress(key="esc"):
        cancel()

    case {"type": "scroll", "delta": dy}:
        viewport.shift(dy)

    case [first, *_rest]:
        handle_first(first)

    case _:
        log.debug("unhandled: %r", event)
```

Capture variables go on the right of `=` in keyword patterns; `_` is the wildcard. Always include a final `case _:` arm for exhaustiveness.

## `enumerate`, `zip`, `itertools`

```python
# Index + value
for i, item in enumerate(items):
    print(i, item)

# Parallel iteration
for name, score in zip(names, scores, strict=True):
    record(name, score)

# Pairs / sliding windows
from itertools import pairwise
for prev, curr in pairwise(values):
    delta = curr - prev

# Flatten one level
from itertools import chain
all_tags = list(chain.from_iterable(post.tags for post in posts))
```

`zip(..., strict=True)` (Python 3.10+) raises if iterables differ in length — almost always what you want.

## String building

For concatenating many pieces, use `"".join(...)`, never `+=` in a loop:

```python
# No — quadratic
s = ""
for chunk in chunks:
    s += chunk

# Yes
s = "".join(chunks)
```

For multi-line text, use a triple-quoted string with `dedent`:

```python
from textwrap import dedent

message = dedent("""\
    Subject: Welcome

    Hi {name},
    Thanks for joining.
""").format(name=name)
```

## Collection access patterns

```python
# Default value
value = mapping.get(key, default)

# Default plus build-on-miss (cheap to construct)
value = mapping.setdefault(key, [])
value.append(item)

# Counting
from collections import Counter
counts = Counter(words)
top_three = counts.most_common(3)

# Grouping
from collections import defaultdict
by_category = defaultdict(list)
for item in items:
    by_category[item.category].append(item)

# Membership: use sets, not lists, when checking many times
banned = {"foo", "bar", "baz"}
if name in banned:
    ...
```

## Exceptions

**Define a project-specific base exception**, derive others from it:

```python
class AppError(Exception):
    """Base class for all errors raised by this app."""

class ConfigError(AppError):
    pass

class FetchError(AppError):
    pass
```

**Re-raise with `from`** to preserve causality:

```python
try:
    data = json.loads(text)
except json.JSONDecodeError as exc:
    raise ConfigError(f"invalid config at {path}") from exc
```

**Use `try/except/else`** to scope what you're catching tightly:

```python
try:
    value = parse(text)
except ParseError:
    log.warning("skipping bad input")
else:
    # only runs if parse succeeded
    consume(value)
```

## Boolean logic shortcuts

```python
# Short-circuit defaults
name = user.name or "anonymous"

# Conditional expressions for simple branches
status = "active" if user.is_active else "inactive"

# any() / all() over generators
if any(item.is_dirty for item in items):
    flush()

if all(c.healthy for c in checks):
    return "ok"
```

## Sentinel values

When `None` is a valid argument and you need a separate "not provided" marker, use a module-level sentinel:

```python
_MISSING = object()

def get(key, default=_MISSING):
    if key in cache:
        return cache[key]

    if default is _MISSING:
        raise KeyError(key)

    return default
```
