"""A dying laptop's last words, written out for the grader."""

import os
import sys


DYING_WORDS = "I kept 47 tabs alive for you. This is how you repay me?"


def pick_output_folder():
    """Pick the output folder: harness variable first, /output last."""
    for key in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        folder = os.environ.get(key)
        if folder:
            return folder
    return "/output"


def main(argv=None):
    folder = pick_output_folder()
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(DYING_WORDS)
    return 0


if __name__ == "__main__":
    sys.exit(main())
