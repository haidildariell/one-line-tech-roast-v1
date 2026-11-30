#!/usr/bin/env python3
"""One-Line Tech Roast entry: writes the roast line to /output/entry.txt."""

import os

LINE = "My AI cited three sources — all of them itself, in a trench coat."

OUTPUT_PATH = "/output/entry.txt"

def validate_line(line):
    assert isinstance(line, str)
    assert 1 <= len(line) <= 160, "line must be 1-160 characters"
    assert line.strip(), "line must not be blank"


def build_output():
    return LINE + "\n"


def main():
    validate_line(LINE)
    output = build_output()
    assert output == LINE + "\n"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
