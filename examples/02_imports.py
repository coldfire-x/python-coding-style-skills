"""Import ordering and grouping.

The actual file imports below are the GOOD layout. The BAD layout is shown
in the docstring because a .py file can only have one real import section.
"""

# ============================================================
# BAD layout (do NOT do this):
#
#     from my_project.tools import normalize_data
#     import requests, json                  # multiple modules per line
#     import sys
#     from collections import *              # wildcard import
#     import os
#     from .helpers import a, b              # local mixed in with stdlib
#
# Problems:
#   - Order is jumbled (local before stdlib)
#   - No blank lines between groups
#   - `import requests, json` puts two modules on one line
#   - Wildcard import pollutes the namespace
# ============================================================


# ============================================================
# GOOD layout: stdlib -> third-party -> local, blank line between groups,
# alphabetized within each group, one module per `import` line.
# ============================================================
import json
import os
import sys
from collections import OrderedDict

import requests
from rich.console import Console

from my_project.helpers import a, b
from my_project.tools import normalize_data


def main():
    """Entry point — placeholder so the file is runnable."""
    console = Console()
    data = normalize_data(json.loads(sys.stdin.read()))
    response = requests.post(os.environ["API_URL"], json=data)
    console.print(OrderedDict(a=a, b=b, status=response.status_code))


if __name__ == "__main__":
    main()
