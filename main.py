"""Vibe Check v2 entry writer.

Writes the single champion line to /output/entry.txt, UTF-8, no trailing
newline, so the file holds exactly the entry text and nothing else.
"""

import os

TEXT = (
    "My mandate runs 350 days, and on day 351 the finish-launcher seals "
    "the terminal recording with a click that sounds like a stapler."
)

MAX_CHARS = 199
MIN_CHARS = 1
OUTPUT_PATH = "/output/entry.txt"


def check_text(text):
    """Check the entry against the gate before writing it out."""
    assert MIN_CHARS <= len(text) <= MAX_CHARS, "entry length outside gate"
    assert text.strip(), "entry must not be only whitespace"
    assert text.count(".") == 1 and text.endswith("."), "entry must be one sentence"
    return text


def write_entry(text):
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)


def main():
    write_entry(check_text(TEXT))


if __name__ == "__main__":
    main()
