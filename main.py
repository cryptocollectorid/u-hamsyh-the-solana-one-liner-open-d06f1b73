#!/usr/bin/env python3
"""The Solana One-Liner Open — make.fun program/v1 entry.

Writes one line (at most 200 characters) to /output/entry.txt:
one line of copy pitching Solana.
"""

import os

LINE = "Solana settles before your coffee cools — thousands of transactions a second, for fees so small they round to a shrug."


def main() -> None:
    assert 1 <= len(LINE) <= 200, f"line is {len(LINE)} chars, must be 1-200"
    assert LINE.strip(), "line must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
