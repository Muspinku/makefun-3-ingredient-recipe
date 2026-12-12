#!/usr/bin/env python3
"""Emit the 3-ingredient recipe entry to entry.txt.

The destination directory comes from the MAKEFUN_OUTPUT_DIR environment
variable, defaulting to /output. The entry is written as UTF-8 with no
trailing newline.
"""

import os
import sys
from pathlib import Path

ENTRY = (
    "Whisk 4 eggs, 500ml whole milk and 60g sugar; bake in a "
    "150°C water bath for 41 minutes, chill, then torch 10g sugar "
    "on top into a glass-thin amber lid."
)


MAX_LENGTH = 160


def validate_entry(text: str) -> str:
    """Guard the entry against the contest's hard limits.

    Rejects empty or whitespace-only text, any newline character, and
    anything longer than MAX_LENGTH characters. Returns the text
    unchanged when it passes so callers can chain it.
    """
    if not text or not text.strip():
        raise ValueError("entry must not be empty")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line without newlines")
    if len(text) > MAX_LENGTH:
        raise ValueError(
            f"entry is {len(text)} characters, over the {MAX_LENGTH} limit"
        )
    return text


def output_path() -> Path:
    directory = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    return directory / "entry.txt"


def main() -> int:
    entry = validate_entry(ENTRY)
    target = output_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(entry, encoding="utf-8", newline="")
    return 0


if __name__ == "__main__":
    sys.exit(main())
