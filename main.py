"""A dying laptop's last words, written out for the grader.

The line itself is fixed; only the plumbing around it changes.
"""

import os
import sys

LAST_WORDS = "I kept 47 tabs alive for you. This is how you repay me?"


def resolve_output_dir():
    """Return the harness output dir, falling back to /output."""
    for name in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        value = os.environ.get(name)
        if value:
            return value
    return "/output"


def write_last_words(argv=None):
    """Write the laptop's last words to entry.txt and return 0."""
    folder = resolve_output_dir()
    os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="") as stream:
        stream.write(LAST_WORDS)
    return 0


if __name__ == "__main__":
    sys.exit(write_last_words())
