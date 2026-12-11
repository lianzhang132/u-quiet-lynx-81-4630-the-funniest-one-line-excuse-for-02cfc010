#!/usr/bin/env python3
"""The Funniest One-Line Excuse for Being Late — make.fun entry.

Writes one line of text: the funniest excuse for being late
(at most 120 characters) to /output/entry.txt. Deterministic:
the same line every run.
"""

import os

LINE = "Sorry I'm late — my alarm clock and I had a falling-out, and the snooze button took its side."

MAX_CHARS = 120


def main() -> None:
    line = LINE.strip()
    assert 1 <= len(line) <= MAX_CHARS, f"line is {len(line)} chars, limit {MAX_CHARS}"
    assert "\n" not in line, "line must be a single line"
    os.umask(0o022)
    os.makedirs("/output", exist_ok=True)
    os.chmod("/output", 0o755)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")
    os.chmod("/output/entry.txt", 0o644)
    print(f"Wrote {len(line)} chars to /output/entry.txt")


if __name__ == "__main__":
    main()
