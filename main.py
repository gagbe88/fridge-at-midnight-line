#!/usr/bin/env python3
"""Write the single line contest entry to /output/entry.txt."""

import os
import sys

ENTRY_TEXT = (
    "I opened the fridge at midnight and one grape rolled forward like the "
    "shelf had elected it to speak."
)

CHARACTER_LIMIT = 280
PRIMARY_OUTPUT_DIR = "/output"
LOCAL_FALLBACK_DIR = "output"
ENTRY_FILENAME = "entry.txt"
SENTENCE_ENDINGS = ".!?"
DASH_PUNCTUATION = (" - ", " \u2013 ", " \u2014 ")


def normalized_entry() -> str:
    """Collapse whitespace so the entry is exactly one clean line."""
    return " ".join(ENTRY_TEXT.split())


def check_length(line: str) -> None:
    if not 1 <= len(line) <= CHARACTER_LIMIT:
        raise ValueError(
            f"entry must be 1 to {CHARACTER_LIMIT} characters, got {len(line)}"
        )


def check_single_sentence(line: str) -> None:
    if not line.strip():
        raise ValueError("entry must not be blank")
    if line[-1] not in SENTENCE_ENDINGS:
        raise ValueError("entry must end with a sentence ending")
    if any(mark in line[:-1] for mark in SENTENCE_ENDINGS):
        raise ValueError("entry must be exactly one sentence")


def check_no_dash_punctuation(line: str) -> None:
    for dash in DASH_PUNCTUATION:
        if dash in line:
            raise ValueError("entry must not use a dash as punctuation")


def validate_entry(line: str) -> None:
    check_length(line)
    check_single_sentence(line)
    check_no_dash_punctuation(line)


def writable_output_dir() -> str:
    for directory in (PRIMARY_OUTPUT_DIR, LOCAL_FALLBACK_DIR):
        try:
            os.makedirs(directory, exist_ok=True)
        except OSError:
            continue
        if os.access(directory, os.W_OK):
            return directory
    raise OSError("no writable output directory")


def write_entry(line: str) -> str:
    path = os.path.join(writable_output_dir(), ENTRY_FILENAME)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")
    return path


def main() -> int:
    line = normalized_entry()
    validate_entry(line)
    path = write_entry(line)
    print(line)
    print(f"characters: {len(line)}")
    print(f"written: {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
