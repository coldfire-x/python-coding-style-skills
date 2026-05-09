"""Formatting basics: indentation, line length, naming, operator spacing.

Each topic shows a BAD version followed by a GOOD version. The good versions
are all syntactically valid and would pass `ruff format` / `black`.
"""

# ============================================================
# BAD: cramped operators, bad naming, single-letter vars,
#      tab/space mix risk, dense one-liner conditional.
# ============================================================
def calc(P,T):                                          # noqa - intentional bad
  TAX_RATE=0.07
  if P>0:t=P*TAX_RATE;return P+t
  return 0


class user_account:                                     # noqa - intentional bad
    def __init__(s,n,b):
        s.n=n
        s.b=b


# ============================================================
# GOOD: 4-space indent, snake_case for functions/vars, PascalCase
#       for classes, UPPER_SNAKE for constants, spacing around
#       operators, expanded conditional, descriptive names.
# ============================================================
TAX_RATE = 0.07


def calculate_total(price, _tier):
    """Return the price plus tax, or 0 for non-positive input."""
    if price <= 0:
        return 0

    tax = price * TAX_RATE
    return price + tax


class UserAccount:
    """A user account with a name and a balance."""

    def __init__(self, name, balance):
        self.name = name
        self.balance = balance


# ============================================================
# BAD: line continuation with `\`, line too long, no break.
# ============================================================
def build_url_bad(host, path, sort, limit, offset):     # noqa - intentional bad
    return "https://" + host + "/api/v1/" + path + "?sort=" + sort + "&limit=" + str(limit) + "&offset=" + str(offset)  # noqa: E501


# ============================================================
# GOOD: implicit string concatenation inside parens, fits in 88 cols.
# ============================================================
def build_url(host, path, sort, limit, offset):
    """Return a fully-qualified API URL with the given query parameters."""
    return (
        f"https://{host}/api/v1/{path}"
        f"?sort={sort}&limit={limit}&offset={offset}"
    )
