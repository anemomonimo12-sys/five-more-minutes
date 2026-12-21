"""Five More Minutes: one-line snooze excuse entry.

Writes a single English sentence to /output/entry.txt: a sleepy person
bargaining with their alarm for five more minutes of sleep.
"""

import os

LINE = (
    "Please, five more minutes \u2014 in my dream I'm already dressed "
    "and at work, so waking me now would make me late twice."
)


def validate(line: str) -> str:
    """Gate check: non-empty, unpadded, printable single line, 1-200 chars."""
    if not line:
        raise ValueError("entry must not be empty")
    if line != line.strip():
        raise ValueError("entry must not have leading/trailing padding")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not all(ch.isprintable() for ch in line):
        raise ValueError("entry must be printable text")
    if not 1 <= len(line) <= 200:
        raise ValueError("entry must be 1-200 characters")
    return line


def main() -> None:
    line = validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
