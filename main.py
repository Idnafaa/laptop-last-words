"""Write a dying laptop's last words to the grader's output folder."""

import os

LAST_WORDS = "I kept 47 tabs alive for you. This is how you repay me?"
DEFAULT_OUTPUT = "/output"


def output_folder():
    for name in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        value = os.environ.get(name)
        if value:
            return value
    return DEFAULT_OUTPUT


def main():
    folder = output_folder()
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LAST_WORDS)


if __name__ == "__main__":
    main()
