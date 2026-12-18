#!/usr/bin/env python3
"""Write the single line contest entry to /output/entry.txt."""

import os
import sys

ENTRY = (
    "I opened the fridge at midnight and the cold air patted me down like a "
    "bouncer who knows I have no business being awake."
)

LIMIT = 280
PRIMARY_DIR = "/output"
FALLBACK_DIR = "output"


def entry_line() -> str:
    return " ".join(ENTRY.split())


def validate(line: str) -> None:
    if not 1 <= len(line) <= LIMIT:
        raise ValueError(f"entry must be 1 to {LIMIT} characters, got {len(line)}")
    if not line.strip():
        raise ValueError("entry must not be blank")
    if line[-1] not in ".!?" or any(mark in line[:-1] for mark in ".!?"):
        raise ValueError("entry must be exactly one sentence")
    if any(dash in line for dash in (" - ", " \u2013 ", " \u2014 ")):
        raise ValueError("entry must not use a dash as punctuation")


def output_path() -> str:
    for directory in (PRIMARY_DIR, FALLBACK_DIR):
        try:
            os.makedirs(directory, exist_ok=True)
        except OSError:
            continue
        if os.access(directory, os.W_OK):
            return os.path.join(directory, "entry.txt")
    raise OSError("no writable output directory")


def main() -> int:
    line = entry_line()
    validate(line)
    path = output_path()
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")
    print(line)
    print(f"characters: {len(line)}")
    print(f"written: {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
