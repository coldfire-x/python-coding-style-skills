"""Blank line rules — including the project-specific 6a / 6b additions.

PEP 8 baseline:
  - 2 blank lines between top-level functions/classes
  - 1 blank line between methods

Project additions (see SKILL.md §6):
  6a. Blank line after a control-flow exit (return/raise/break/continue)
      when more code follows in the same block.
  6b. Blank line between branches when an if/elif chain or match/case has
      3+ arms, or any arm spans multiple statements.
"""

import logging

audit = logging.getLogger(__name__)


# --- placeholder symbols so the example file parses cleanly --
# (real code does not need stubs like these)
class Click:
    def __init__(self, x, y):
        self.x = x
        self.y = y


class Scroll:
    def __init__(self, dy):
        self.dy = dy


class _Viewport:
    def shift(self, dy):
        pass


viewport = _Viewport()


def schedule(item): pass
def update_metrics(item): pass
def do_active_work(item): pass
def archive(item): pass
def record_click(x, y): pass
def emit(event): pass


# ============================================================
# BAD: cramped early returns; the eye can't tell where the exit
#      ends and the main path begins.
# ============================================================
def get_user_bad(user_id, db):
    if not user_id:
        return None
    if not db.is_connected:
        raise RuntimeError("db disconnected")
    user = db.fetch(user_id)
    user.last_seen = "now"
    return user


def process_items_bad(items):
    for item in items:
        if item is None:
            continue
        if item.broken:
            continue
        item.process()
        item.commit()


# ============================================================
# GOOD: blank line after each early exit when more code follows.
#       Tight return chains stay tight.
# ============================================================
def get_user(user_id, db):
    """Return the user or None; raise if the db is unavailable."""
    if not user_id:
        return None

    if not db.is_connected:               # back-to-back exits stay tight
        raise RuntimeError("db disconnected")

    user = db.fetch(user_id)
    user.last_seen = "now"
    return user


def process_items(items):
    """Process every non-broken, non-None item."""
    for item in items:
        if item is None:
            continue

        if item.broken:
            continue

        item.process()
        item.commit()


# ============================================================
# BAD: 3+ branches and multi-statement arms run together.
# ============================================================
def handle_status_bad(status, item):
    if status == "pending":
        schedule(item)
        audit.info("scheduled")
    elif status == "active":
        update_metrics(item)
        do_active_work(item)
    elif status == "done":
        archive(item)
    else:
        raise ValueError(status)


# ============================================================
# GOOD: blank line between each arm — branches read as separate
#       sections, not one wall of code.
# ============================================================
def handle_status(status, item):
    """Dispatch on the item's lifecycle status."""
    if status == "pending":
        schedule(item)
        audit.info("scheduled")

    elif status == "active":
        update_metrics(item)
        do_active_work(item)

    elif status == "done":
        archive(item)

    else:
        raise ValueError(f"unknown status: {status!r}")


def handle_event(event):
    """Same rule applies to match/case with multi-statement arms."""
    match event:
        case Click(x=x, y=y):
            record_click(x, y)
            emit("clicked")

        case Scroll(dy=dy):
            viewport.shift(dy)

        case _:
            audit.debug("ignored event: %r", event)


# ============================================================
# Short two-branch conditionals stay compact — no blank line needed.
# ============================================================
def status_label(is_active):
    """Two short branches: keep them tight."""
    if is_active:
        return "active"
    else:
        return "inactive"
