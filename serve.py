"""Serve the site locally with live-reload while writing.

Usage:
    uv run serve.py            # http://127.0.0.1:8000
    uv run serve.py --port 9000

Any extra arguments are passed straight through to sphinx-autobuild.
"""

import sys
from pathlib import Path

from sphinx_autobuild.__main__ import main

ROOT = Path(__file__).parent.resolve()


def serve():
    args = [
        str(ROOT),
        str(ROOT / "_website"),
        "-d", str(ROOT / ".doctrees"),
        # don't trigger rebuilds on changes to non-content files
        "--ignore", str(ROOT / ".venv"),
        "--ignore", str(ROOT / ".git"),
        "--ignore", "*.swp",
        "--ignore", "*~",
        "--open-browser",
        *sys.argv[1:],
    ]
    return main(args)


# guard required on Windows: child processes re-import this file
if __name__ == "__main__":
    sys.exit(serve())
