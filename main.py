#!/usr/bin/env python3
"""One-Line Tech Roast entry.

Writes a single roast line to /output/entry.txt.
Deterministic: the same line on every run.
"""

import os

LINE = "My AI cited three sources \u2014 all of them itself, in a trench coat."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
