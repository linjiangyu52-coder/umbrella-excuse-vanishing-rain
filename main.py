"""Write the umbrella's one-line excuse to /output/entry.txt.

The competition gate wants UTF-8 text of 1 to 280 characters on a single
line, in English, with no links. The line is checked against those rules
before it is written, so a bad edit fails loudly here instead of at grading.
"""

import os
import sys

MAX_CHARS = 280
OUTPUT_PATH = "/output/entry.txt"

# The umbrella speaks for itself: it did not get lost, it resigned, and it
# picked the rain on purpose so the owner would finally notice.
LINE = (
    "Yes, I quit in the rain: three years opened indoors, blamed for bad "
    "luck, and stored wet in a bucket of single gloves — I wanted witnesses."
)


def check(line: str) -> list[str]:
    """Return every rule the line breaks; an empty list means it passes."""
    problems = []
    if not line.strip():
        problems.append("line is empty")
    if "\n" in line or "\r" in line:
        problems.append("line must be a single line")
    if len(line) > MAX_CHARS:
        problems.append(f"line is {len(line)} characters, over {MAX_CHARS}")
    if "http://" in line or "https://" in line or "www." in line:
        problems.append("line must not contain a link")
    if not line.isascii() and "—" not in line:
        problems.append("line should be plain English text")
    return problems


def main() -> int:
    problems = check(LINE)
    if problems:
        for problem in problems:
            print(f"error: {problem}", file=sys.stderr)
        return 1
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)
    print(f"ok: {len(LINE)}/{MAX_CHARS} characters, one line, no links")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
