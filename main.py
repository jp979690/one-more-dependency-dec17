#!/usr/bin/env python3
# Revision: gate limits re-checked before submission.
"""Entry for Just One More Dependency."""
import os

TEXT = "I swear this is the last one — writing my own date parser is how civilizations fall, and this library has 4 million downloads and a logo I trust."

assert len(TEXT) + 1 <= 190
assert "\n" not in TEXT


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
