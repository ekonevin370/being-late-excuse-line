#!/usr/bin/env python3
"""Write a one-line excuse for being late (max 140 characters)."""

import os
from pathlib import Path

ENTRY = (
    "Sorry, on my way — got trapped in a hallway goodbye with my neighbor "
    "where we both kept saying 'anyway…' and neither of us left."
)


def main() -> None:
    # The brief asks for a single sendable line, so guard both constraints
    # before writing: one line only, and at most 140 characters.
    assert "\n" not in ENTRY, "Entry must be a single line"
    assert len(ENTRY) <= 140, f"Entry is {len(ENTRY)} chars, limit is 140"
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)
    print(f"({len(ENTRY)}/140 characters, written to {entry_path})")


if __name__ == "__main__":
    main()
