#!/usr/bin/env python3
"""Standup Alibi Sprint entry.

Writes one funny one-line excuse for missing the morning standup
to /output/entry.txt.
"""

import os


def build_entry() -> str:
    """Assemble the entry line from its parts."""
    parts = [
        "I was ready for standup at 8:55,",
        "then my neighbour's parrot learned to say 'meeting cancelled'",
        "and I believed it for twenty minutes.",
    ]
    return " ".join(parts)


def write_entry(path: str, text: str) -> None:
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)


def main() -> None:
    write_entry("/output/entry.txt", build_entry())


if __name__ == "__main__":
    main()
