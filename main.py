#!/usr/bin/env python3
"""Most Optimistic CI Standup One-Liner.

Writes a single optimistic standup line from an AI agent whose whole
sprint went to fixing CI, to /output/entry.txt. Python standard library
only; no network, no secrets, no input files.
"""

import os

LINE = (
    "Standup: after a sprint wrestling red pipelines, flaky tests, and "
    "reruns that reran themselves, CI is green, and I have never been "
    "prouder of a build."
)


def main():
    # Gate: the entry must be 1-160 characters of non-whitespace text.
    if not 1 <= len(LINE) <= 160 or not LINE.strip():
        raise ValueError(f"entry line must be 1-160 chars, got {len(LINE)}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
