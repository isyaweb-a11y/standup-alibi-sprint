#!/usr/bin/env python3
"""Standup Alibi Sprint — writes the excuse to /output/entry.txt."""

import os

# The line is the whole entry: one excuse for missing the morning standup —
# the bed held a rival standup first, and attendance was mandatory.
ENTRY = "Sorry I'm late, my bed called an emergency standup of its own and I couldn't decline."


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
