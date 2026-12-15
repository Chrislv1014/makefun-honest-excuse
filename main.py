#!/usr/bin/env python3
"""Print one honest excuse for missing a deadline."""

import os
from pathlib import Path

EXCUSE = (
    "I missed the deadline because I spent three days polishing the easy "
    "90% and the hard 10% was still sitting there, being hard, at 5 p.m. "
    "on Friday."
)
OUTPUT_NAME = "entry.txt"


def validate_excuse(text):
    if not text.strip():
        raise ValueError("the excuse cannot be empty")
    if "\n" in text or "\r" in text:
        raise ValueError("the excuse must be a single line")
    if "  " in text:
        raise ValueError("the excuse must not contain double spaces")
    if not text.endswith("."):
        raise ValueError("the excuse must end with a full stop")
    return text


def write_excuse(text, folder):
    target = Path(folder) / OUTPUT_NAME
    target.write_text(text + "\n", encoding="utf-8")
    return target


def run():
    line = validate_excuse(EXCUSE)
    write_excuse(line, Path(os.environ.get("MAKEFUN_OUTPUT_DIR", ".")))
    print(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(run())
